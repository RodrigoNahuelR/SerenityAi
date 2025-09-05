# SerenityAI

SerenityAI es un servicio de análisis de contenido orientado a la salud digital. Su primer objetivo es **analizar el contenido que consume el usuario** (inicialmente texto) y devolver métricas/insights útiles a través de una API.

---

## ✨ Características (MVP)

- API con **FastAPI**.
- Pipeline inicial de análisis de texto:
  - **Limpieza** básica (lowercase, remoción de URLs y símbolos).
  - **Métrica simple**: recuento de palabras.
- Diseño modular para crecer hacia:
  - Análisis de **sentimiento** y **emociones**.
  - Nuevas modalidades (imágenes, audio, vídeo).
  - Persistencia, autenticación y dashboards.

---

## 📂 Estructura del proyecto

serenityAI/
│── app/
│ ├── init.py
│ ├── main.py # Punto de entrada (FastAPI)
│ ├── models/
│ │ └── request_models.py
│ ├── routes/
│ │ └── analyzer.py
│ ├── services/
│ │ └── analyzer.py
│ └── utils/
│ └── text_cleaner.py
│
│── data/
│ ├── raw/
│ └── processed/
│
│── notebooks/
│── tests/
│── requirements.txt
│── README.md
│── .gitignore

> Nota: Asegúrate de que **todas** las carpetas dentro de `app/` tengan `__init__.py` para que Python las trate como paquetes.

---
