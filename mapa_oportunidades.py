import folium
import requests
import streamlit as st

from elasticsearch import Elasticsearch
from comparador import agregar_punto, mostrar_barra_comparacion
from streamlit_folium import st_folium


# ==========================================================
# CONFIGURACION
# ==========================================================

ES_URL = "http://localhost:9200"
API_URL = "http://localhost:5001"

GIROS = {
    "Abarrotes": "Abarrotes",
    "Papelerías": "Papelerias",
    "Cafeterías": "Cafeterias",
    "Farmacias": "Farmacias",
}

UMBRALES = {
    "Abarrotes": (26.56, 57.91),
    "Papelerias": (7.61, 16.32),
    "Cafeterias": (2.63, 12.25),
    "Farmacias": (3.39, 9.17),
}

COLORES = {
    "Baja": "#E76F51",
    "Media": "#F4B942",
    "Alta": "#2A9D8F",
    "Sin evaluar": "#9CA3AF",
}

TILES = (
    "https://server.arcgisonline.com/ArcGIS/rest/services/"
    "World_Street_Map/MapServer/tile/{z}/{y}/{x}"
)

ATRIBUCION = (
    "Tiles © Esri — Sources: Esri, OpenStreetMap contributors"
)


# ==========================================================
# CONEXIONES Y CONSULTAS
# ==========================================================

@st.cache_resource
def conectar_es_oportunidades():
    return Elasticsearch(ES_URL)


@st.cache_data(ttl=3600, show_spinner=False)
def cargar_zonas():
    es = conectar_es_oportunidades()

    respuesta = es.search(
        index="commercial_zones",
        size=1000,
        query={"match_all": {}}
    )

    return [
        hit["_source"]
        for hit in respuesta["hits"]["hits"]
    ]


def buscar_zona(lat, lon):
    es = conectar_es_oportunidades()

    respuesta = es.search(
        index="commercial_zones",
        size=1,
        query={
            "geo_shape": {
                "geometry_geojson": {
                    "shape": {
                        "type": "point",
                        "coordinates": [float(lon), float(lat)]
                    },
                    "relation": "intersects"
                }
            }
        }
    )

    hits = respuesta["hits"]["hits"]

    return hits[0]["_source"] if hits else None


@st.cache_data(ttl=3600, show_spinner=False)
def consultar_analisis(lat, lon):
    resultados = {}

    for endpoint in ("predict", "profile"):
        respuesta = requests.post(
            f"{API_URL}/{endpoint}",
            json={
                "latitude": lat,
                "longitude": lon
            },
            timeout=120
        )

        respuesta.raise_for_status()
        resultados[endpoint] = respuesta.json()

    return resultados


# ==========================================================
# MAPA
# ==========================================================

def construir_mapa(zonas_visibles, zona_activa, giro):
    if zona_activa:
        centro = [
            zona_activa["latitud"],
            zona_activa["longitud"]
        ]
        zoom = 15
    else:
        centro = [19.38, -99.14]
        zoom = 10

    mapa = folium.Map(
        location=centro,
        zoom_start=zoom,
        tiles=TILES,
        attr=ATRIBUCION,
        prefer_canvas=True
    )

    features = []

    for zona in zonas_visibles:
        features.append({
            "type": "Feature",
            "geometry": zona["geometry_geojson"],
            "properties": {
                "zona_id": zona["zona_id"],
                "poblacion": int(zona["poblacion"]),
                "establecimientos": int(zona[giro]),
                "cobertura": float(
                    zona[f"cob_{giro}"] or 0
                ),
                "nivel": zona[f"nivel_{giro}"]
            }
        })

    seleccion_id = (
        zona_activa["zona_id"]
        if zona_activa else None
    )

    if features:
        folium.GeoJson(
            {
                "type": "FeatureCollection",
                "features": features
            },
            style_function=lambda feature: {
                "fillColor": COLORES[
                    feature["properties"]["nivel"]
                ],
                "color": (
                    "#000000"
                    if feature["properties"]["zona_id"] == seleccion_id
                    else "#475569"
                ),
                "weight": (
                    4
                    if feature["properties"]["zona_id"] == seleccion_id
                    else 0.6
                ),
                "fillOpacity": (
                    0.72
                    if feature["properties"]["zona_id"] == seleccion_id
                    else 0.55
                )
            },
            highlight_function=lambda feature: {
                "color": "#111827",
                "weight": 3,
                "fillOpacity": 0.8
            },
            tooltip=folium.GeoJsonTooltip(
                fields=[
                    "zona_id",
                    "poblacion",
                    "establecimientos",
                    "cobertura",
                    "nivel"
                ],
                aliases=[
                    "Zona:",
                    "Habitantes:",
                    "Establecimientos:",
                    "Por 10,000 hab.:",
                    "Cobertura:"
                ]
            )
        ).add_to(mapa)

    return mapa


