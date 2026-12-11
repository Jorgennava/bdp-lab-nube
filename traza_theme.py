
import streamlit as st


def aplicar_tema():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Hibur+Mono&family=Montserrat:wght@400;500;600;700&display=swap');

    :root {
      --traza-paper: #FAF9F6;
      --traza-white: #FFFFFF;
      --traza-ink: #1D1D1B;
      --traza-muted: #686862;
      --traza-line: #E5E1D9;
    }

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stHeader"] {
      background: var(--traza-paper) !important;
    }

    html, body, .stApp,
    .stApp p, .stApp label,
    .stApp button, .stApp input,
    .stApp textarea, .stApp select {
      font-family: 'Montserrat', sans-serif !important;
    }

    .stApp,
    .stApp p,
    .stApp label,
    .stApp h1,
    .stApp h2,
    .stApp h3,
    .stApp h4,
    .stApp [data-testid="stMarkdownContainer"] {
      color: var(--traza-ink);
    }

    .block-container {
      max-width: 1540px;
      padding-top: 1.35rem;
      padding-bottom: 3rem;
    }

    h1, h2, h3 {
      font-family: 'Montserrat', sans-serif !important;
      letter-spacing: -0.04em !important;
      font-weight: 600 !important;
    }

    /* CONTROLES: CONTRASTE CORREGIDO */
    .stApp div.stButton > button[kind="primary"] {
      background: #1D1D1B !important;
      border: 1px solid #1D1D1B !important;
      color: #FFFFFF !important;
    }

    .stApp div.stButton > button[kind="primary"] p,
    .stApp div.stButton > button[kind="primary"] span {
      color: #FFFFFF !important;
    }

    .stApp div.stButton > button[kind="secondary"],
    .stApp div.stButton > button:not([kind="primary"]) {
      background: #FFFFFF !important;
      border: 1px solid #C9C5BC !important;
      color: #1D1D1B !important;
    }

    .stApp div.stButton > button[kind="secondary"] p,
    .stApp div.stButton > button[kind="secondary"] span,
    .stApp div.stButton > button:not([kind="primary"]) p,
    .stApp div.stButton > button:not([kind="primary"]) span {
      color: #1D1D1B !important;
    }

    .stApp div.stButton > button {
      border-radius: 8px !important;
      font-weight: 600 !important;
      min-height: 39px;
      transition: background-color 0.15s ease;
    }

    .stApp div.stButton > button:disabled {
      background: #F0EEE9 !important;
      border-color: #E0DCD5 !important;
      color: #908B83 !important;
    }

    .stApp div.stButton > button:disabled * {
      color: #908B83 !important;
    }

    .stApp div.stButton > button[kind="primary"]:not(:disabled):hover {
      background: #41413D !important;
    }

    .stApp div.stButton > button[kind="secondary"]:not(:disabled):hover {
      background: #F1EFEA !important;
    }

    /* CAMPOS, FILTROS Y TARJETAS */
    .stApp [data-baseweb="input"],
    .stApp [data-baseweb="select"] > div,
    .stApp [data-baseweb="textarea"] {
      background-color: #FFFFFF !important;
      color: #1D1D1B !important;
      border-color: #D9D5CE !important;
    }

    .stApp input,
    .stApp textarea {
      color: #1D1D1B !important;
      -webkit-text-fill-color: #1D1D1B;
    }

    .stApp input::placeholder,
    .stApp textarea::placeholder {
      color: #928F88 !important;
      -webkit-text-fill-color: #928F88;
    }

    .stApp [data-testid="stMetric"] {
      background: #FFFFFF !important;
      border: 1px solid var(--traza-line) !important;
      border-radius: 11px !important;
      padding: 12px 14px !important;
    }

    .stApp [data-testid="stMetricValue"] {
      font-family: 'Hibur Mono', 'Courier New', monospace !important;
      font-size: 1.55rem !important;
      color: #1D1D1B !important;
      letter-spacing: -0.04em;
    }

    .stApp [data-testid="stMetricLabel"] {
      color: #686862 !important;
      font-size: 0.78rem;
    }

    .stApp [data-testid="stVerticalBlockBorderWrapper"] {
      border-color: #E5E1D9 !important;
      border-radius: 12px !important;
    }

    .stApp [data-testid="stAlert"] {
      border-radius: 9px;
    }

    .stApp [data-testid="stCode"] {
      border-radius: 8px;
    }

    /* MARCA */
    .traza-brand {
      display: flex;
      align-items: flex-start;
      gap: 3px;
      margin: 2px 0 9px;
    }

    .traza-brand-name {
      font-family: 'Hibur Mono', 'Courier New', monospace !important;
      font-size: 1.52rem;
      font-weight: 400;
      color: #1D1D1B;
      letter-spacing: 0.04em;
    }

    .traza-brand-r {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      border-radius: 50%;
      width: 15px;
      height: 15px;
      border: 1px solid #1D1D1B;
      font: 9px monospace;
      color: #1D1D1B;
    }

    /* LANDING */
    .traza-eyebrow,
    .traza-kicker,
    .traza-visual-top,
    .traza-visual-bottom {
      font-family: 'Hibur Mono', 'Courier New', monospace;
      letter-spacing: 0.035em;
      font-size: 0.69rem;
      color: #77766E;
    }

    .traza-hero {
      padding: 28px 0 24px;
    }

    .traza-hero h1 {
      font-size: clamp(2.1rem, 3.4vw, 3.45rem);
      line-height: 1.18;
      letter-spacing: -0.055em !important;
      margin: 18px 0 20px;
    }

    .traza-hero p {
      font-size: 0.97rem;
      line-height: 1.85;
      max-width: 680px;
      color: #686862 !important;
    }

    .traza-visual {
      background: #F1EFEA;
      border: 1px solid #DEDAD1;
      border-radius: 15px;
      overflow: hidden;
      padding: 14px;
    }

    .traza-visual svg {
      display: block;
      width: 100%;
      height: auto;
      margin: 9px 0;
    }

    .traza-visual-top,
    .traza-visual-bottom {
      display: flex;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }

    .traza-section {
      margin: 42px 0 20px;
    }

    .traza-section h2 {
      margin: 9px 0;
      font-size: 1.55rem;
    }

    .traza-section p {
      color: #73716C !important;
      font-size: 0.89rem;
    }

    .traza-section-stats {
      margin-top: 40px;
    }

    .traza-icon {
      width: 42px;
      height: 42px;
      padding: 10px;
      border-radius: 11px;
      background: #F1EFEA;
      border: 1px solid #E7E2DA;
      color: #242421;
      margin-bottom: 17px;
    }

    .traza-icon svg {
      width: 100%;
      height: 100%;
    }

    .traza-kicker {
      margin-bottom: 9px;
    }

    .traza-card-title {
      font-size: 1.27rem;
      font-weight: 600;
      letter-spacing: -0.03em;
      margin-bottom: 12px;
      color: #1D1D1B;
    }

    .traza-card-description {
      color: #686862 !important;
      line-height: 1.75;
      font-size: 0.87rem;
      min-height: 90px;
      margin-bottom: 18px;
    }

    .traza-compare-row {
      display: flex;
      gap: 16px;
      align-items: center;
    }

    .traza-compare-row .traza-icon {
      flex-shrink: 0;
      margin: 0;
    }

    .traza-compare-title {
      font-size: 1.02rem;
      font-weight: 600;
      letter-spacing: -0.025em;
    }

    .traza-compare-description {
      font-size: 0.82rem;
      color: #686862;
      margin-top: 6px;
    }

    .traza-footer {
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 8px 18px;
      margin-top: 30px;
      padding-top: 14px;
      border-top: 1px solid #E5E1D9;
      color: #77766E;
      font: 0.66rem 'Hibur Mono', monospace;
    }

    /* TABLAS Y COMPARADOR */
    [data-testid="stDialog"] {
      color: #1D1D1B;
    }

    [data-testid="stDialog"] [role="dialog"] {
      background: #FAF9F6 !important;
      color: #1D1D1B !important;
    }

    [data-testid="stDialog"] [data-testid="stMarkdownContainer"] {
      color: #1D1D1B !important;
    }

    /* Mapas Folium: no recolorear los mapas ni sus categorías */
    
