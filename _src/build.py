"""Gera ../index.html a partir de index.template.html.
Embute logo, boneco e favicon (data URI) e monta o FAQPage do schema a partir do HTML do FAQ.
Uso: python3 _src/build.py"""
import base64, html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://atendimento.rauldespachante.com.br"

# ---- Dados de contato: troque aqui e rode o build ----
# Telefone de TESTE. O do Raul é 11 98106-2025.
TELEFONE = {"ddd": "11", "numero": "92579-0130"}
# Endereço do ponto físico. Deixe "rua" vazio para não mostrar.
ENDERECO = {"rua": "Av. da Paz Universal, 2031", "bairro": "Cidade Nova", "cidade": "Itu", "uf": "SP", "cep": "13308-000"}
# Fixo e e-mail (aparecem no rodapé). Deixe vazio para não mostrar.
FIXO = "(11) 4019-0005"
EMAIL = "contato@rauldespachante.com.br"
WA_PATH = ("M16 3C9 3 3.3 8.6 3.3 15.6c0 2.4.7 4.7 1.9 6.6L3 29l7-2.2c1.8 1 3.9 1.6 6 1.6 7 0 12.7-5.7 12.7-12.7S23 3 16 3z"
           "m0 23.1c-2 0-3.9-.6-5.5-1.6l-.4-.2-4.1 1.3 1.3-4-.3-.4c-1.1-1.7-1.7-3.6-1.7-5.6C5.3 9.8 10.1 5 16 5s10.7 4.8 10.7 10.6S21.9 26.1 16 26.1z"
           "m5.9-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6"
           "c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.7 5"
           " .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z")
WA_ICON = '<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="%s"/></svg>' % WA_PATH

def data_uri(name, mime):
    return "data:%s;base64,%s" % (mime, base64.b64encode((ROOT / "img" / name).read_bytes()).decode())

def text(fragment):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", fragment))).strip()

src = (ROOT / "_src" / "index.template.html").read_text(encoding="utf-8")

digits = TELEFONE["ddd"] + TELEFONE["numero"].replace("-", "")
tel = {"TEL_E164": "55" + digits,
       "TEL_DISPLAY": "(%s) %s" % (TELEFONE["ddd"], TELEFONE["numero"]),
       "TEL_SHORT": "%s %s" % (TELEFONE["ddd"], TELEFONE["numero"]),
       "TEL_LD": "+55-%s-%s" % (TELEFONE["ddd"], TELEFONE["numero"])}

e = ENDERECO
addr_ld = {"@type": "PostalAddress", "addressLocality": e["cidade"], "addressRegion": e["uf"], "addressCountry": "BR"}
addr_html = ""
if e["rua"]:
    addr_ld.update({"streetAddress": e["rua"], "postalCode": e["cep"]})
    linha = ", ".join(x for x in [e["rua"], e["bairro"]] if x) + " · %s/%s" % (e["cidade"], e["uf"]) + (" · CEP " + e["cep"] if e["cep"] else "")
    maps = "https://www.google.com/maps/search/?api=1&query=" + __import__("urllib.parse").parse.quote("Raul Despachante, " + linha.replace(" · ", ", "))
    addr_html = '<p class="addr">%s<br><a href="%s" target="_blank" rel="noopener">Ver no Google Maps</a></p>' % (html.escape(linha), html.escape(maps))
if FIXO:
    addr_html += '\n      <p>Telefone: %s</p>' % html.escape(FIXO)
if EMAIL:
    addr_html += '\n      <p>E-mail: <a href="mailto:%s">%s</a></p>' % (html.escape(EMAIL), html.escape(EMAIL))

faq = re.findall(r"<summary><h3>(.*?)</h3></summary><div class=\"ans\">(.*?)</div></details>", src, re.S)
faq_ld = {"@type": "FAQPage", "@id": SITE + "/#duvidas", "mainEntity": [
    {"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(a)}} for q, a in faq]}

for k, v in tel.items():
    src = src.replace("{{%s}}" % k, v)
src = src.replace("{{EMAIL_LD}}", json.dumps(EMAIL)).replace("{{ADDRESS_LD}}", json.dumps(addr_ld, ensure_ascii=False)).replace("{{ADDRESS_HTML}}", addr_html)

out = (src.replace("{{FAQ_JSONLD}}", json.dumps(faq_ld, ensure_ascii=False, indent=2).replace("\n", "\n    "))
          .replace("{{SITE}}", SITE)
          .replace("{{WA_ICON}}", WA_ICON)
          .replace("{{LOGO}}", data_uri("logo.webp", "image/webp"))
          .replace("{{RAUL}}", data_uri("raul.webp", "image/webp"))
          .replace("{{FAVICON}}", data_uri("favicon.png", "image/png")))
assert "{{" not in out, re.findall(r"\{\{\w+\}\}", out)
(ROOT / "index.html").write_text(out, encoding="utf-8")
print("index.html:", len(out.encode()), "bytes,", len(faq), "perguntas no FAQ")
