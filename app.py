import pandas as pd
import plotly.express as px
import streamlit as st

# ---------------------------------------------------------
# Configuración general y estética
# ---------------------------------------------------------
st.set_page_config(
    page_title="Radiografía de Datos · LATAM",
    page_icon="📊",
    layout="wide",
)

px.defaults.template = "plotly_white"
AZUL = "#24549C"
VERDE = "#007F77"

URL_CSV = (
    "https://docs.google.com/spreadsheets/d/e/"
    "2PACX-1vTwe9m8J3s4ss--9AlgWhnzEn3O0lIwn9zNVovPJVYJUFWilgwKu2rmUdxzIMSEMqALW1exzviq07QR/"
    "pub?gid=202202141&single=true&output=csv"
)

NOMBRES = {
    "Timestamp": "marca_temporal",
    "¿En qué país resides actualmente?": "pais",
    "¿En qué rango de edad te encuentras?": "edad",
    "¿Cuál es el nivel de estudios más alto que has alcanzado?": "educacion",
    "¿Cuál es tu principal área de formación académica?": "formacion",
    "¿Cuál es tu situación laboral actual?": "situacion_laboral",
    "¿En qué sector económico desarrollas tu actividad principal?": "sector",
    "¿Cuántos años completos de experiencia laboral tienes?": "experiencia",
    "¿Qué relación tienen tus actividades laborales con el análisis de datos?": "relacion_datos",
    "¿Cómo calificas tu dominio de cada herramienta? [Excel]": "excel",
    "¿Cómo calificas tu dominio de cada herramienta? [Python]": "python",
    "¿Cómo calificas tu dominio de cada herramienta? [SQL]": "sql",
    "¿Cómo calificas tu dominio de cada herramienta? [Power BI]": "power_bi",
    "¿Cómo calificas tu dominio de cada herramienta? [R]": "r",
    "¿Cómo calificas tu dominio de cada herramienta? [Tableau]": "tableau",
    "¿Cómo calificas tu dominio de cada herramienta? [Looker Studio]": "looker_studio",
    "¿Cómo calificas tu dominio de cada herramienta? [Databricks]": "databricks",
    "¿Cómo calificas tu dominio de cada herramienta? [Git y GitHub]": "git",
    "¿Qué herramientas utilizas con mayor frecuencia en el trabajo o en tus estudios?": "herramientas",
    "¿Qué herramienta te interesa más aprender o fortalecer?": "herramienta_interes",
    "¿Con qué frecuencia utilizas herramientas de inteligencia artificial generativa?": "frecuencia_ia",
    "¿Qué herramientas de inteligencia artificial utilizas?": "herramientas_ia",
    "¿Para qué actividades utilizas inteligencia artificial?": "actividades_ia",
    "¿Cuántas horas semanales estimas que ahorras utilizando IA?": "horas_ahorro",
    "¿En qué medida consideras que la IA ha mejorado tu productividad?": "productividad",
    "¿Qué áreas te interesa desarrollar profesionalmente?": "intereses",
}

NIVELES = {
    "excel": "Excel",
    "python": "Python",
    "sql": "SQL",
    "power_bi": "Power BI",
    "r": "R",
    "tableau": "Tableau",
    "looker_studio": "Looker Studio",
    "databricks": "Databricks",
    "git": "Git y GitHub",
}

ORDEN_IA = [
    "Nunca",
    "Menos de una vez al mes",
    "Algunas veces al mes",
    "Una vez por semana",
    "Varias veces por semana",
    "Todos los días",
]


# ---------------------------------------------------------
# Carga y preparación de datos
# ---------------------------------------------------------
@st.cache_data(ttl=300)
def cargar_datos(url: str) -> pd.DataFrame:
    preguntas = [titulo for titulo in NOMBRES if titulo != "Timestamp"]
    respuestas = pd.read_csv(url, usecols=preguntas, encoding="utf-8-sig")
    df = respuestas.rename(columns=NOMBRES)

    numericas = ["experiencia", "horas_ahorro", "productividad"] + list(NIVELES.keys())
    for col in numericas:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


