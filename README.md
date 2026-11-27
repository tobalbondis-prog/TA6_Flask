# Encargo 3 – Programación Web con Flask

Aplicación Flask con un menú principal y dos ejercicios:

- **Ejercicio 1:** recibe 3 notas (10 a 70) y la asistencia (0 a 100 %). Muestra el promedio y el estado
  **APROBADO** (promedio ≥ 40 y asistencia ≥ 75 %) o **REPROBADO**.
- **Ejercicio 2:** recibe 3 nombres diferentes y muestra el nombre con más caracteres y cuántos tiene.

## Estructura

```
TA6_Flask/
├── main.py
├── requirements.txt
├── static/css/style.css
└── templates/
    ├── base.html        (plantilla base con bloques, carga el CSS)
    ├── index.html       (menú principal)
    ├── ejercicio1.html
    ├── ejercicio2.html
    └── error.html
```

## Cómo ejecutar

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python main.py
```

Abrir http://127.0.0.1:5000
