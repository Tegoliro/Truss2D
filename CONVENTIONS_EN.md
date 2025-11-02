# CONVENTIONS.md

### --------------------------------------------------------------------------------------------------------------------- ###
### -------------------------------------------------------English------------------------------------------------------- ###
### --------------------------------------------------------------------------------------------------------------------- ###

This document defines the conventions for Truss2D (2D truss, direct stiffness method).
Sections are provided in English first, followed by a technical Portuguese translation.

------------------------------------------------------------

## 1) Coordinates, DOFs and Global Indexing (EN)

Dimension   | DOFs per node | Element nodes | Total DOFs | Matrix size
------------|----------------|----------------|-------------|-------------
1D          | 1 (ux)         | 2              | 2           | 2x2
2D          | 2 (ux, uy)     | 2              | 4           | 4x4
3D          | 3 (ux, uy, uz) | 2              | 6           | 6x6

Global indexing rule (linearization):
dof(ux_i) = 2i,  dof(uy_i) = 2i + 1

------------------------------------------------------------

## 2) Local Stiffness Matrices (EN)

1D Element (bar along X)

k_local(1D) = (EA/L) * [[ 1, -1 ],
                        [ -1, 1 ]]

2D Element (planar truss)

k_local(2D) = (EA/L) * [[  1,  0, -1,  0 ],
                        [  0,  0,  0,  0 ],
                        [ -1,  0,  1,  0 ],
                        [  0,  0,  0,  0 ]]

------------------------------------------------------------

## 3) Transformation Matrices (EN)

2D Transformation Matrix (rotation by θ)

T(2D) = [[  c,  s, 0, 0 ],
         [ -s,  c, 0, 0 ],
         [  0,  0, c, s ],
         [  0,  0,-s, c ]]

k_global = transpose(T) * k_local * T

------------------------------------------------------------

## 4) Summary Table (EN)

System | DOFs per node | Total DOFs | k_local size | Cosines used | T changes per bar
-------|---------------|------------|--------------|--------------|------------------
1D     | 1             | 2          | 2x2          | none         | No
2D     | 2             | 4          | 4x4          | c, s         | Yes
3D     | 3             | 6          | 6x6          | c, s, l      | Yes

------------------------------------------------------------

## 5) Example: Vertical 2D Bar (EN)

A = (2,2), B = (2,5)  →  vertical bar
L = 3,  c = 0,  s = 1

T = [[ 0, 1, 0, 0 ],
     [-1, 0, 0, 0 ],
     [ 0, 0, 0, 1 ],
     [ 0, 0, -1, 0 ]]

k_local = (EA/3) * [[  1, 0, -1, 0 ],
                    [  0, 0,  0, 0 ],
                    [ -1, 0,  1, 0 ],
                    [  0, 0,  0, 0 ]]

k_global = (EA/3) * [[  0, 0,  0,  0 ],
                     [  0, 1,  0, -1 ],
                     [  0, 0,  0,  0 ],
                     [  0, -1, 0,  1 ]]

### --------------------------------------------------------------------------------------------------------------------- ###
### -------------------------------------------------Units and Assembly-------------------------------------------------- ###
### --------------------------------------------------------------------------------------------------------------------- ###

Units (EN)

The Truss2D system follows consistent engineering units for all input data and calculations.
Unless explicitly stated, all values are expressed in the International System (SI) with engineering-scale prefixes.

| Quantity         | Unit | Symbol | Notes                                     |
| ---------------- | ---- | ------ | ----------------------------------------- |
| Force            | kN   | F      | 1 kN = 1000 N                             |
| Length           | m    | L      | Coordinates and displacements             |
| Stress / Modulus | MPa  | σ, E   | 1 MPa = 1000 kN/m²                        |
| Area             | m²   | A      | Cross-sectional area                      |
| Angle            | rad  | θ      | Measured counterclockwise from the X axis |
| Displacement     | m    | u      | Global nodal displacement                 |
| Load             | kN   | P      | External nodal forces                     |

To maintain numerical stability, it is recommended that all geometric data (node coordinates, displacements) remain on the meter
scale, and material properties (E, A) be consistent with kN and MPa.

--------------------------------------------------------------------------

Assembly and DOF Mapping (EN)

Each element connects two nodes, each with two degrees of freedom (ux, uy).
The global system is built by assembling local stiffness matrices according to their global DOF indices.

Global DOF mapping rule:

| Node | DOF_X | DOF_Y |
| ---- | ----- | ----- |
| 0    | 0     | 1     |
| 1    | 2     | 3     |
| 2    | 4     | 5     |
| ...  | ...   | ...   |

The assembler routine follows the standard finite element equation:

K_global = Σ (Tᵀ k_local T)

where each element’s k_local is added into K_global at the corresponding DOF positions.
This process is controlled by a degree-of-freedom map (dof_map) that links each local DOF to its global index.

### --------------------------------------------------------------------------------------------------------------------- ###
### -----------------------------------------------------TL;DR----------------------------------------------------------- ###
### --------------------------------------------------------------------------------------------------------------------- ###

TL;DR (EN)

Each node: 2 DOFs → (ux, uy).
Global indexing: dof(ux_i) = 2i, dof(uy_i) = 2i + 1
Units: kN, m, MPa
Element stiffness: k_global = Tᵀ k_local T
Assembly: K_global = Σ k_global
Displacements: u = K⁻¹ F