# ==========================================================
# INTERFAZ PRINCIPAL
# ==========================================================

def mostrar_mapa_oportunidades():

    st.subheader("▦  Mapa de oportunidades")

    st.caption(
        "Explora la cobertura comercial en Ciudad de México "
        "mediante una malla de celdas de 1 km × 1 km. "
        "Datos: Censo 2020 y DENUE del INEGI."
    )

    try:
        zonas = cargar_zonas()
    except Exception as e:
        st.error(f"No se pudieron cargar las zonas: {e}")
        return

    # ------------------------------------------------------
    # FILTROS
    # ------------------------------------------------------

    filtro_giro, filtro_nivel = st.columns(2)

    with filtro_giro:
        giro_etiqueta = st.selectbox(
            "Giro comercial",
            list(GIROS.keys()),
            key="oportunidades_giro"
        )

    with filtro_nivel:
        nivel_filtro = st.selectbox(
            "Nivel de cobertura",
            [
                "Todas",
                "Baja",
                "Media",
                "Alta",
                "Sin evaluar"
            ],
            key="oportunidades_nivel"
        )

    giro = GIROS[giro_etiqueta]

    columna_nivel = f"nivel_{giro}"
    columna_cobertura = f"cob_{giro}"

    p25, p75 = UMBRALES[giro]

    st.markdown(
        f"**Cobertura de {giro_etiqueta}** "
        "— establecimientos por cada 10,000 habitantes"
    )

    st.caption(
        f"🔴 Baja: menos de {p25:.2f}  ·  "
        f"🟡 Media: {p25:.2f}–{p75:.2f}  ·  "
        f"🟢 Alta: más de {p75:.2f}  ·  "
        "⚪ Sin evaluar: menos de 1,000 habitantes"
    )

    zonas_visibles = [
        z for z in zonas
        if nivel_filtro == "Todas"
        or z[columna_nivel] == nivel_filtro
    ]

    # ------------------------------------------------------
    # INDICADORES GENERALES
    # ------------------------------------------------------

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Zonas visibles",
        len(zonas_visibles)
    )

    m2.metric(
        "Zonas con baja cobertura",
        sum(
            z[columna_nivel] == "Baja"
            for z in zonas
        )
    )

    m3.metric(
        "Población en zonas visibles",
        f'{sum(z["poblacion"] for z in zonas_visibles):,}'
    )

    st.caption(
        "Cobertura baja significa menor presencia relativa "
        "de establecimientos frente a otras zonas de CDMX. "
        "No demuestra demanda insatisfecha ni garantiza rentabilidad."
    )

    # ------------------------------------------------------
    # SELECCION
    # ------------------------------------------------------

    seleccion_id = st.session_state.get(
        "zona_seleccionada"
    )

    zona_activa = next(
        (
            z for z in zonas_visibles
            if z["zona_id"] == seleccion_id
        ),
        None
    )

    # Tres columnas:
    # Mapa / Detalle / Analisis puntual

    mostrar_barra_comparacion()

    col_mapa, col_zona, col_analisis = st.columns(
        [1.8, 1, 1.15],
        gap="medium"
    )

    # ------------------------------------------------------
    # COLUMNA 1: MAPA
    # ------------------------------------------------------

    with col_mapa:
        st.markdown("#### 01 · Selecciona una zona")

        mapa = construir_mapa(
            zonas_visibles,
            zona_activa,
            giro
        )

        # La clave cambia al seleccionar otra zona:
        # permite actualizar el zoom y el borde negro.
        clave_mapa = (
            f"mapa_oportunidades_"
            f"{giro}_{nivel_filtro}_{seleccion_id}"
        )

        evento = st_folium(
            mapa,
            height=580,
            width=None,
            returned_objects=["last_clicked"],
            key=clave_mapa
        )

        click = (
            evento.get("last_clicked")
            if evento else None
        )

        if click:
            try:
                nueva_zona = buscar_zona(
                    click["lat"],
                    click["lng"]
                )

                if (
                    nueva_zona
                    and nueva_zona["zona_id"] != seleccion_id
                    and any(
                        z["zona_id"] == nueva_zona["zona_id"]
                        for z in zonas_visibles
                    )
                ):
                    st.session_state["zona_seleccionada"] = (
                        nueva_zona["zona_id"]
                    )
                    st.rerun()

            except Exception as e:
                st.warning(
                    f"No se pudo identificar la zona: {e}"
                )

        st.caption(
            "Haz clic en una celda para seleccionarla. "
            "Se resaltará en negro y el mapa se acercará."
        )

    # ------------------------------------------------------
    # COLUMNA 2: DETALLE DE ZONA
    # ------------------------------------------------------

    with col_zona:
        st.markdown("#### 02 · Cobertura comercial")

        if zona_activa is None:
            st.info(
                "Selecciona una celda del mapa "
                "para consultar sus indicadores."
            )

        else:
            st.markdown(
                f'**Zona:** `{zona_activa["zona_id"]}`'
            )

            st.markdown(
                f'**Cobertura:** '
                f'{zona_activa[columna_nivel]}'
            )

            st.metric(
                "Población",
                f'{zona_activa["poblacion"]:,}'
            )

            st.metric(
                f"Establecimientos · {giro_etiqueta}",
                f'{zona_activa[giro]:,}'
            )

            cobertura = zona_activa[columna_cobertura]

            st.metric(
                "Cobertura / 10,000 hab.",
                (
                    f"{cobertura:.2f}"
                    if cobertura is not None
                    else "N/D"
                )
            )

            st.markdown("**Otros giros en esta celda**")

            for etiqueta, nombre in GIROS.items():
                st.write(
                    f'{etiqueta}: '
                    f'**{zona_activa[nombre]:,}**'
                )

            st.caption(
                "Estos indicadores corresponden "
                "a la celda completa de 1 km²."
            )

    # ------------------------------------------------------
    # COLUMNA 3: ANALISIS PUNTUAL
    # ------------------------------------------------------

    with col_analisis:
        st.markdown("#### 03 · Analiza la ubicación")

        if zona_activa is None:
            st.info(
                "Selecciona una zona para habilitar "
                "el análisis de su centro."
            )
            return

        zona_id = zona_activa["zona_id"]

        lat = float(zona_activa["latitud"])
        lon = float(zona_activa["longitud"])

        if st.button(
            "Agregar zona a comparación",
            use_container_width=True,
            key="agregar_oportunidad"
        ):
            agregar_punto(
                lat, lon,
                f"Zona {zona_id} · {giro_etiqueta}"
            )
            st.rerun()


        st.caption(
            f"Centro de zona {zona_id} · "
            "Radio de análisis: 500 m"
        )

        if st.button(
            "Analizar esta ubicación",
            type="primary",
            use_container_width=True,
            key="analizar_zona_comercial"
        ):
            try:
                with st.spinner(
                    "Calculando modelo ML y perfil comercial..."
                ):
                    resultado = consultar_analisis(
                        round(lat, 6),
                        round(lon, 6)
                    )

                    st.session_state[
                        "analisis_oportunidad"
                    ] = {
                        "zona_id": zona_id,
                        "resultado": resultado
                    }

            except Exception as e:
                st.error(
                    f"No se pudo completar el análisis: {e}"
                )

        analisis = st.session_state.get(
            "analisis_oportunidad"
        )

        # Evitar mostrar resultados de otra celda
        if not analisis or analisis["zona_id"] != zona_id:
            st.caption(
                "La predicción y el perfil de 500 m "
                "se calculan al pulsar el botón."
            )
            return

        prediccion = analisis["resultado"]["predict"]
        perfil = analisis["resultado"]["profile"]

        st.markdown("**Clasificación ML**")

        st.metric(
            "Entorno similar a",
            prediccion["prediction"]
        )

        st.metric(
            "Confianza",
            f'{prediccion["confidence"]:.1f}%'
        )

        st.markdown("**Perfil comercial · 500 m**")

        p1, p2 = st.columns(2)

        p1.metric(
            "Población",
            f'{perfil["poblacion"]:,}'
        )

        p2.metric(
            "Negocios",
            f'{perfil["total_establecimientos"]:,}'
        )

        st.write(
            f'**Abarrotes:** {perfil["abarrotes"]:,}'
        )
        st.write(
            f'**Papelerías:** {perfil["papelerias"]:,}'
        )
        st.write(
            f'**Cafeterías:** {perfil["cafeterias"]:,}'
        )
        st.write(
            f'**Farmacias:** {perfil["farmacias"]:,}'
        )

        st.caption(
            "La clasificación indica similitud con entornos "
            "de OXXO o abarrotes, no éxito comercial. "
            "La población incluye manzanas que intersectan "
            "el radio de 500 metros."
        )
