"""Gera as páginas de segmento (uma pasta por segmento, com index.html) e atualiza o sitemap.xml.

Chamado automaticamente por fonte/montar.py. Para rodar sozinho:  python fonte/segmentos.py
Reaproveita o CSS e o logo da página principal (fonte/pagina.html). Os textos usam só o que o site
já afirma sobre o sistema; para mudar um texto, edite a lista PAGINAS abaixo.
"""
import os, re, json, html as H
from urllib.parse import quote

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SITE = "https://goldtechsistemas.com"
HOJE = "2026-12-11"

fonte = open(os.path.join(AQUI, "pagina.html"), encoding="utf-8").read()
CSS = re.search(r"<style>.*?</style>", fonte, re.S).group(0).replace('url("fonts/', 'url("/fonts/')

COMUM = [
    "NF-e, NFC-e, CT-e e MDF-e, e NFS-e nas prefeituras atendidas, com cálculo automático de impostos e transmissão em tempo real para a SEFAZ.",
    "Se a internet ou a SEFAZ cair, o PDV entra em contingência com um atalho no teclado e a NFC-e é transmitida quando a conexão voltar.",
    "Seu contador recebe os XML das notas, o SPED Fiscal e o Sintegra por e-mail, e ainda pode usar o Portal do Contador.",
    "A Gold Tech emite seu certificado digital A1 ou A3, treina sua equipe na implantação e atende por telefone e WhatsApp de segunda a sexta, das 8h às 18h.",
]

