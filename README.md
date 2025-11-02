# 🏗️ Truss2D

**Truss2D** — 2D truss analysis software built in Python 3.13 using the **Direct Stiffness Method**.  
Developed for academic and educational purposes within *Static Physics / Structural Engineering*.

---

## 📂 Documentation

### EN
To understand the code organization, see:
- [ARCHITECTURE_EN.md](ARCHITECTURE_EN.md)
- [ARCHITECTURE_PT.md](ARCHITECTURE_PT.md)

---

### PT
Para entender a organização do código, consulte:
- [ARCHITECTURE_PT.md](ARCHITECTURE_PT.md)
- [ARCHITECTURE_EN.md](ARCHITECTURE_EN.md)

---

## ⚙️ Requirements

- Python 3.13+
- `numpy`
- `pytest` (for tests)

---

## 🚀 How to Run

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
python -m truss
```

---

## 📚 Theoretical Basis

Implements the **Direct Stiffness Method** for planar trusses:

- Local stiffness matrix derivation (`k_local`)
- Global transformation (`k_global`)
- Assembly of the global system (`K·u = F`)
- Computation of reactions and member forces

---

## 🧪 Tests

Run all tests:
```bash
pytest
```

---

## 📜 License

Licensed under the [MIT License](LICENSE).  
You are free to use, modify, and distribute this software with attribution.

---

## 👤 Author

**Luiz Felipe Bottura Manteiga**  
Academic Project — Static Physics / Structural Engineering  
© 2025 · Python 3.13