/* ========================================================
   TRAZA / UI REFINEMENTS
   ======================================================== */

:root {
    --traza-paper: #FAF9F6;
    --traza-surface: #FFFFFF;
    --traza-ink: #1D1D1B;
    --traza-muted: #67655F;
    --traza-border: #E5E1D9;
}

/* MARCA */
.traza-brand {
    align-items: flex-start !important;
    margin: 8px 0 18px !important;
    gap: 4px !important;
}

.traza-brand-name {
    font-size: 2.35rem !important;
    line-height: 1.12 !important;
    letter-spacing: 0.025em !important;
    color: #1D1D1B !important;
}

.traza-brand-r {
    width: 17px !important;
    height: 17px !important;
    margin-top: 2px !important;
    font-size: 10px !important;
    color: #1D1D1B !important;
    border-color: #1D1D1B !important;
}

/* BOTONES: ESTADOS NORMALES */
.stApp div.stButton > button[kind="primary"]:not(:disabled) {
    background: #1D1D1B !important;
    border: 1px solid #1D1D1B !important;
    color: #FFFFFF !important;
}

.stApp div.stButton > button[kind="primary"]:not(:disabled) * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.stApp div.stButton > button:not([kind="primary"]):not(:disabled) {
    background: #FFFFFF !important;
    border: 1px solid #C9C5BC !important;
    color: #1D1D1B !important;
}