# chave da imagem, slug, nome (minúsculo), título, descrição, H1, lede, pontos, pergunta, resposta
PAGINAS = [
 dict(img="padaria", slug="sistema-para-padaria", nome="padaria", plural="padarias",
  titulo="Sistema para padaria com NFC-e e balança | Gold Tech Sistemas",
  desc="Sistema para padaria: NFC-e rápida no caixa, integração com balança e maquininha de cartão, estoque e financeiro. Suporte humano e demonstração gratuita.",
  h1="Sistema para padaria: caixa rápido e nota fiscal sem erro.",
  lede="Na padaria o balcão não pode parar. A Gold Tech reúne NFC-e, balança, maquininha de cartão, estoque e financeiro em um sistema só.",
  pontos=["O caixa emite a NFC-e na hora, em impressora térmica comum, para a fila andar mesmo no horário de pico.",
          "O caixa se integra com balança e com TEF (PayGo, Sitef, GetCard e outros), para o valor da venda ir direto para a maquininha.",
          "Estoque e financeiro ficam no mesmo sistema do caixa e da parte fiscal."],
  q="O sistema da Gold Tech serve para padaria?",
  a="Serve. O caixa emite NFC-e, se integra com balança e com TEF e continua vendendo em contingência se a internet cair. Na demonstração gratuita você vê o fluxo do balcão de uma padaria."),
 dict(img="restaurante", slug="sistema-para-restaurante", nome="restaurante", plural="restaurantes",
  titulo="Sistema para restaurante com NFC-e e TEF | Gold Tech Sistemas",
  desc="Sistema para restaurante: NFC-e emitida na hora do pagamento, TEF integrado, estoque e financeiro, com suporte humano. Peça uma demonstração gratuita.",
  h1="Sistema para restaurante: nota fiscal na hora, sem atrasar o cliente.",
  lede="Quando o movimento aperta, o caixa precisa resolver rápido. A Gold Tech une NFC-e, pagamento por cartão, estoque e financeiro no mesmo sistema.",
  pontos=["A NFC-e sai na hora do pagamento, em impressora térmica comum.",
          "O TEF (PayGo, Sitef, GetCard e outros) manda o valor direto para a maquininha, sem digitar duas vezes.",
          "Estoque e financeiro ficam junto da parte fiscal, sem planilha paralela."],
  q="O sistema da Gold Tech emite nota fiscal para restaurante?",
  a="Emite. O caixa gera a NFC-e com cálculo automático de impostos e transmite para a SEFAZ em tempo real. Se a conexão cair, o PDV entra em contingência e a nota é transmitida quando ela voltar."),
 dict(img="roupa", slug="sistema-para-loja-de-roupas", nome="loja de roupas", plural="lojas de roupas",
  titulo="Sistema para loja de roupas com NFC-e | Gold Tech Sistemas",
  desc="Sistema para loja de roupas: NFC-e rápida, cadastro de produtos pelo XML do fornecedor, estoque e financeiro. Suporte humano e demonstração gratuita.",
  h1="Sistema para loja de roupas: estoque organizado e nota sem dor de cabeça.",
  lede="Troque a digitação item por item por um sistema que cuida da parte fiscal, do caixa e do estoque no mesmo lugar.",
  pontos=["Os produtos entram pelo XML das notas dos seus fornecedores, e o código de barras ajuda a completar o cadastro.",
          "Os clientes são cadastrados só com o CNPJ.",
          "O caixa emite a NFC-e na hora, e estoque e financeiro ficam no mesmo sistema."],
  q="Preciso cadastrar todos os produtos da loja de novo?",
  a="Você não começa do zero. Os produtos entram pelo XML das notas dos seus fornecedores, os clientes só com o CNPJ, e na implantação nossa equipe organiza tudo com você."),
 dict(img="acougues", slug="sistema-para-acougue", nome="açougue", plural="açougues",
  titulo="Sistema para açougue com NFC-e e balança | Gold Tech Sistemas",
  desc="Sistema para açougue: NFC-e rápida no caixa, integração com balança, estoque e financeiro, com suporte humano. Peça uma demonstração gratuita.",
  h1="Sistema para açougue: balança integrada e nota fiscal no balcão.",
  lede="No açougue cada atendimento conta. A Gold Tech junta caixa, balança, NFC-e, estoque e financeiro em um sistema só.",
  pontos=["O caixa se integra com balança e com TEF, para o valor da venda ir direto para a maquininha.",
          "A NFC-e sai na hora, em impressora térmica comum, sem lacre e sem a manutenção da antiga impressora fiscal.",
          "Estoque e financeiro ficam no mesmo sistema do caixa."],
  q="O caixa funciona com a balança do açougue?",
  a="O caixa se integra com balança. Na demonstração gratuita você confirma a integração com o modelo que você usa."),
 dict(img="oticas", slug="sistema-para-otica", nome="ótica", plural="óticas",
  titulo="Sistema para ótica com NF-e, NFC-e e estoque | Gold Tech Sistemas",
  desc="Sistema para ótica: NF-e e NFC-e, NFS-e nas prefeituras atendidas, estoque e financeiro, com suporte humano. Peça uma demonstração gratuita.",
  h1="Sistema para ótica: venda, nota fiscal e estoque no mesmo lugar.",
  lede="Deixe a parte fiscal com o sistema e o balcão com a sua equipe. A Gold Tech cuida das notas, do caixa, do estoque e do financeiro.",
  pontos=["Emite NF-e e NFC-e para a venda e, nas prefeituras atendidas, NFS-e para os serviços.",
          "Os produtos entram pelo XML das notas dos fornecedores, sem digitar item por item.",
          "O contador recebe os XML, o SPED Fiscal e o Sintegra por e-mail."],
  q="O sistema emite nota de serviço para a ótica?",
  a="Emite NFS-e nas prefeituras atendidas. Para saber se a sua está na lista, fale com a gente pelo WhatsApp ou na demonstração gratuita."),
 dict(img="material", slug="sistema-para-material-de-construcao", nome="material de construção", plural="lojas de material de construção",
  titulo="Sistema para material de construção | Gold Tech Sistemas",
  desc="Sistema para loja de material de construção: NF-e e NFC-e, cadastro pelo XML do fornecedor, estoque e financeiro. Suporte humano e demonstração gratuita.",
  h1="Sistema para material de construção: NF-e, estoque e financeiro juntos.",
  lede="Muitos produtos, muitas notas, muito retrabalho. A Gold Tech organiza a parte fiscal, o estoque e o financeiro da sua loja em um sistema só.",
  pontos=["Emite NF-e e NFC-e com cálculo automático de impostos e transmissão em tempo real para a SEFAZ.",
          "Os produtos entram pelo XML das notas dos fornecedores, e o código de barras ajuda a completar o cadastro.",
          "Estoque e financeiro ficam no mesmo sistema, e o contador recebe tudo por e-mail."],
  q="Dá para importar os produtos das notas dos fornecedores?",
  a="Dá. Os produtos entram pelo XML das notas dos seus fornecedores, e o código de barras ajuda a completar o cadastro. Na implantação, nossa equipe organiza tudo com você."),
 dict(img="hortifruti", slug="sistema-para-hortifruti", nome="hortifrúti", plural="hortifrútis",
  titulo="Sistema para hortifrúti com NFC-e e balança | Gold Tech Sistemas",
  desc="Sistema para hortifrúti: NFC-e rápida no caixa, integração com balança, estoque e financeiro. Suporte humano e demonstração gratuita.",
  h1="Sistema para hortifrúti: caixa ágil, balança integrada e nota correta.",
  lede="Em hortifrúti o giro é rápido e o caixa não pode travar. A Gold Tech une NFC-e, balança, estoque e financeiro em um sistema só.",
  pontos=["O caixa se integra com balança e com TEF.",
          "A NFC-e sai na hora, em impressora térmica comum, com cálculo automático de impostos.",
          "Se a internet cair, o PDV entra em contingência e continua vendendo."],
  q="E se a internet cair no meio do movimento?",
  a="O caixa continua vendendo. O PDV entra em modo de contingência com um atalho no teclado, a NFC-e sai na hora e é transmitida para a SEFAZ quando a conexão voltar."),
 dict(img="transportadora", slug="sistema-para-transportadora", nome="transportadora", plural="transportadoras",
  titulo="Sistema para transportadora com CT-e e MDF-e | Gold Tech Sistemas",
  desc="Sistema para transportadora: emissão de CT-e e MDF-e com transmissão em tempo real para a SEFAZ, financeiro e suporte humano. Demonstração gratuita.",
  h1="Sistema para transportadora: CT-e e MDF-e sem complicação.",
  lede="Documento fiscal parado é caminhão parado. A Gold Tech emite CT-e e MDF-e e cuida do financeiro no mesmo sistema.",
  pontos=["Emite CT-e e MDF-e, além de NF-e, com transmissão em tempo real para a SEFAZ.",
          "O financeiro fica no mesmo sistema da parte fiscal.",
          "O contador recebe os XML, o SPED Fiscal e o Sintegra por e-mail."],
  q="O sistema emite CT-e e MDF-e?",
  a="Emite. Além de NF-e e NFC-e, o sistema emite CT-e e MDF-e com cálculo automático de impostos e transmissão em tempo real para a SEFAZ."),
]

