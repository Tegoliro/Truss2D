Folder structure:
Truss2D/
│
├── tests/                       # Testes unit (pytest)
│
├── truss/
│   ├── core/                    # Núcleo matemático e físico
│   │   ├── __init__.py
│   │   ├── assembler.py         # Montagem da matriz global de rigidez
│   │   ├── bc.py                # Condições de contorno (apoios, restrições)
│   │   ├── dofmap.py            # Mapeamento dos graus de liberdade (DOF)
│   │   ├── element.py           # Classe `Element` — Calcula matriz local e esforços
│   │   ├── loads.py             # Carregamentos externos
│   │   ├── node.py              # Classe `Node` — Representa coordenadas, restrições e cargas
│   │   ├── postprocessor.py     # Calcula e exibe resultados (esforços, reações)
│   │   ├── solver.py            # Resolve o sistema linear
│   │   └── structure.py         # Classe `Structure` — Gerencia nós e elementos, monta a matriz global
│   │
│   └── ui/                      # Interface gráfica de usuário (futuro)
│       └── __init__.py
│
│   ├── __init__.py
│   └── __main__.py              # Ponto de entrada do programa (`python -m truss`)
│
├── pyproject.toml               # Configuração do pacote
└── README.md                    # Documentação principal
