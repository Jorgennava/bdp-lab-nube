import math
import requests
import folium
import streamlit as st
from streamlit_folium import st_folium
from elasticsearch import Elasticsearch
from comparador import agregar_punto, mostrar_barra_comparacion

ES_URL = "http://localhost:9200"
API_URL = "http://localhost:5001"
GEOCODER_INDEX = "geocoder_mexico"

st.set_page_config(
    page_title="TRAZA · Inteligencia comercial | CDMX",
    page_icon="📍",
    layout="wide"
)

st.markdown("""
<style>
.block-container {padding-top: 1.5rem; max-width: 1450px;}
h1, h2, h3 {letter-spacing: -0.025em;}
[data-testid="stMetric"] {
    padding: 12px;
    border: 1px solid rgba(128,128,128,.2);
    border-radius: 10px;
}

.stApp {
    background-color: #FAF9F6;
}
[data-testid="stHeader"] {
    background-color: #FAF9F6;
}
</style>
""", unsafe_allow_html=True)

from traza_theme import aplicar_tema
aplicar_tema()

@st.cache_resource
def conectar_es():
    return Elasticsearch(ES_URL)

es = conectar_es()

def coordenadas(location):
    if isinstance(location, dict):
        return float(location["lat"]), float(location["lon"])
    if isinstance(location, str):
        lat, lon = location.split(",")
        return float(lat), float(lon)
    raise ValueError("Formato de coordenadas desconocido")

def distancia_m(lat1, lon1, lat2, lon2):
    r = 6371000
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lon2 - lon1)
    a = (
        math.sin(dp / 2) ** 2
        + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    )
    return round(2 * r * math.asin(math.sqrt(a)), 1)

def buscar_direccion(texto):
    r = es.search(
        index=GEOCODER_INDEX,
        size=5,
        query={
            "match": {
                "DIRECCION_COMPLETA": {
                    "query": texto,
                    "operator": "and"
                }
            }
        }
    )
    return [h["_source"] for h in r["hits"]["hits"]]

def direcciones_cercanas(lat, lon):
    r = es.search(
        index=GEOCODER_INDEX,
        size=3,
        query={
            "geo_distance": {
                "distance": "3km",
                "location": {"lat": lat, "lon": lon}
            }
        },
        sort=[{
            "_geo_distance": {
                "location": {"lat": lat, "lon": lon},
                "order": "asc",
                "unit": "m"
            }
        }]
    )
    return [h["_source"] for h in r["hits"]["hits"]]

@st.cache_data(ttl=3600, show_spinner=False)
def consultar_api(lat, lon, endpoint):
    r = requests.post(
        f"{API_URL}/{endpoint}",
        json={"latitude": lat, "longitude": lon},
        timeout=90
    )
    r.raise_for_status()
    return r.json()

if "punto" not in st.session_state:
    st.session_state.punto = {
        "lat": 19.4326,
        "lon": -99.1332
    }

if "resultado" not in st.session_state:
    st.session_state.resultado = None

def seleccionar_punto(lat, lon):
    st.session_state.punto = {
        "lat": round(float(lat), 6),
        "lon": round(float(lon), 6)
    }
    st.session_state.resultado = None

st.caption("INTELIGENCIA COMERCIAL / CDMX")
st.caption("Explora ubicaciones, descubre patrones comerciales y compara alternativas.")


from mapa_oportunidades import mostrar_mapa_oportunidades
from inicio import mostrar_inicio

if st.session_state.get("cambiar_a_explorador", False):
    st.session_state["modulo"] = "Explorar ubicaciones"
    st.session_state["cambiar_a_explorador"] = False

if "modulo" not in st.session_state:
    st.session_state["modulo"] = "Inicio"


st.markdown(
    '<div class="traza-brand">'
    '<span class="traza-brand-name">TRAZA</span>'
    '<span class="traza-brand-r">R</span>'
    '</div>',
    unsafe_allow_html=True
)

modulo = st.radio(
    "Navegación",
    ["Inicio", "Explorar ubicaciones", "Mapa de oportunidades"],
    horizontal=True,
    key="modulo"
)