e = lambda t: H.escape(t, quote=True)
seta = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
wa_icone = '<svg class="wa-ico" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><use href="#i-wa"/></svg>'
icone_wa = re.search(r'<symbol id="i-wa".*?</symbol>', fonte, re.S).group(0)
WA = "https://wa.me/5531995544328?text="

EXTRA_CSS = """<style>
.seg-hero .wrap{display:block}.seg-hero h1{font-size:clamp(2rem,1.4rem + 2.6vw,3.4rem);max-width:19em;margin-top:20px}
.seg-hero .lede{max-width:40em}
.seg-grid{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:clamp(28px,5vw,64px);align-items:start}
.seg-list{list-style:none;margin:0;padding:0;display:grid;gap:14px}
.seg-list li{padding:18px 20px;border:1px solid var(--line-2);border-radius:14px;background:var(--ink-2);color:var(--muted)}
.seg-list li strong{color:var(--text)}
.seg-foto{margin:0}.seg-foto img{width:100%;height:auto;border-radius:18px;display:block}
.seg-links{display:flex;flex-wrap:wrap;gap:10px 18px;list-style:none;margin:14px 0 0;padding:0}
.seg-links a{color:var(--muted);font-size:var(--t-sm)}.seg-links a:hover{color:var(--text)}
@media(max-width:820px){.seg-grid{grid-template-columns:1fr}}
</style>"""

