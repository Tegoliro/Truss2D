Folder structure:
Truss2D/
│
├── tests/                       # Unit tests (pytest)
│
├── truss/
│   ├── core/                    # Physics and math core
│   │   ├── __init__.py
│   │   ├── assembler.py         # Assembles the global stiffness matrix
│   │   ├── bc.py                # Boundary conditions (supports, restraints)
│   │   ├── dofmap.py            # Degrees of Freedom mapping
│   │   ├── element.py           # Defines the Element class (local stiffness & forces)
│   │   ├── loads.py             # External loads
│   │   ├── node.py              # Defines the Node class (coordinates, loads, constraints)
│   │   ├── postprocessor.py     # Calculates and displays results (forces, reactions)
│   │   ├── solver.py            # Solves the linear system
│   │   └── structure.py         # Manages nodes & elements, builds global stiffness matrix
│   │
│   └── ui/                      # Graphical User Interface (future)
│       └── __init__.py
│
│   ├── __init__.py
│   └── __main__.py              # Entry point (`python -m truss`)
│
├── pyproject.toml               # Package configuration
└── README.md                    # Main documentation