df = cargar_datos(URL_CSV)

if df.empty:
    st.warning("La hoja todavía no muestra envíos. Intenta actualizar en unos minutos.")
    st.stop()

# ---------------------------------------------------------
# Barra lateral (filtros y controles)
# ---------------------------------------------------------
st.sidebar.title("🎛️ Filtros y controles")

if st.sidebar.button("🔄 Actualizar datos desde Google Sheets", use_container_width=True):
    st.cache_data.clear()
    st.rerun()

paises_disponibles = sorted(df["pais"].dropna().unique().tolist())
pais_elegido = st.sidebar.selectbox(
    "País de residencia",
    options=["Todos"] + paises_disponibles,
    index=0,
)

grupo = df.copy() if pais_elegido == "Todos" else df[df["pais"] == pais_elegido].copy()

st.sidebar.divider()
st.sidebar.caption(
    "Los datos provienen del CSV publicado de la encuesta. "
    "La caché se refresca automáticamente cada 5 minutos."
)

# ---------------------------------------------------------
# Encabezado y métricas clave
# ---------------------------------------------------------
st.title("📊 ¿Qué herramientas usa el grupo y cuáles quiere aprender?")
st.markdown(
    "**Dashboard con Python y Streamlit · Sesión 3** — *Radiografía de los profesionales de datos en Latinoamérica*"
)

if grupo.empty:
    st.warning("No hay respuestas para el filtro seleccionado.")
    st.stop()

frecuencia = grupo["frecuencia_ia"].dropna()
usuarios_ia = grupo[grupo["frecuencia_ia"].notna() & (grupo["frecuencia_ia"] != "Nunca")]