def pagina(p):
    url = f"{SITE}/{p['slug']}/"
    msg = quote(f"Olá, vim do site e queria saber mais sobre o sistema para {p['nome']}.")
    faq = [(p["q"], p["a"]),
           ("Quanto custa o sistema?", "Depende do tamanho da sua loja, do número de usuários e dos módulos que você precisa. Na demonstração gratuita você recebe o valor exato, sem compromisso."),
           ("Tem fidelidade ou multa para cancelar?", "Não. Aqui não tem fidelidade, e o valor vem por escrito na proposta, sem letra miúda.")]
    schema_faq = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    schema_bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gold Tech Sistemas", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": f"Sistema para {p['nome']}", "item": url}]}
    js = lambda d: json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    pontos = "\n".join(f"<li>{e(t)}</li>" for t in p["pontos"])
    comum = "\n".join(f"<li>{e(t)}</li>" for t in COMUM)
    faq_html = "\n".join(f"<details><summary><span>{e(q)}</span></summary><p>{e(a)}</p></details>" for q, a in faq)
    outros = "\n".join(f'<li><a href="/{o["slug"]}/">Sistema para {e(o["nome"])}</a></li>' for o in PAGINAS if o is not p)
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="google-site-verification" content="5vsTfVfyhkAsCy-APcQGLz9_2skmTlF89l5sfSM8QE0">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p['titulo'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#080705">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Gold Tech Sistemas">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(p['titulo'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script type="application/ld+json">{js(schema_bc)}</script>
<script type="application/ld+json">{js(schema_faq)}</script>
<link rel="preload" href="/fonts/onest.woff2" as="font" type="font/woff2" crossorigin>
{CSS}
{EXTRA_CSS}
</head>
<body>
<header class="top">
  <nav class="sitenav" aria-label="Navegação do site">
    <div class="wrap">
      <a class="brand" href="/"><img src="/img/logo-76.webp" srcset="/img/logo-76.webp 2x, /img/logo.webp 3x" width="151" height="38" alt="Gold Tech Sistemas"></a>
      <ul><li><a href="/">Página inicial</a></li><li><a href="/#segmentos">Segmentos</a></li><li><a href="/#duvidas">Dúvidas</a></li></ul>
      <a class="btn btn-gold btn-sm" href="/#demonstracao"><span class="t-full">Demonstração grátis</span><span class="t-short">Demo grátis</span></a>
    </div>
  </nav>
</header>
<main>
  <section class="hero seg-hero">
    <div class="wrap">
      <span class="eyebrow"><span>Sistema para {e(p['nome'])}</span></span>
      <h1>{e(p['h1'])}</h1>
      <p class="lede">{e(p['lede'])}</p>
      <div class="cta-row">
        <a class="btn btn-gold" href="/#demonstracao">Quero uma demonstração grátis {seta}</a>
        <a class="btn btn-line" href="{WA}{msg}" target="_blank" rel="noopener">{wa_icone}Falar no WhatsApp</a>
      </div>
      <p class="cta-note">Demonstração gratuita · Sem fidelidade · Seg a sex, 8h às 18h</p>
    </div>
  </section>
  <section class="sec">
    <div class="wrap seg-grid">
      <div>
        <div class="sec-head"><h2>O que muda na sua {e(p['nome'])}</h2></div>
        <ul class="seg-list">
{pontos}
        </ul>
      </div>
      <figure class="seg-foto"><img src="/img/{p['img']}.webp" width="360" height="450" alt="Sistema fiscal e de caixa para {e(p['nome'])}" loading="lazy" decoding="async"></figure>
    </div>
  </section>
  <section class="sec alt">
    <div class="wrap">
      <div class="sec-head"><h2>Tudo isso em um sistema só</h2><p>O que a Gold Tech entrega para {e(p['plural'])} e para o varejo em geral.</p></div>
      <ul class="seg-list">
{comum}
      </ul>
    </div>
  </section>
  <section class="sec">
    <div class="wrap">
      <div class="sec-head"><h2>Dúvidas de quem tem {e(p['nome'])}</h2></div>
      <div class="faq">
{faq_html}
      </div>
    </div>
  </section>
  <section class="sec alt">
    <div class="wrap">
      <div class="sec-head"><h2>Veja o sistema funcionando na sua rotina</h2><p>Agende uma demonstração gratuita e receba o valor exato, sem compromisso.</p></div>
      <div class="cta-row">
        <a class="btn btn-gold" href="/#demonstracao">Agendar demonstração grátis {seta}</a>
        <a class="btn btn-line" href="{WA}{msg}" target="_blank" rel="noopener">{wa_icone}Falar no WhatsApp</a>
      </div>
      <p class="cta-note">Outros segmentos que atendemos:</p>
      <ul class="seg-links">
{outros}
      </ul>
      <ul class="seg-links">
{temas_links()}
      </ul>
    </div>
  </section>
  <footer class="site">
    <div class="wrap">
      <div class="foot-bottom">
        <p class="legal"><span>© 2026 Gold Tech Sistemas</span><span>CNPJ 50.073.146/0001-35</span><span>Rua República Guiana, 40, Nova Cidade, Sete Lagoas-MG</span></p>
        <span class="foot-end"><a href="/">goldtechsistemas.com</a></span>
      </div>
    </div>
  </footer>
</main>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{icone_wa}</svg>
</body>
</html>
"""

exec(open(os.path.join(AQUI, "temas.py"), encoding="utf-8").read())

for p in PAGINAS + TEMAS:
    pasta = os.path.join(RAIZ, p["slug"])
    os.makedirs(pasta, exist_ok=True)
    open(os.path.join(pasta, "index.html"), "w", encoding="utf-8").write(tema(p) if p in TEMAS else pagina(p))

urls = [("/", "1.0")] + [(f"/{p['slug']}/", "0.8") for p in TEMAS + PAGINAS]
xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
xml += "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{HOJE}</lastmod></url>\n" for u, _ in urls) + "</urlset>\n"
open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8").write(xml)
print(f"{len(PAGINAS)} páginas de segmento + {len(TEMAS)} páginas de tema + sitemap.xml gerados")
