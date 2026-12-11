from pathlib import Path

BASE_URL = "https://brais10585.github.io/web-sueldo/"

salarios = [
    15000, 16500, 18000, 20000, 21000, 22000, 23000, 24000,
    25000, 26000, 27000, 28000, 30000, 32000, 35000, 38000,
    40000, 45000, 50000, 55000, 60000, 70000, 80000, 100000
]

plantilla = Path("index.html").read_text(encoding="utf-8")

enlaces_html = ['<a href="index.html">Calculadora general</a>']
for s in salarios:
    s_fmt = f"{s:,}".replace(",", ".")
    enlaces_html.append(f'<a href="sueldo-neto-{s}.html">{s_fmt} € brutos</a>')

bloque_enlaces = "\n        ".join(enlaces_html)

if "<!-- Se rellena automáticamente con el script de Python -->" in plantilla:
    index_actualizado = plantilla.replace(
        "<!-- Se rellena automáticamente con el script de Python -->",
        bloque_enlaces
    )
    Path("index.html").write_text(index_actualizado, encoding="utf-8")
else:
    index_actualizado = plantilla

urls_sitemap = [BASE_URL]

for s in salarios:
    s_fmt = f"{s:,}".replace(",", ".")
    nombre_archivo = f"sueldo-neto-{s}.html"
    urls_sitemap.append(f"{BASE_URL}{nombre_archivo}")

    pagina = index_actualizado
    pagina = pagina.replace(
        "<title>Calculadora de Sueldo Neto 2026 | Rápida y Clara</title>",
        f"<title>Sueldo Neto de {s_fmt} € Brutos al Año (12 y 14 pagas) | 2026</title>"
    )
    pagina = pagina.replace(
        'content="Calcula tu sueldo neto mensual y anual a partir de tu salario bruto en segundos. Elige 12 o 14 pagas y conoce tus retenciones de IRPF y Seguridad Social."',
        f'content="Descubre cuánto es un sueldo bruto de {s_fmt} euros en neto al mes (en 12 o 14 pagas), cuánto te retienen de IRPF y cuánto pagas de Seguridad Social."'
    )
    pagina = pagina.replace(
        '<h1 id="titulo-principal">Calculadora de Sueldo Neto 2026</h1>',
        f'<h1 id="titulo-principal">Sueldo neto de {s_fmt} € brutos al año</h1>'
    )
    pagina = pagina.replace(
        '<p id="subtitulo-principal">Descubre al instante cuánto cobrarás limpio al mes según tu salario bruto anual.</p>',
        f'<p id="subtitulo-principal">Calcula cuánto cobrarás limpio al mes con un salario bruto de {s_fmt} € en 12 o 14 pagas.</p>'
    )
    pagina = pagina.replace('value="28000"', f'value="{s}"')

    Path(nombre_archivo).write_text(pagina, encoding="utf-8")

sitemap_items = "\n".join(f"  <url><loc>{u}</loc></url>" for u in urls_sitemap)
sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{sitemap_items}
</urlset>
"""
Path("sitemap.xml").write_text(sitemap, encoding="utf-8")

print(f"¡Listo! Se han generado {len(salarios)} páginas + index.html + sitemap.xml.")