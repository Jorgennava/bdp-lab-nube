
import pandas as pd
import requests
import streamlit as st
from elasticsearch import Elasticsearch

API = "http://localhost:5001"
ES = "http://localhost:9200"

GIROS = {
    "Abarrotes": "Abarrotes",
    "Papelerías": "Papelerias",
    "Cafeterías": "Cafeterias",
    "Farmacias": "Farmacias",
}


def puntos():
    return st.session_state.setdefault("puntos_comparacion", [])


def agregar_punto(lat, lon, etiqueta):
    lat, lon = round(float(lat), 6), round(float(lon), 6)
    actuales = puntos()

    if any(
        abs(p["lat"] - lat) < 0.000001
        and abs(p["lon"] - lon) < 0.000001
        for p in actuales
    ):
        st.info("Esta ubicación ya está seleccionada.")
        return

    if len(actuales) >= 2:
        st.warning("Ya tienes dos ubicaciones. Limpia la selección para agregar otras.")
        return

    actuales.append({
        "lat": lat,
        "lon": lon,
        "etiqueta": etiqueta
    })

    st.toast(f"Ubicación {len(actuales)} agregada a comparación")


@st.cache_data(ttl=3600, show_spinner=False)
def consultar_punto(lat, lon):
    resultado = {}

    for endpoint in ("predict", "profile"):
        respuesta = requests.post(
            f"{API}/{endpoint}",
            json={"latitude": lat, "longitude": lon},
            timeout=120
        )
        respuesta.raise_for_status()
        resultado[endpoint] = respuesta.json()

    es = Elasticsearch(ES)
    respuesta = es.search(
        index="commercial_zones",
        size=1,
        query={
            "geo_shape": {
                "geometry_geojson": {
                    "shape": {
                        "type": "point",
                        "coordinates": [lon, lat]
                    },
                    "relation": "intersects"
                }
            }
        }
    )

    hits = respuesta["hits"]["hits"]
    resultado["zona"] = hits[0]["_source"] if hits else None
    return resultado


def valor(x, decimales=0):
    if x is None:
        return "N/D"
    return f"{x:,.{decimales}f}"


@st.dialog("Comparación de ubicaciones", width="large")
def abrir_comparacion():
    seleccion = puntos()

    if len(seleccion) != 2:
        st.info("Selecciona dos ubicaciones para comparar.")
        return

    try:
        with st.spinner("Consultando los perfiles comerciales y el modelo ML..."):
            a = consultar_punto(
                seleccion[0]["lat"], seleccion[0]["lon"]
            )
            b = consultar_punto(
                seleccion[1]["lat"], seleccion[1]["lon"]
            )
    except Exception as e:
        st.error(f"No fue posible completar la comparación: {e}")
        return

    izquierda, derecha = st.columns(2)

    for col, punto, info, letra in [
        (izquierda, seleccion[0], a, "A"),
        (derecha, seleccion[1], b, "B"),
    ]:
        with col:
            st.markdown(f"**Ubicación {letra}**")
            st.caption(punto["etiqueta"])
            st.caption(
                f'{punto["lat"]:.5f}, {punto["lon"]:.5f}'
            )
            st.metric(
                "Entorno similar a",
                info["predict"]["prediction"]
            )
            st.metric(
                "Confianza ML",
                f'{info["predict"]["confidence"]:.1f}%'
            )

    filas = []

    def fila(nombre, va, vb):
        filas.append({
            "Indicador": nombre,
            "Ubicación A": va,
            "Ubicación B": vb,
        })

    pa = a["profile"]
    pb = b["profile"]

    fila(
        "Población censal · 500 m",
        valor(pa["poblacion"]),
        valor(pb["poblacion"])
    )
    fila(
        "Viviendas · 500 m",
        valor(pa["viviendas"]),
        valor(pb["viviendas"])
    )
    fila(
        "Establecimientos · 500 m",
        valor(pa["total_establecimientos"]),
        valor(pb["total_establecimientos"])
    )

    for nombre, codigo in GIROS.items():
        campo = codigo.lower()
        fila(
            f"{nombre} · 500 m",
            valor(pa[campo]),
            valor(pb[campo])
        )

    za, zb = a["zona"], b["zona"]

    fila(
        "Zona de 1 km²",
        za["zona_id"] if za else "Sin datos",
        zb["zona_id"] if zb else "Sin datos"
    )

    fila(
        "Población de la celda",
        valor(za["poblacion"]) if za else "N/D",
        valor(zb["poblacion"]) if zb else "N/D"
    )

    for nombre, codigo in GIROS.items():
        campo = f"cob_{codigo}"
        fila(
            f"Cobertura de {nombre} / 10 mil hab.",
            valor(za.get(campo), 2) if za else "N/D",
            valor(zb.get(campo), 2) if zb else "N/D"
        )

    st.markdown("#### Indicadores de ambas ubicaciones")
    st.table(
        pd.DataFrame(filas).set_index("Indicador")
    )

    st.caption(
        "Las métricas de 500 m describen el entorno inmediato. "
        "La cobertura por 10,000 habitantes corresponde a la celda "
        "de 1 km². La población de 500 m suma manzanas que "
        "intersectan el círculo. El modelo clasifica similitud "
        "OXXO/abarrotes, no rentabilidad ni éxito comercial."
    )

    if st.button("Limpiar comparación", use_container_width=True):
        st.session_state["puntos_comparacion"] = []
        st.rerun()


def mostrar_barra_comparacion():
    seleccion = puntos()

    with st.container(border=True):
        c1, c2, c3 = st.columns([3, 2, 1])

        with c1:
            st.markdown(
                f"**Comparación de ubicaciones · {len(seleccion)}/2**"
            )
            if seleccion:
                st.caption(
                    "  ·  ".join(
                        p["etiqueta"] for p in seleccion
                    )
                )
            else:
                st.caption(
                    "Agrega dos puntos desde cualquiera de los mapas."
                )

        with c2:
            if st.button(
                "Comparar ubicaciones",
                disabled=len(seleccion) != 2,
                use_container_width=True,
                key="abrir_comparador"
            ):
                abrir_comparacion()

        with c3:
            if st.button(
                "Limpiar",
                disabled=not seleccion,
                use_container_width=True,
                key="limpiar_comparador"
            ):
                st.session_state["puntos_comparacion"] = []
                st.rerun()
