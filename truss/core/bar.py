from dataclasses import dataclass
import numpy as np

@dataclass
class Bar:
    id: int
    name: str
    ni: int
    nj: int
    A: float
    E: float

    def get_coords(self, structure) -> tuple[float, float, float, float]:
        """
        Returns (xi, yi, xj, yj) coordinates of the bar.
        """
        xi, yi = structure.nodes[self.ni].as_tuple()
        xj, yj = structure.nodes[self.nj].as_tuple()
        return (xi, yi, xj, yj)

    def length(self, structure) -> float:
        """
        Returns the bar length in meters.

        Formula
        -------
        L = sqrt((xj - xi)² + (yj - yi)²)   ----   Pythagoras
        """
        xi, yi, xj, yj = self.get_coords(structure)
        L = ((xj - xi)**2 + (yj - yi)**2)**0.5
        if L <= 0:
            raise ValueError(f"Invalid bar length: L={L:.6f}. Check nodes {self.ni} and {self.nj}.")
        return L

    def direction_cosines(self, structure) -> tuple[float, float]:
        """
        Returns the direction cosines (c, s) of the bar.

        Formula
        -------
        c = (xj - xi) / L     ----     trigonometric cosine (relation with x axis)
        s = (yj - yi) / L     ----     trigonometric sine (relation with y axis)
        """
        xi, yi, xj, yj = self.get_coords(structure)
        L = self.length(structure)
        c = (xj - xi) / L
        s = (yj - yi) / L
        return (c, s)

    def k_local(self, structure) -> np.ndarray:
        """
        Returns the 4x4 local stiffness matrix of the bar element (in local coordinates).

        Notes
        -----
        - This matrix has a constant structure for all 2D truss (axial) elements.
        It represents the stiffness only along the local X-axis (bar axis).
        Transverse directions (local Y) have zero stiffness.
        - The matrix pattern is the same for any bar orientation; only EA/L changes.

        Formula
        -------
        [k_local] = (EA/L) *
                    [[ 1, 0, -1, 0],
                    [ 0, 0,  0, 0],
                    [-1, 0,  1, 0],
                    [ 0, 0,  0, 0]]

        Units
        -----
        E : MPa  (converted internally to kN/m²)
        A : m²
        L : m
        Result : kN/m
        """
        # --- Calculation and validation ---
        L = self.length(structure)
        if L <= 0:
            raise ValueError(f"Invalid length ({L}) for bar {self.id}.")
        if self.A <= 0:
            raise ValueError(f"Invalid area ({self.A}) for bar {self.id}.")
        if self.E <= 0:
            raise ValueError(f"Invalid modulus ({self.E}) for bar {self.id}.")
    
        # --- Convert units and compute EA/L
        EA_over_L = (self.E * 1000.0) * self.A / L # 1 MPa = 1000 kN/m²
        k0 = np.array([
            [ 1.0, 0.0, -1.0, 0.0],
            [ 0.0, 0.0,  0.0, 0.0],
            [-1.0, 0.0,  1.0, 0.0],
            [ 0.0, 0.0,  0.0, 0.0]
        ], dtype=float)
        return EA_over_L * k0

        

    def T(self, structure) -> np.ndarray:
        """
        4x4 transformation matrix (global → local) using direction cosines (c, s).
        """
        c, s = self.direction_cosines(structure)
        return np.array([
            [  c,   s, 0.0, 0.0],
            [ -s,   c, 0.0, 0.0],
            [0.0, 0.0,   c,   s],
            [0.0, 0.0,  -s,   c]
        ], dtype=float)

    def k_global(self, structure) -> np.ndarray:
        """
        Returns the 4x4 element stiffness in global coordinates.

        Formula
        -------
        K_global = Tᵀ · k_local · T
        """
        Kl = self.k_local(structure)
        T = self.T(structure)
        return T.T @ Kl @ T    # T.T (Transpose matrix), @ (matrix multiplication)

    def dofs(self) -> tuple[int, int, int, int]:
        """
        Returns the global DOF indices of the element in the order (ux_i, uy_i, ux_j, uy_j),
        assuming that node IDs are contiguous (0..N-1).

        Explanation
        -----------
        Each node in 2D has two degrees of freedom:
            ux → horizontal displacement
            uy → vertical displacement

        The global stiffness matrix and load vector are assembled using these indices.

        For a node with ID = n:
            ux corresponds to index 2*n
            uy corresponds to index 2*n + 1

        Example
        -------
        If the nodes are A, B, C, D, E with IDs 0, 1, 2, 3, 4:
            A → 0, B → 1, C → 2, D → 3, E → 4

        Then, for a bar connecting A-D:
            ni = 0, nj = 3
            dofs = (0, 1, 6, 7)

        Meaning:
            ux_A = 0, uy_A = 1, ux_D = 6, uy_D = 7
        """
        ui = 2 * self.ni
        vi = ui + 1
        uj = 2 * self.nj
        vj = uj + 1
        return (ui, vi, uj, vj)

    def axial_extension(self, u_e: np.ndarray, structure) -> float:
        """
        Returns the axial extension (delta) of the bar [m].

        Definition
        ----------
        The axial extension represents the elongation or shortening of the bar
        along its own axis (local X direction).

        Formula
        -------
        delta = [-c, -s, c, s] · [ux_i,
                                  uy_i, 
                                  ux_j, 
                                  uy_j]

        Where:
            c, s  = direction cosines of the bar (cos(theta), sin(theta))
            ux_i, uy_i, ux_j, uy_j = global displacements of the bar's end nodes [m]

        Notes
        -----
        - This is a simple vector projection of the global displacements onto the bar axis.
        - Positive delta → tension (elongation)
        - Negative delta → compression (shortening)
        """
        if u_e.shape != (4,):
            raise ValueError("u_e must have shape (4,), ordered as (ux_i, uy_i, ux_j, uy_j).")

        c, s = self.direction_cosines(structure)
        delta = np.array([-c, -s, c, s]) @ u_e
        return float(delta)

    def axial_force(self, u_e: np.ndarray, structure) -> float:
        """
        Returns the axial force N [kN].

        Definition
        ----------
        The axial force is obtained from Hooke's law for an axial member:
            N = (EA / L) * delta

        Formula
        -------
        EA_over_L = (E * 1000) * A / L     # 1 MPa = 1000 kN/m^2
        N = EA_over_L * delta

        Where:
            E  : Young's modulus [MPa]
            A  : Cross-sectional area [m^2]
            L  : Bar length [m]
            delta : axial extension from axial_extension(...) [m]

        Notes
        -----
        - Positive N → tension; Negative N → compression.
        - Units: E[MPa] is converted to kN/m^2 to keep force in kN.
        """
        L = self.length(structure)
        if L <= 0 or self.A <= 0 or self.E <= 0:
            raise ValueError("Invalid properties for axial force computation (E, A, or L).")

        delta = self.axial_extension(u_e, structure)   # [m]
        EA_over_L = (self.E * 1000.0) * self.A / L     # [kN/m]
        N = EA_over_L * delta                           # [kN]
        return float(N)


    def axial_stress(self, u_e: np.ndarray, structure, in_mpa: bool = True) -> float:
        """
        Returns the axial stress (sigma).

        Definition
        ----------
        Stress is the axial force divided by the area:
            sigma = N / A

        Formula
        -------
        N = axial_force(u_e, structure)          # [kN]
        sigma_kNm2 = N / A                        # [kN/m^2]
        sigma = sigma_kNm2 / 1000  (if in_mpa)    # [MPa]

        Parameters
        ----------
        u_e : np.ndarray
            Element displacement vector in GLOBAL coordinates (ux_i, uy_i, ux_j, uy_j) [m].
        structure : Structure
            Provides geometry and material properties.
        in_mpa : bool, optional
            If True, return stress in MPa (default). If False, return in kN/m^2.

        Returns
        -------
        float
            Axial stress [MPa] if in_mpa else [kN/m^2].

        Notes
        -----
        - Requires A > 0.
        - Sign follows N: tension positive, compression negative.
        """
        if self.A <= 0:
            raise ValueError("Invalid area for stress computation (A must be > 0).")

        N = self.axial_force(u_e, structure)   # [kN]
        sigma_kNm2 = N / self.A                # [kN/m^2]
        return float(sigma_kNm2 / 1000.0) if in_mpa else float(sigma_kNm2)


    def flip(self) -> None:
        """
        Inverts the bar orientation by swapping its start and end nodes.
        Example
        -------
        Bar AB -> Bar BA (this reverses the local axis direction)

        Before:
            ni = A, nj = B
            Local axis points A → B
            delta > 0  →  tension (elongation)

        After:
            ni = B, nj = A
            Local axis points B → A
            The same deformation now gives delta < 0  →  compression

        Notes
        -----
        - The physical properties (A, E, L) remain unchanged.
        - Only the local coordinate system is reversed, so the sign of delta, N, and σ
        will be inverted in subsequent calculations.
        - Useful for standardizing element orientation or correcting input order.
        """
        self.ni, self.nj = self.nj, self.ni