.stApp div.stButton > button:not([kind="primary"]):not(:disabled) * {
    color: #1D1D1B !important;
    -webkit-text-fill-color: #1D1D1B !important;
}

.stApp div.stButton > button[kind="primary"]:hover {
    background: #3B3B37 !important;
}

.stApp div.stButton > button:not([kind="primary"]):hover {
    background: #F1EFEA !important;
}

/* BOTONES DESHABILITADOS */
.stApp div.stButton > button:disabled {
    background: #F0EEE9 !important;
    border-color: #DFDBD3 !important;
    color: #817D76 !important;
}

.stApp div.stButton > button:disabled * {
    color: #817D76 !important;
    -webkit-text-fill-color: #817D76 !important;
}

/* CAMPOS DE BÚSQUEDA */
.stApp [data-testid="stTextInput"] [data-baseweb="input"],
.stApp [data-testid="stTextInput"] [data-baseweb="base-input"],
.stApp [data-testid="stTextInput"] input {
    background: #FFFFFF !important;
    color: #1D1D1B !important;
}

.stApp [data-testid="stTextInput"] input {
    -webkit-text-fill-color: #1D1D1B !important;
    caret-color: #1D1D1B !important;
}

.stApp [data-testid="stTextInput"] input::placeholder {
    color: #918C84 !important;
    -webkit-text-fill-color: #918C84 !important;
}

/* SELECTORES */
.stApp [data-testid="stSelectbox"] [data-baseweb="select"],
.stApp [data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background: #FFFFFF !important;
    color: #1D1D1B !important;
}

.stApp [data-testid="stSelectbox"] [data-baseweb="select"] span,
.stApp [data-testid="stSelectbox"] [data-baseweb="select"] input,
.stApp [data-testid="stSelectbox"] [data-baseweb="select"] svg {
    color: #1D1D1B !important;
    fill: #1D1D1B !important;
    -webkit-text-fill-color: #1D1D1B !important;
}

/* Opciones de desplegables */
[data-baseweb="popover"] [role="listbox"],
[data-baseweb="popover"] [role="option"] {
    background: #FFFFFF !important;
    color: #1D1D1B !important;
}

[data-baseweb="popover"] [role="option"] * {
    color: #1D1D1B !important;
}

[data-baseweb="popover"] [role="option"]:hover {
    background: #F1EFEA !important;
}