pct_ia_str = f"{len(usuarios_ia) / len(frecuencia):.1%}" if len(frecuencia) > 0 else "N/D"
med_exp_str = f"{grupo['experiencia'].median():g} años" if grupo["experiencia"].count() > 0 else "N/D"
med_ahorro_str = (
    f"{usuarios_ia['horas_ahorro'].median():g} h/sem"
    if usuarios_ia["horas_ahorro"].count() > 0
    else "N/D"
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Envíos seleccionados", len(grupo))
col2.metric("Usan IA generativa", pct_ia_str)
col3.metric("Mediana de experiencia", med_exp_str)
col4.metric("Mediana de ahorro IA", med_ahorro_str)

with st.expander("📋 Ver control de respuestas disponibles por variable"):
    control = ["pais", "experiencia", "python", "frecuencia_ia", "horas_ahorro", "productividad"]
    st.dataframe(grupo[control].count().to_frame("Respuestas disponibles"), use_container_width=True)

st.divider()

# ---------------------------------------------------------
# 1. Perfil del grupo
# ---------------------------------------------------------
st.header("1. Perfil del grupo")

col_perfil_1, col_perfil_2 = st.columns(2)

with col_perfil_1:
    variable_perfil = st.selectbox(
        "Explorar distribución por:",
        options=["pais", "formacion", "sector"],
        format_func=lambda v: {
            "pais": "País de residencia",
            "formacion": "Área de formación",
            "sector": "Sector económico",
        }[v],
    )
    titulos_perfil = {
        "pais": "país de residencia",
        "formacion": "área de formación",
        "sector": "sector económico",
    }
    conteo = grupo[variable_perfil].value_counts().sort_values()
    tabla_perfil = conteo.rename_axis("categoria").reset_index(name="envios")

    if not tabla_perfil.empty:
        fig_perfil = px.bar(
            tabla_perfil,
            x="envios",
            y="categoria",
            orientation="h",
            text="envios",
            title=f"Respuestas por {titulos_perfil[variable_perfil]}",
            labels={"envios": "Envíos", "categoria": ""},
            color_discrete_sequence=[AZUL],
            height=max(320, 120 + 32 * len(tabla_perfil)),
        )
        fig_perfil.update_yaxes(type="category")
        st.plotly_chart(fig_perfil, use_container_width=True)
    else:
        st.info("Sin datos para esta variable.")

with col_perfil_2:
    st.write("")  # Alineación visual suave
    st.write("")
    if grupo["experiencia"].count() > 0:
        fig_exp = px.histogram(
            grupo,
            x="experiencia",
            color_discrete_sequence=[VERDE],
            title="Experiencia laboral en intervalos de cinco años",
            labels={"experiencia": "Años completos"},
            height=max(320, 380),
        )
        fig_exp.update_traces(xbins=dict(start=0, end=65, size=5))
        fig_exp.update_layout(bargap=0.08, yaxis_title="Envíos")
        st.plotly_chart(fig_exp, use_container_width=True)
    else:
        st.info("Sin datos de experiencia laboral.")

st.divider()

# ---------------------------------------------------------
# 2. Dominio, uso e interés en herramientas
# ---------------------------------------------------------
st.header("2. Comparar dominio, uso e interés en herramientas")

distribucion = {
    etiqueta: grupo[columna].value_counts().reindex(range(5), fill_value=0)
    for columna, etiqueta in NIVELES.items()
}
matriz = pd.DataFrame(distribucion).T
matriz.columns = [
    "0 · Sin conocimientos",
    "1 · Básico",
    "2 · Intermedio",
    "3 · Avanzado",
    "4 · Experto",
]

fig_heatmap = px.imshow(
    matriz,
    text_auto=True,
    aspect="auto",
    color_continuous_scale="Blues",
    zmin=0,
    title="Dominio declarado por herramienta (autoevaluación)",
    labels={"x": "Nivel", "y": "", "color": "Envíos"},
    height=460,
)
fig_heatmap.update_xaxes(side="bottom")
st.plotly_chart(fig_heatmap, use_container_width=True)

col_h1, col_h2 = st.columns(2)

with col_h1:
    opciones_uso = grupo["herramientas"].dropna().astype(str).str.split(", ")
    menciones_uso = opciones_uso.explode().str.strip()
    uso = menciones_uso.value_counts().sort_values().rename_axis("opcion").reset_index(name="menciones")

    if not uso.empty:
        uso["porcentaje"] = 100 * uso["menciones"] / len(opciones_uso)
        fig_uso = px.bar(
            uso,
            x="porcentaje",
            y="opcion",
            orientation="h",
            text="porcentaje",
            hover_data=["menciones"],
            range_x=[0, 115],
            color_discrete_sequence=[VERDE],
            title=f"Uso frecuente · {len(opciones_uso)} respuestas",
            labels={"porcentaje": "% de respuestas", "opcion": "", "menciones": "Menciones"},
            height=max(340, 140 + 30 * len(uso)),
        )
        fig_uso.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
        fig_uso.update_xaxes(ticksuffix="%")
        st.plotly_chart(fig_uso, use_container_width=True)
    else:
        st.info("Sin respuestas de uso frecuente.")

with col_h2:
    preferencias = (
        grupo["herramienta_interes"]
        .value_counts()
        .sort_values()
        .rename_axis("herramienta")
        .reset_index(name="envios")
    )

    if not preferencias.empty:
        fig_interes = px.bar(
            preferencias,
            x="envios",
            y="herramienta",
            orientation="h",
            text="envios",
            title="Herramienta que más interesa aprender o fortalecer",
            labels={"envios": "Envíos", "herramienta": ""},
            color_discrete_sequence=[AZUL],
            height=max(340, 130 + 30 * len(preferencias)),
        )
        st.plotly_chart(fig_interes, use_container_width=True)
    else:
        st.info("Sin respuestas de herramienta de interés.")

st.divider()

# ---------------------------------------------------------
# 3. Inteligencia Artificial
# ---------------------------------------------------------
st.header("3. Uso de inteligencia artificial generativa")

col_ia1, col_ia2 = st.columns(2)

with col_ia1:
    if not frecuencia.empty:
        conteo_ia = frecuencia.value_counts().reindex(ORDEN_IA, fill_value=0)
        tabla_ia = conteo_ia.rename_axis("frecuencia").reset_index(name="envios")
        fig_ia_freq = px.bar(
            tabla_ia,
            x="frecuencia",
            y="envios",
            text="envios",
            title="Frecuencia de uso de IA generativa",
            color_discrete_sequence=[AZUL],
            labels={"frecuencia": "", "envios": "Envíos"},
            height=380,
        )
        fig_ia_freq.update_xaxes(tickangle=-25)
        st.plotly_chart(fig_ia_freq, use_container_width=True)
    else:
        st.info("Sin datos de frecuencia de uso de IA.")

with col_ia2:
    pares = usuarios_ia[["horas_ahorro", "productividad"]].dropna()
    puntos = pares.groupby(["horas_ahorro", "productividad"]).size().reset_index(name="envios")

    if not puntos.empty:
        fig_scatter = px.scatter(
            puntos,
            x="horas_ahorro",
            y="productividad",
            size="envios",
            size_max=27,
            title=f"Ahorro y mejora percibida · {len(pares)} respuestas",
            labels={
                "horas_ahorro": "Horas ahorradas por semana",
                "productividad": "Mejora percibida (1 a 10)",
                "envios": "Envíos",
            },
            color_discrete_sequence=[VERDE],
            height=380,
        )
        fig_scatter.update_yaxes(range=[0.5, 10.5], dtick=1)
        fig_scatter.update_xaxes(rangemode="tozero")
        st.plotly_chart(fig_scatter, use_container_width=True)
    else:
        st.info("Aún no hay respuestas con horas de ahorro y productividad para este grupo.")

st.divider()

# ---------------------------------------------------------
# 4. Áreas de interés profesional
# ---------------------------------------------------------
st.header("4. Áreas de interés profesional")

variable_area = st.selectbox(
    "Selecciona la pregunta de selección múltiple:",
    options=["intereses", "actividades_ia", "herramientas_ia"],
    format_func=lambda v: {
        "intereses": "Áreas profesionales que interesa desarrollar",
        "actividades_ia": "Actividades para las que se utiliza IA",
        "herramientas_ia": "Herramientas de IA utilizadas",
    }[v],
)

titulos_area = {
    "intereses": "Áreas profesionales con más menciones",
    "actividades_ia": "Actividades de IA con más menciones",
    "herramientas_ia": "Herramientas de IA con más menciones",
}

areas = grupo[variable_area].dropna().astype(str).str.split(", ").explode().str.strip()
ranking = areas.value_counts().head(10).sort_values().rename_axis("area").reset_index(name="menciones")

if not ranking.empty:
    fig_areas = px.bar(
        ranking,
        x="menciones",
        y="area",
        orientation="h",
        text="menciones",
        title=titulos_area[variable_area],
        labels={"area": "", "menciones": "Menciones"},
        color_discrete_sequence=[AZUL],
        height=max(320, 140 + 35 * len(ranking)),
    )
    st.plotly_chart(fig_areas, use_container_width=True)
else:
    st.info("Sin respuestas disponibles para esta pregunta.")

# ---------------------------------------------------------
# 5. Guía de interpretación
# ---------------------------------------------------------
st.divider()
st.header("5. Propuesta para el próximo taller")
st.markdown(
    """
> Propondría un taller de **___** para un nivel **___**. De **___** respuestas, **___** eligieron esa herramienta como prioridad.
> La distribución de niveles sugiere que conviene empezar por **___**.
"""
)