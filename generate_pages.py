import os

BASE_URL = "https://micro-avery-tools.kdh8055.workers.dev"

PRESETS = [
    ("avery-5160-alignment-template", "Avery 5160 Label Alignment SVG Generator", "5160", "Fix misaligned Avery 5160 address labels (30 per sheet) with X/Y mm offset calibration."),
    ("avery-5163-shipping-label-svg", "Avery 5163 Shipping Label Template SVG", "5163", "Create calibrated Avery 5163 shipping label sheets (2x4 inch, 10 per sheet) in exact pt."),
    ("avery-5164-label-template-svg", "Avery 5164 Large Label Alignment SVG", "5164", "Printable Avery 5164 shipping label alignment template (6 per sheet) with X/Y offset."),
    ("avery-5167-return-address-svg", "Avery 5167 Return Address Label SVG Maker", "5167", "Precise Avery 5167 return address label template (80 per sheet) with printer calibration."),
    ("avery-22806-round-label-svg", "Avery 22806 Round 2-Inch Label SVG Generator", "22806", "Calibrate 2-inch round Avery 22806 stickers (12 per sheet) with crosshair alignment guides."),
    ("thermal-4x6-shipping-label-svg", "4x6 Thermal Shipping Label SVG Template", "thermal4x6", "Design 4x6 inch thermal shipping labels for Etsy, eBay, and Shopify orders."),
    ("fragile-sticker-avery-5160", "Fragile Sticker Template for Avery 5160 SVG", "5160", "Print Fragile — Handle With Care stickers aligned perfectly for Avery 5160 sheets."),
    ("thank-you-label-avery-22806", "Thank You Round Sticker SVG (Avery 22806)", "22806", "Create Thank You for Your Order round labels aligned for Avery 22806 sheets."),
    ("avery-5260-alignment-svg", "Avery 5260 Compatible Alignment SVG Maker", "5160", "Same dimensions as Avery 5160 — calibrate printer drift with X/Y offset sliders."),
    ("avery-8160-alignment-svg", "Avery 8160 Inkjet Label Alignment SVG", "5160", "Fix inkjet printer drift on Avery 8160 address labels using X/Y millimeter offsets."),
]

os.makedirs("templates", exist_ok=True)
with open("index.html", "r", encoding="utf-8") as f:
    base_html = f.read()

urls = [f"{BASE_URL}/"]

for slug, title, preset, desc in PRESETS:
    page = base_html
    page = page.replace("<title>Free Avery &amp; Thermal Label Alignment SVG Generator (5160, 5163, 4x6)</title>", f"<title>Free {title}</title>")
    page = page.replace('content="Fix misaligned Avery 5160, 5163, 5164, 5167, and 4x6 shipping labels with X/Y millimeter offset calibration. Export exact pt SVG templates ready for Illustrator and printing."', f'content="{desc}"')
    page = page.replace("<h1>Avery &amp; Thermal Label Alignment SVG Generator</h1>", f"<h1>{title}</h1>")
    page = page.replace(f'<option value="{preset}">', f'<option value="{preset}" selected>')

    links_html = '<div style="margin-top:24px;font-size:12px;line-height:1.8;color:#9aa3b2;"><strong>More Label Alignment SVGs:</strong> '
    links_html += " · ".join([f'<a href="/templates/{s}.html" style="color:#38bdf8;text-decoration:none;">{t.replace("Free ","").replace(" SVG","")}</a>' for s, t, *_ in PRESETS])
    links_html += '</div>'
    page = page.replace("<!-- Future AdSense / Gumroad slot -->", links_html + "\n    <!-- Future AdSense / Gumroad slot -->")

    with open(f"templates/{slug}.html", "w", encoding="utf-8") as out:
        out.write(page)
    urls.append(f"{BASE_URL}/templates/{slug}.html")

sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sitemap += f"  <url><loc>{u}</loc></url>\n"
sitemap += "</urlset>\n"

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(sitemap)
print(f"Generated {len(PRESETS)} Avery & Thermal Label SEO pages.")
