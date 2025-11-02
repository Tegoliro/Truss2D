from dataclasses import dataclass

@dataclass
class Node:
    """
    Represents a 2D truss node.

    Attributes
    ----------
    id : int
        Unique numeric ID of the node (used for global indexing).
    name : str
        Optional label or name for the node (used in the interface or reports).
    x, y : float
        Coordinates in meters.
    fx, fy : float
        External forces applied at the node [kN]. Default = 0.
    fix_ux, fix_uy : bool
        Boundary conditions (True = restrained).
    ux, uy : float | None
        Global displacements in meters, set to None before analysis.

    Notes
    -----
    - Units: forces in kN, lengths in meters.
    - Displacements (`ux`, `uy`) are **global**, not local.
    - They remain `None` until the solver computes the results.
    """
    id: int
    name: str
    x: float
    y: float
    fx: float = 0.0
    fy: float = 0.0
    fix_ux: bool = False
    fix_uy: bool = False
    ux: float | None = None
    uy: float | None = None

    # ----------------------------------------------------
    # Methods
    # ----------------------------------------------------

    def set_load(self, fx: float = 0.0, fy: float = 0.0) -> None:
        """
        Sets the external nodal forces.

        Parameters
        ----------
        fx : float, optional
            Force applied in the global X direction [kN].
        fy : float, optional
            Force applied in the global Y direction [kN].

        Notes
        -----
        This method replaces any existing forces.
        """
        self.fx = fx
        self.fy = fy
    
    def add_load(self, dfx: float = 0.0,dfy: float = 0.0) -> None:
        """
        Adds incremental loads to the current nodal forces.

        Parameters
        ----------
        dfx : float, optional
            Incremental force in X [kN].
        dfy : float, optional
            Incremental force in Y [kN].

        Notes
        -----
        This method *adds* to existing forces instead of replacing them.
        Useful when multiple loads act on the same node.
        """
        self.fx += dfx
        self.fy += dfy

    def clear_loads(self) -> None:
        """
        Resets all external forces to zero.

        Notes
        -----
        Sets both `fx` and `fy` to 0.0.
        """
        self.fx = 0.0
        self.fy = 0.0

    def fix(self, ux: bool= False, uy: bool = False) -> None:
        """
        Defines boundary conditions (supports).

        Parameters
        ----------
        ux : bool, optional
            If True, fix the displacement in X.
        uy : bool, optional
            If True, fix the displacement in Y.

        Notes
        -----
        Typical combinations:
            - (True, True)   → pinned support
            - (True, False)  → vertical roller
            - (False, True)  → horizontal roller
            - (False, False) → free node
        """
        self.fix_ux = ux
        self.fix_uy = uy
    
    def as_tuple(self) -> tuple[float, float]:
        """
        Returns the node coordinates.

        Returns
        -------
        tuple of float
            (x, y) coordinates of the node in meters.
        """
        return (self.x, self.y)
    
    def is_fixed(self) -> bool:
        """
        Checks if the node is fully fixed.

        Returns
        -------
        bool
            True if both ux and uy are fixed.
        """
        return self.fix_ux and self.fix_uy
    
    def is_fixed_x(self) -> bool:
        """
        Checks if the node is fixed in X.

        Returns
        -------
        bool
            True if ux is fixed.
        """
        return self.fix_ux
    
    def is_fixed_y(self) -> bool:
        """
        Checks if the node is fixed in Y.

        Returns
        -------
        bool
            True if uy is fixed.
        """
        return self.fix_uy
    
    def reset_results(self) -> None:
        """
        Reset displacements after analysis.

        Notes
        -----
        Sets both `ux` and `uy` back to None.
        This is useful before running a new analysis.
        """
        self.ux = None
        self.uy = None
