# 📊 Radiografía de los Profesionales de Datos en Latinoamérica

Dashboard interactivo desarrollado con **Python**, **Streamlit**, **Pandas** y **Plotly** para analizar los resultados de la encuesta *Radiografía de los profesionales de datos en Latinoamérica* (Sesión 3 · Instituto de Analítica y Negocios).

👉 Ver el dashboard en vivo: https://dashboard3-3ahainfdibhcpl8b8msw3h.streamlit.app/

La aplicación permite explorar el perfil de los participantes y responder una pregunta clave para la planificación académica: **¿Conviene elegir para el próximo taller la herramienta más utilizada o aquella que más personas desean aprender?**

---

## 🚀 Características principales

* **Conexión en vivo con Google Sheets:** Lee directamente el CSV publicado de Google Forms y renombra los encabezados para facilitar el análisis.
* **Filtros dinámicos en barra lateral:** Permite filtrar todas las visualizaciones por **país de residencia** o analizar la encuesta completa (`Todos`).
* **Caché inteligente y actualización manual:** Utiliza `@st.cache_data` (con refresco automático cada 5 minutos) junto con un botón para forzar la lectura de nuevas respuestas.
* **Indicadores clave (`st.metric`):** Muestra el total de envíos filtrados, porcentaje de uso de IA generativa, mediana de años de experiencia y mediana de horas semanales ahorradas.
* **Visualizaciones interactivas con Plotly:**
  1. **Perfil del grupo:** Distribución por país, área de formación o sector económico, e histograma de experiencia laboral en intervalos de 5 años.
  2. **Herramientas de datos:** Mapa de calor de dominio declarado (niveles 0 a 4), porcentaje de uso frecuente (selección múltiple) y herramienta prioritaria para aprender.
  3. **Inteligencia Artificial:** Frecuencia de uso y gráfico de burbujas que relaciona horas semanales ahorradas con mejora percibida de productividad.
  4. **Áreas de interés:** Ranking Top 10 de intereses profesionales, actividades con IA y herramientas de IA utilizadas.

---

## 🛠️ Requisitos e instalación

Asegúrate de tener instalado **Python 3.9 o superior**.

1. **Clona este repositorio:**
   ```bash
   git clone https://github.com/tu-usuario/tu-repositorio.git
   cd tu-repositorio
   ```

2. **(Opcional) Crea y activa un entorno virtual:**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En macOS / Linux:
   source venv/bin/activate
   ```

3. **Instala las dependencias:**
   ```bash
   pip install streamlit pandas plotly
   ```

---

## ▶️ Ejecución

Inicia la aplicación de Streamlit ejecutando en tu terminal:

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`.

---

## 📂 Estructura sugerida del repositorio

```text
├── app.py              # Aplicación principal en Streamlit
├── sesion_3.py         # Script base exportado desde Google Colab
├── requirements.txt    # Dependencias del proyecto (streamlit, pandas, plotly)
└── README.md           # Documentación del proyecto
```

---

## ☁️ Despliegue en Streamlit Community Cloud

Si deseas publicar este dashboard en la web de forma gratuita:

1. Sube `app.py`, `README.md` y un archivo `requirements.txt` (con `streamlit`, `pandas` y `plotly`) a tu repositorio de GitHub.
2. Ingresa a [share.streamlit.io](https://share.streamlit.io/) e inicia sesión con tu cuenta de GitHub.
3. Haz clic en **New app**, selecciona tu repositorio, la rama (`main`) y el archivo principal (`app.py`).
4. Presiona **Deploy**.

---

## 📝 Fuente de datos

Los datos provienen de la hoja de respuestas publicada en formato CSV de la encuesta *Radiografía de los profesionales de datos en Latinoamérica*. Las respuestas omitidas en preguntas condicionales (por ejemplo, quienes indican que **Nunca** usan IA) se conservan como valores faltantes (`NaN`) para no distorsionar las medianas ni los conteos.