if modulo == "Explorar ubicaciones":
    st.subheader("⌖  Explorar ubicaciones")

    origen = st.session_state.get("origen_zona")

    if origen:
        st.info(
            f"📍 **Llegaste desde Mapa de oportunidades** · "
            f"Zona {origen['zona_id']} · "
            f"{origen['giro']} · "
            f"Cobertura {origen['nivel'].lower()}.\n\n"
            "El mapa está centrado en la zona seleccionada. "
            "Pulsa **Analizar ubicación** para consultar el modelo "
            "OXXO/abarrotes y el perfil comercial de 500 metros."
        )


    busqueda, boton = st.columns([5, 1])
    with busqueda:
        texto = st.text_input(
            "Buscar dirección en CDMX",
            placeholder="Ej. Insurgentes Sur"
        )
    with boton:
        st.write("")
        st.write("")
        buscar = st.button("Buscar", type="primary", use_container_width=True)

    if buscar and texto.strip():
        try:
            resultados = buscar_direccion(texto.strip())
            st.session_state.resultados_busqueda = resultados

            if resultados:
                lat, lon = coordenadas(resultados[0]["location"])
                seleccionar_punto(lat, lon)
            else:
                st.warning("No encontramos coincidencias.")
        except Exception as e:
            st.error(f"Error de búsqueda: {e}")

    if st.session_state.get("resultados_busqueda"):
        opciones = st.session_state.resultados_busqueda
        with st.expander("Coincidencias de dirección", expanded=False):
            for i, d in enumerate(opciones):
                cols = st.columns([5, 1])
                cols[0].write(d.get("DIRECCION_COMPLETA", "Sin dirección"))
                if cols[1].button("Elegir", key=f"direccion_{i}"):
                    lat, lon = coordenadas(d["location"])
                    seleccionar_punto(lat, lon)
                    st.rerun()

    lat = st.session_state.punto["lat"]
    lon = st.session_state.punto["lon"]

    mostrar_barra_comparacion()

    col_mapa, col_info = st.columns([1.7, 1], gap="large")

    with col_mapa:
        mapa = folium.Map(
            location=[lat, lon],
            zoom_start=15,
            tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
            attr="Tiles © Esri — Sources: Esri, OpenStreetMap contributors",
        )

        folium.Marker(
            [lat, lon],
            tooltip="Ubicación seleccionada",
            icon=folium.Icon(color="blue", icon="map-marker")
        ).add_to(mapa)

        folium.Circle(
            location=[lat, lon],
            radius=500,
            color="#2563eb",
            fill=True,
            fill_opacity=0.08
        ).add_to(mapa)

        evento = st_folium(
            mapa,
            height=570,
            width=None,
            returned_objects=["last_clicked"],
            key="mapa_explorador"
        )

        click = evento.get("last_clicked") if evento else None

        if click:
            nueva_lat = round(float(click["lat"]), 6)
            nueva_lon = round(float(click["lng"]), 6)
            if (nueva_lat, nueva_lon) != (lat, lon):
                seleccionar_punto(nueva_lat, nueva_lon)
                st.rerun()

        st.caption("Haz clic en el mapa para seleccionar una ubicación. El círculo indica 500 metros.")

    with col_info:
        st.markdown("#### Ubicación seleccionada")
        st.code(f"{lat:.6f}, {lon:.6f}")

        if st.button(
            "Agregar a comparación",
            use_container_width=True,
            key="agregar_explorador"
        ):
            agregar_punto(
                lat, lon,
                f"Ubicación seleccionada ({lat:.4f}, {lon:.4f})"
            )
            st.rerun()


        if st.button(
            "Analizar ubicación",
            type="primary",
            use_container_width=True
        ):
            try:
                with st.spinner("Calculando predicción y entorno comercial..."):
                    pred = consultar_api(lat, lon, "predict")
                    perfil = consultar_api(lat, lon, "profile")
                    st.session_state.resultado = {
                        "pred": pred,
                        "perfil": perfil
                    }
            except Exception as e:
                st.error(f"No se pudo completar el análisis: {e}")

        resultado = st.session_state.resultado

        if resultado:
            pred = resultado["pred"]
            perfil = resultado["perfil"]

            st.markdown("#### Clasificación del entorno · OXXO / Abarrotes")
            st.metric(
                "Entorno más similar a",
                pred["prediction"]
            )
            st.metric(
                "Confianza de clasificación",
                f'{pred["confidence"]:.1f}%'
            )
            st.caption("El modelo identifica similitud con entornos OXXO o abarrotes; no predice ventas ni éxito comercial.")

            st.markdown("#### Perfil comercial · radio de 500 m")
            a, b = st.columns(2)
            a.metric("Población censal", f'{perfil["poblacion"]:,}')
            b.metric("Establecimientos", f'{perfil["total_establecimientos"]:,}')

            a, b = st.columns(2)
            a.metric("Abarrotes", perfil["abarrotes"])
            b.metric("Papelerías", perfil["papelerias"])

            a, b = st.columns(2)
            a.metric("Cafeterías", perfil["cafeterias"])
            b.metric("Farmacias", perfil["farmacias"])

            st.caption(
                "Población: suma de manzanas que intersectan el radio; "
                "puede incluir residentes fuera del círculo."
            )

        st.markdown("#### Tres direcciones más cercanas")
        try:
            cercanas = direcciones_cercanas(lat, lon)
            if cercanas:
                for d in cercanas:
                    dlat, dlon = coordenadas(d["location"])
                    distancia = distancia_m(lat, lon, dlat, dlon)
                    st.markdown(
                        f"**{distancia:.0f} m** · "
                        f'{d.get("DIRECCION_COMPLETA", "Sin dirección")}'
                    )
            else:
                st.info("No hay direcciones cercanas dentro de 3 km.")
        except Exception as e:
            st.warning(f"No se pudieron consultar direcciones: {e}")

elif modulo == "Mapa de oportunidades":
    mostrar_mapa_oportunidades()
else:
    mostrar_inicio()
