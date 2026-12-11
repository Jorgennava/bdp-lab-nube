from html import escape

UMBRALES = {
    "abarrotes": (26.56, 57.91),
    "papelerias": (7.61, 16.32),
    "cafeterias": (2.63, 12.25),
    "farmacias": (3.39, 9.17),
}

COLORES = {
    "Baja": "#D97378",
    "Media": "#E3B54E",
    "Alta": "#5CBF78",
    "Sin evaluar": "#B8B9B8",
}

def cobertura_giros_html(zona, giros, giro_activo):
    poblacion = float(zona["poblacion"] or 0)

    partes = [
        '<div style="margin-top:14px;">',
        '<div style="font-size:14px;font-weight:650;'
        'margin-bottom:15px;">Cobertura por giro</div>',
    ]

    for etiqueta, campo in giros.items():
        cantidad = int(zona[campo] or 0)
        tasa = cantidad * 10000 / poblacion if poblacion > 0 else 0
        clave_giro = str(campo).strip().lower()
        p25, p75 = UMBRALES[clave_giro]

        if poblacion < 1000:
            nivel = "Sin evaluar"
            ancho = 0
        elif tasa < p25:
            nivel = "Baja"
            ancho = min(100, tasa / p75 * 100)
        elif tasa <= p75:
            nivel = "Media"
            ancho = min(100, tasa / p75 * 100)
        else:
            nivel = "Alta"
            ancho = 100

        color = COLORES[nivel]
        peso = "700" if campo == giro_activo else "450"

        partes.append(
            f'<div style="margin-bottom:15px;">'
            f'<div style="display:flex;justify-content:space-between;'
            f'align-items:center;gap:8px;font-size:13px;'
            f'margin-bottom:5px;">'
            f'<span style="font-weight:{peso};">'
            f'{escape(str(etiqueta))} '
            f'<span style="color:#858585;font-weight:400;">'
            f'({cantidad:,})</span></span>'
            f'<span style="white-space:nowrap;">'
            f'<span style="color:{color};font-weight:650;">'
            f'{nivel}</span>'
            f'<span style="margin-left:9px;font-weight:{peso};">'
            f'{tasa:.1f}</span></span>'
            f'</div>'
            f'<div style="height:7px;background:#E8E8E5;'
            f'border-radius:8px;overflow:hidden;">'
            f'<div style="height:100%;width:{ancho:.2f}%;'
            f'background:{color};border-radius:8px;"></div>'
            f'</div></div>'
        )

    partes.append(
        '<div style="font-size:12px;color:#818181;'
        'line-height:1.5;margin-top:5px;">'
        'Cifras: negocios por 10,000 hab. '
        'Entre paréntesis: establecimientos. '
        'Cada barra usa el percentil 75 de su giro como referencia.'
        '</div></div>'
    )

    return "".join(partes)


def perfil_comercial_html(perfil):
    poblacion = float(perfil["poblacion"] or 0)

    giros = [
        ("Abarrotes", "abarrotes"),
        ("Papelerías", "papelerias"),
        ("Cafeterías", "cafeterias"),
        ("Farmacias", "farmacias"),
    ]

    estilo = (
        "display:grid;"
        "grid-template-columns:minmax(0,1fr) 65px 94px;"
        "align-items:center;gap:6px;"
    )

    partes = [
        '<div style="margin-top:12px;">',
        f'<div style="{estilo}font-size:11px;color:#888;'
        'padding-bottom:7px;border-bottom:1px solid #E7E5E0;">'
        '<span>Giro</span>'
        '<span style="text-align:right;">Negocios</span>'
        '<span style="text-align:right;">Por 10 mil</span>'
        '</div>',
    ]

    for etiqueta, campo in giros:
        cantidad = int(perfil[campo] or 0)
        tasa = (
            f"{cantidad * 10000 / poblacion:.1f}"
            if poblacion > 0 else "N/D"
        )

        partes.append(
            f'<div style="{estilo}font-size:13px;'
            f'padding:9px 0;border-bottom:1px solid #EEECE8;">'
            f'<span>{escape(etiqueta)}</span>'
            f'<span style="text-align:right;">{cantidad:,}</span>'
            f'<span style="text-align:right;font-weight:600;">'
            f'{tasa}</span></div>'
        )

    partes.append('</div>')
    return "".join(partes)