/* ETIQUETAS Y NAVEGACIÓN */
.stApp [data-testid="stRadio"] label,
.stApp [data-testid="stRadio"] label * {
    color: #1D1D1B !important;
}

.stApp [data-testid="stCaptionContainer"] {
    color: #67655F !important;
}

/* VENTANA DE COMPARACIÓN */
[data-testid="stDialog"] [role="dialog"],
[role="dialog"] {
    background: #FAF9F6 !important;
    color: #1D1D1B !important;
}

[role="dialog"] p,
[role="dialog"] label,
[role="dialog"] [data-testid="stCaptionContainer"],
[role="dialog"] [data-testid="stCaptionContainer"] * {
    color: #353530 !important;
}

/* Botón para cerrar */
[role="dialog"] button[aria-label="Close"],
[role="dialog"] button[aria-label="Cerrar"],
[role="dialog"] [data-testid="stDialogCloseButton"] button {
    background: #F1EFEA !important;
    color: #1D1D1B !important;
    border: 1px solid #DFDBD3 !important;
    opacity: 1 !important;
}

[role="dialog"] button[aria-label="Close"] svg,
[role="dialog"] button[aria-label="Cerrar"] svg,
[role="dialog"] [data-testid="stDialogCloseButton"] svg {
    color: #1D1D1B !important;
    stroke: #1D1D1B !important;
    opacity: 1 !important;
}

/* TABLA DEL COMPARADOR */
[role="dialog"] [data-testid="stTable"] table {
    background: #FFFFFF !important;
    color: #1D1D1B !important;
    border-collapse: collapse;
}

[role="dialog"] [data-testid="stTable"] th {
    background: #F1EFEA !important;
    color: #1D1D1B !important;
}

[role="dialog"] [data-testid="stTable"] td {
    background: #FFFFFF !important;
    color: #1D1D1B !important;
    border-color: #E5E1D9 !important;
}

/* Mantener los colores de cobertura de los mapas Folium */


/* ============================================
   TRAZA — Correcciones finales de contraste
   ============================================ */

/* SELECTBOX: fondo blanco y valor seleccionado oscuro */
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #1D1D1B !important;
    border-color: #D9D5CE !important;
}

.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] span,
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] input,
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] div {
    color: #1D1D1B !important;
    -webkit-text-fill-color: #1D1D1B !important;
}

.stApp [data-testid="stSelectbox"] div[data-baseweb="select"] svg {
    color: #1D1D1B !important;
    fill: #1D1D1B !important;
}

/* Mantener el mismo contraste al pasar el mouse */
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"]:hover > div,
.stApp [data-testid="stSelectbox"] div[data-baseweb="select"]:focus-within > div {
    background-color: #F5F3EF !important;
    color: #1D1D1B !important;
}

/* EXPANDER: metodología y limitaciones */
.stApp [data-testid="stExpander"] details {
    background-color: #FFFFFF !important;
    border: 1px solid #E5E1D9 !important;
    border-radius: 9px !important;
}

.stApp [data-testid="stExpander"] summary {
    background-color: #F1EFEA !important;
    color: #1D1D1B !important;
}

.stApp [data-testid="stExpander"] summary:hover,
.stApp [data-testid="stExpander"] summary:focus,
.stApp [data-testid="stExpander"] details[open] summary {
    background-color: #EAE7E0 !important;
    color: #1D1D1B !important;
}

.stApp [data-testid="stExpander"] summary *,
.stApp [data-testid="stExpander"] summary:hover *,
.stApp [data-testid="stExpander"] summary:focus * {
    color: #1D1D1B !important;
    -webkit-text-fill-color: #1D1D1B !important;
}

.stApp [data-testid="stExpander"] summary svg {
    color: #1D1D1B !important;
    fill: none !important;
    stroke: #1D1D1B !important;
}

.stApp [data-testid="stExpander"] details > div {
    background-color: #FFFFFF !important;
    color: #1D1D1B !important;
}

</style>
    """, unsafe_allow_html=True)
