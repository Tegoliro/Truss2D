from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional
import numpy as np

from .node import Node
from .bar import Bar


@dataclass
class Structure:
    """
    Container for a 2D truss model (direct stiffness method).

    Attributes
    ----------
    nodes : Dict[int, Node]
        Mapping from node id -> Node instance.
    bars : List[Bar]
        List of Bar (truss element) instances.
    index_map : Optional[Dict[int, int]]
        Optional compact node-id -> contiguous index mapping (0..N-1).
        If None, node ids are assumed to be contiguous and zero-based.
    """

    nodes: Dict[int, Node] = field(default_factory=dict)
    bars: List[Bar] = field(default_factory=list)
    index_map: Optional[Dict[int, int]] = None

    # ------------------------------------------------------------------
    # Model management
    # ------------------------------------------------------------------

    def add_node(self, node: Node) -> None:
        """
        Add a Node to the model.

        Parameters
        ----------
        node : Node
            Node instance to be inserted into the 'nodes' dict, keyed by node.id.
        """
        pass

    def add_bar(self, bar: Bar) -> None:
        """
        Add a Bar (truss element) to the model.

        Parameters
        ----------
        bar : Bar
            Bar instance appended to 'bars'.
        """
        pass

    def rebuild_index_map(self) -> None:
        """
        Build a compact node-id -> contiguous index mapping (0..N-1).

        Notes
        -----
        Useful if node ids are not guaranteed to be contiguous.
        """
        pass

    def num_nodes(self) -> int:
        """
        Return the number of nodes in the structure.

        Returns
        -------
        int
        """
        pass

    def num_dofs(self) -> int:
        """
        Return the total number of global DOFs (2 * num_nodes).

        Returns
        -------
        int
        """
        pass

    def dofs_for_node(self, node_id: int) -> Tuple[int, int]:
        """
        Return the global DOF indices (ux, uy) for the given node id.

        Parameters
        ----------
        node_id : int
            Node identifier.

        Returns
        -------
        (int, int)
            (ux_index, uy_index), using index_map if present; otherwise 2*id and 2*id+1.
        """
        pass

    # ------------------------------------------------------------------
    # Validation
    # ------------------------------------------------------------------

    def validate(self) -> None:
        """
        Validate the entire model: nodes, bars, geometry and properties.

        Notes
        -----
        - Should call bar.validate(self) for each element.
        - Should check for missing node references, duplicates, etc.
        """
        pass

    # ------------------------------------------------------------------
    # Assembly
    # ------------------------------------------------------------------

    def assemble_K(self) -> np.ndarray:
        """
        Assemble and return the global stiffness matrix K.

        Returns
        -------
        np.ndarray
            Global stiffness matrix with shape (ndof, ndof).
        """
        pass

    def assemble_F(self) -> np.ndarray:
        """
        Assemble and return the global load vector F from nodal loads.

        Returns
        -------
        np.ndarray
            Global load vector with shape (ndof,).
        """
        pass

    # ------------------------------------------------------------------
    # Boundary conditions and solve
    # ------------------------------------------------------------------

    def apply_boundary_conditions(
        self, K: np.ndarray, F: np.ndarray
    ) -> Tuple[np.ndarray, np.ndarray, List[int]]:
        """
        Apply boundary conditions to K and F (e.g., by reduction or penalty method).

        Parameters
        ----------
        K : np.ndarray
            Assembled global stiffness matrix.
        F : np.ndarray
            Assembled global load vector.

        Returns
        -------
        (np.ndarray, np.ndarray, List[int])
            (K_reduced, F_reduced, free_dofs)
        """
        pass

    def solve(self) -> np.ndarray:
        """
        Solve the global linear system and return the displacement vector U.

        Returns
        -------
        np.ndarray
            Global displacement vector with shape (ndof,).
        """
        pass

    # ------------------------------------------------------------------
    # Post-processing helpers
    # ------------------------------------------------------------------

    def get_element_displacements(self, U: np.ndarray, bar: Bar) -> np.ndarray:
        """
        Extract the element displacement vector u_e = [ux_i, uy_i, ux_j, uy_j] from global U.

        Parameters
        ----------
        U : np.ndarray
            Global displacement vector (solution).
        bar : Bar
            Element for which the local vector is required.

        Returns
        -------
        np.ndarray
            Element displacement vector with shape (4,).
        """
        pass

    def element_results(self, U: np.ndarray) -> List[dict]:
        """
        Compute per-element results (delta, N, sigma) for all bars.

        Parameters
        ----------
        U : np.ndarray
            Global displacement vector.

        Returns
        -------
        List[dict]
            One dict per bar, e.g.:
            {'bar_id': int, 'name': str, 'delta': float, 'N_kN': float, 'sigma_MPa': float}
        """
        pass

    # ------------------------------------------------------------------
    # Utilities
    # ------------------------------------------------------------------

    def assemble_reactions(self, U: np.ndarray) -> np.ndarray:
        """
        Compute support reactions R = K*U - F (using the full/unreduced K and F).

        Parameters
        ----------
        U : np.ndarray
            Global displacement vector.

        Returns
        -------
        np.ndarray
            Reaction vector with shape (ndof,).
        """
        pass

    def clear_results(self) -> None:
        """
        Clear result fields on nodes (e.g., ux, uy) prior to a new analysis.
        """
        pass
