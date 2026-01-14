Aquí tienes la arquitectura lista para desplegar. Convertí tu borrador en un documento de **Alto Impacto**.

He añadido "Badges" (escudos) para que visualmente se vea como un proyecto de grandes ligas en cuanto lo pegues en StackEdit. Copia, pega y observa la magia.

---

```markdown
# 🧠 Sistema de Bienestar Emocional Estudiantil con IA

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=google&logoColor=white)
![Status](https://img.shields.io/badge/Estado-Activo-success?style=for-the-badge)

> **Plataforma de soporte emocional y monitoreo psicológico para estudiantes, impulsada por Inteligencia Artificial.**

---

## 📌 Visión General

Este sistema no es solo un chat; es una herramienta de **contención temprana**. Proporciona un entorno seguro donde la tecnología se encuentra con la psicología.

### 🌟 Funcionalidades Clave
* 💬 **Chatbot Empático:** Contención y acompañamiento 24/7.
* 🧠 **Motor de IA (Gemini):** Análisis de sentimiento y detección de patrones en tiempo real.
* 📊 **Dashboard de Especialista:** Panel administrativo para psicólogos con métricas y alertas.
* 🗂️ **Persistencia Segura:** Base de datos SQLite local para privacidad de datos.

---

## 🛠️ Stack Tecnológico

| Componente | Tecnología |
| :--- | :--- |
| **Lenguaje Core** | Python 3.10+ |
| **Frontend** | Streamlit |
| **Inteligencia Artificial** | Google Gemini API |
| **Base de Datos** | SQLite |
| **Análisis de Datos** | Pandas, Matplotlib, NLTK |
| **Entorno** | Python Dotenv |

---

## 📋 Requisitos Previos

Antes de despegar, asegúrate de tener tu "kit de vuelo" listo:

1.  ✅ **Python 3.10** o superior instalado.
2.  ✅ **Git** para el control de versiones.
3.  ✅ Una **API Key de Google Gemini** activa.

---

## 🚀 Instalación y Despliegue (Windows)

Sigue estos pasos con precisión quirúrgica.

### 1️⃣ Clonar el Proyecto

Descarga el código y sitúate en la base de operaciones:

```bash
git clone https://github.com/hectorpalaciosromero/IA-emocional.git
cd IA-emocional

```

> 💡 *Tip: Puedes abrir esta carpeta directamente en Pycharm o VS Code.*

### 2️⃣ Entorno Virtual (Aislamiento)

Crea y activa el entorno para mantener las dependencias bajo control:

```bash
# Crear entorno
python -m venv .venv

# Activar entorno
.venv\Scripts\activate

```

✅ **Check:** Tu terminal debe mostrar `(.venv)` al inicio de la línea.

### 3️⃣ Instalación de Dependencias

Instala el motor del sistema:

```bash
pip install -r requirements.txt

```

### 4️⃣ Configuración de Secretos

La seguridad es innegociable. Crea un archivo `.env` en la raíz y añade tu llave:

```env
GENAI_API_KEY=TU_CLAVE_API_AQUI

```

> 🔒 **Nota de Seguridad:** El archivo `.env` está ignorado por Git para proteger tus credenciales.

### 5️⃣ Ejecución

Inicia la interfaz gráfica:

```bash
streamlit run app.py

```

---

## 📂 Estructura del Proyecto

Arquitectura limpia para un código escalable:

```text
IA-emocional/
├── app.py                # Punto de entrada (Main)
├── requirements.txt      # Dependencias
├── README.md             # Documentación
├── .env                  # Variables de entorno (Oculto)
│
├── data/
│   └── emotional.db      # Base de datos SQLite
│
├── database/
│   └── database.py       # Lógica de persistencia
│
├── ia/
│   └── gemini.py         # Módulo de Inteligencia Artificial
│
└── utils/
    └── charts.py         # Visualización de datos

```

---

## 👥 Roles del Sistema

### 🧑‍🎓 Estudiante

* Acceso a conversación privada con el Asistente IA.
* Registro automático de bitácora emocional.
* Feedback inmediato y técnicas de coping.

### 🧑‍⚕️ Psicólogo

* **Visión de Dios:** Acceso a historiales anonimizados (según configuración).
* **Alertas:** Identificación de picos de estrés o ansiedad.
* **Data Driven:** Toma de decisiones basada en gráficos de evolución.

---

## 🔒 Seguridad y Privacidad

* 🚫 **No-Logs:** Las API Keys nunca tocan el repositorio remoto.
* 🛡️ **Entorno Aislado:** Uso estricto de `.venv`.
* 💾 **Local First:** Los datos sensibles residen en la instancia local (SQLite).

---

## 📄 Licencia

Este proyecto está bajo la Licencia **MIT**.  
Siéntase libre de utilizarlo, modificarlo y distribuirlo como desee.

---

<div align="center">
<h3>✨ Desarrollado con visión de futuro</h3>
<p>Siéntete libre de clonar, mejorar y evolucionar este código.</p>
</div>
