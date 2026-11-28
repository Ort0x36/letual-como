"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from logo_paths import GRIGIO, ROSSO
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden}}</style>
<link href="https://fonts.googleapis.com/css2?family=Albert+Sans:wght@500;600;700&family=Gilda+Display&display=swap" rel="stylesheet">
<style>body{{background:#FAF7F4;font-family:'Albert Sans',sans-serif;color:#252527;position:relative}}
.l{{position:absolute;left:64px;top:56px;width:640px}}
.logo{{width:430px;height:auto}}
h1{{font:400 52px/1.08 'Gilda Display',serif;margin-top:22px}}
h1 span{{color:#C4423B}}
p{{font-size:25px;color:#47474B;margin-top:16px}}
.b{{display:flex;gap:12px;margin-top:26px}}
.b span{{background:#fff;border-radius:999px;padding:12px 22px;font-weight:600;font-size:22px;box-shadow:0 8px 20px -12px rgba(0,0,0,.35)}}
.b span b{{color:#C4423B}}
.arco{{position:absolute;right:56px;top:40px;width:380px;height:590px;border-radius:999px 999px 0 0;overflow:hidden}}
.arco img{{width:100%;height:100%;object-fit:cover;object-position:50% 30%}}
.anel{{position:absolute;right:20px;top:4px;width:452px;height:640px;border:2px solid #E1524A;border-radius:999px 999px 0 0;opacity:.5}}
</style></head><body>
<div class="l"><svg class="logo" viewBox="0 0 892 470"><defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#7E8483"/><stop offset=".55" stop-color="#A9ADAC"/><stop offset="1" stop-color="#8C8F90"/></linearGradient><linearGradient id="r" x1="0" x2="1"><stop offset="0" stop-color="#E5473F"/><stop offset="1" stop-color="#EE817C"/></linearGradient></defs><path fill="url(#g)" d="{GRIGIO}"/><path fill="url(#r)" d="{ROSSO}"/></svg>
<h1>Shatush e taglio,<br><span>in Via XX Settembre, Como.</span></h1>
<p>Salone di parrucchiere · prenota su WhatsApp</p>
<div class="b"><span><b>4,9</b> su Google</span><span>Aperti anche il lunedì</span></div></div>
<div class="anel"></div><div class="arco"><img src="{IMG}/hero.jpg"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
