
import streamlit as st


ICONOS = {
    "pin": """
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
         stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
      <path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0Z"/>
      <circle cx="12" cy="10" r="2.5"/>
    </svg>
    """,
    "mapa": """
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
         stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
      <path d="m3 6 6-3 6 3 6-3v15l-6 3-6-3-6 3V6Z"/>
      <path d="M9 3v15M15 6v15"/>
    </svg>
    """,
    "comparar": """
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
         stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
      <rect x="3" y="5" width="7" height="14" rx="1"/>
      <rect x="14" y="5" width="7" height="14" rx="1"/>
      <path d="M6 9h1M17 9h1M6 13h1M17 13h1"/>
    </svg>
    """,
}


def navegar(destino):
    st.session_state["modulo"] = destino


def mostrar_inicio():

    # HERO
    izquierda, derecha = st.columns(
        [1.45, 1], gap="large", vertical_alignment="center"
    )

    with izquierda:
        st.markdown("""
        <div class="traza-hero">
          <div class="traza-eyebrow">
            INTELIGENCIA TERRITORIAL / CDMX
          </div>
          <h1>Entiende el lugar.<br>Descubre las posibilidades.</h1>
          <p>
            Explora ubicaciones, identifica patrones de cobertura
            comercial y compara alternativas con datos geoespaciales
            del INEGI y aprendizaje automático.
          </p>
        </div>
        """, unsafe_allow_html=True)

        a, b = st.columns(2)

        with a:
            st.button(
                "Explorar ubicaciones",
                type="primary",
                use_container_width=True,
                on_click=navegar,
                args=("Explorar ubicaciones",),
                key="traza_inicio_explorar"
            )

        with b:
            st.button(
                "Descubrir zonas",
                use_container_width=True,
                on_click=navegar,
                args=("Mapa de oportunidades",),
                key="traza_inicio_descubrir"
            )

    with derecha:
        st.markdown("""
        <div class="traza-visual">
          <div class="traza-visual-top">
            <span>CDMX / ANÁLISIS ESPACIAL</span>
            <span>19.43° N &nbsp; 99.13° O</span>
          </div>
          <svg viewBox="0 0 420 258" aria-hidden="true">
            <defs>
              <pattern id="traza-grid" width="24" height="24"
                       patternUnits="userSpaceOnUse">
                <path d="M24 0H0V24" fill="none"
                      stroke="#D7D2C9" stroke-width="0.8"/>
              </pattern>
            </defs>
            <rect x="0" y="0" width="420" height="258"
                  fill="url(#traza-grid)"/>
            <path d="M-10 190 Q110 175 170 95 T430 48"
                  fill="none" stroke="#C6BFB3"
                  stroke-width="16" opacity="0.4"/>
            <path d="M-10 190 Q110 175 170 95 T430 48"
                  fill="none" stroke="#FFFFFF" stroke-width="5"/>
            <rect x="130" y="58" width="152" height="152"
                  rx="3" fill="#D8D6CF" fill-opacity=".40"
                  stroke="#252525" stroke-width="2"/>
            <circle cx="206" cy="134" r="56"
                    fill="#1D1D1B" fill-opacity=".055"
                    stroke="#1D1D1B" stroke-width="1.5"
                    stroke-dasharray="5 5"/>
            <circle cx="206" cy="134" r="8" fill="#1D1D1B"
                    stroke="#FAF9F6" stroke-width="3"/>
            <circle cx="104" cy="87" r="5" fill="#77776F"/>
            <circle cx="325" cy="179" r="5" fill="#77776F"/>
            <path d="M213 128 L308 92" fill="none"
                  stroke="#77776F" stroke-width="1"/>
            <rect x="300" y="65" width="98" height="29" rx="4"
                  fill="#FFFFFF" stroke="#D7D2C9"/>
            <text x="312" y="84" fill="#353530" font-size="11"
                  font-family="monospace">RADIO 500 M</text>
            <text x="138" y="47" fill="#77776F" font-size="10"
                  font-family="monospace">CELDA 1 KM²</text>
          </svg>
          <div class="traza-visual-bottom">
            <span>01 / SELECCIONAR</span>
            <span>02 / ANALIZAR</span>
            <span>03 / COMPARAR</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="traza-section">
      <div class="traza-eyebrow">LA PLATAFORMA</div>
      <h2>Tres formas de entender el territorio.</h2>
      <p>Explora una ubicación, descubre patrones comerciales y compara dos alternativas.</p>
    </div>
    """, unsafe_allow_html=True)

    # DOS CAPACIDADES PRINCIPALES
    a, b = st.columns(2, gap="large")

    with a:
        with st.container(border=True):
            st.markdown(f"""
            <div class="traza-icon">{ICONOS["pin"]}</div>
            <div class="traza-kicker">01 / EXPLORAR</div>
            <div class="traza-card-title">Explora una ubicación.</div>
            <p class="traza-card-description">
              Busca una dirección o selecciona un punto.
              Consulta la población y los negocios a 500 metros. Nuestro modelo ML clasifica si el entorno se parece más al de un OXXO o una tienda de abarrotes.
            </p>
            """, unsafe_allow_html=True)

            st.button(
                "Ir al explorador",
                key="traza_card_explorar_v2",
                use_container_width=True,
                on_click=navegar,
                args=("Explorar ubicaciones",)
            )

    with b:
        with st.container(border=True):
            st.markdown(f"""
            <div class="traza-icon">{ICONOS["mapa"]}</div>
            <div class="traza-kicker">02 / DESCUBRIR</div>
            <div class="traza-card-title">Descubre patrones comerciales.</div>
            <p class="traza-card-description">
              Explora la cobertura comercial en
              940 zonas de CDMX y explora cuatro
              giros comerciales desde el mapa.
            </p>
            """, unsafe_allow_html=True)

            st.button(
                "Abrir mapa de oportunidades",
                key="traza_card_mapa_v2",
                use_container_width=True,
                on_click=navegar,
                args=("Mapa de oportunidades",)
            )

    # COMPARACIÓN, ACCIÓN SECUNDARIA
    with st.container(border=True):
        texto, accion = st.columns(
            [3, 1.1], gap="medium", vertical_alignment="center"
        )

        with texto:
            st.markdown(f"""
            <div class="traza-compare-row">
              <div class="traza-icon">{ICONOS["comparar"]}</div>
              <div>
                <div class="traza-kicker">03 / COMPARAR</div>
                <div class="traza-compare-title">
                  Dos ubicaciones. Dos contextos comerciales.
                </div>
                <div class="traza-compare-description">
                  Compara población, establecimientos, cobertura comercial y clasificación OXXO/abarrotes.
                </div>
              </div>
            </div>
            """, unsafe_allow_html=True)

        with accion:
            seleccion = st.session_state.get(
                "puntos_comparacion", []
            )

            if len(seleccion) == 2:
                from comparador import abrir_comparacion

                if st.button(
                    "Ver comparación",
                    type="primary",
                    use_container_width=True,
                    key="traza_ver_comparacion_v2"
                ):
                    abrir_comparacion()
            else:
                st.button(
                    "Elegir ubicaciones",
                    use_container_width=True,
                    key="traza_elegir_puntos_v2",
                    on_click=navegar,
                    args=("Mapa de oportunidades",)
                )

    # MÉTRICAS
    st.markdown("""
    <div class="traza-section traza-section-stats">
      <div class="traza-eyebrow">EN NÚMEROS</div>
      <h2>Datos que permiten explorar.</h2>
    </div>
    """, unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Direcciones indexadas", "1.35 M")
    k2.metric("Zonas de 1 km²", "940")
    k3.metric("Giros comerciales", "4")
    k4.metric("Accuracy GBT", "72.5%")

    st.write("")

    with st.expander("Metodología y limitaciones"):
        st.markdown("""
**Cobertura comercial:** establecimientos por cada
10,000 habitantes en celdas de 1 km².
Los niveles se determinan por percentiles de las zonas
con al menos 1,000 habitantes.

**Perfil puntual:** establecimientos dentro de 500 metros.
La población suma manzanas que intersectan el círculo.

**Modelo GBT:** clasifica similitud con entornos de OXXO
o abarrotes. Accuracy: 72.53%; AUC: 0.8033.

**Alcance:** menor cobertura no prueba demanda insatisfecha.
El modelo no predice ventas ni rentabilidad.
        """)

    st.markdown("""
    <div class="traza-footer">
      <span>FUENTES / INEGI · CENSO 2020 · DENUE</span>
      <span>HDFS · SPARK/SEDONA · ELASTICSEARCH · STREAMLIT</span>
    </div>
    """, unsafe_allow_html=True)
