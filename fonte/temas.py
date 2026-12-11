"""Páginas de tema (busca no Google): sistema fiscal, arquivos para o contador e Sete Lagoas.

Lido por fonte/segmentos.py, que já tem SITE, CSS, EXTRA_CSS, COMUM, PAGINAS, e(), seta, wa_icone,
icone_wa e WA. Os textos usam só o que o site já afirma sobre o sistema e a empresa; para mudar
um texto, edite a lista TEMAS abaixo e rode  python fonte/montar.py
"""

# slug, título (aba do Google), descrição, selo, H1, lede, bloco 1 (h2, itens), bloco 2 (h2, texto, itens),
# perguntas, nome na trilha (breadcrumb), mensagem do WhatsApp, texto do link nas outras páginas
TEMAS = [
 dict(slug="sistema-fiscal",
  titulo="Sistema fiscal para lojas e automação fiscal | Gold Tech Sistemas",
  desc="Sistema fiscal para o varejo: NF-e e NFC-e com cálculo automático de impostos, XML, SPED Fiscal e Sintegra para o contador, estoque e financeiro. Demonstração grátis.",
  selo="Sistema fiscal para o varejo",
  h1="Sistema fiscal para lojas: a parte fiscal no automático, do caixa ao contador.",
  lede="A Gold Tech automatiza a rotina fiscal de quem vende: as notas saem certas, os impostos são calculados sozinhos e o contador recebe os arquivos sem você juntar nada. Mais de 230 empresas já emitem suas notas com a Gold Tech.",
  h2a="O que o sistema fiscal faz por você",
  itens_a=["Emite NF-e, NFC-e, CT-e e MDF-e, e NFS-e nas prefeituras atendidas.",
           "Calcula os impostos automaticamente e transmite as notas em tempo real para a SEFAZ, para a nota não voltar rejeitada.",
           "A tributação do produto pode ser preenchida automaticamente, e o cadastro já tem a aba da Reforma Tributária.",
           "Os produtos entram pelo XML das notas dos fornecedores, sem digitar item por item.",
           "Se a internet ou a SEFAZ cair, o PDV entra em contingência e continua emitindo NFC-e.",
           "O contador recebe os XML de entrada e saída, o SPED Fiscal e o Sintegra por e-mail, e pode usar o Portal do Contador."],
  h2b="Automação fiscal e gestão no mesmo sistema",
  texto_b="Sistema fiscal não precisa ser um programa separado. Na Gold Tech, a parte fiscal fica junto do caixa, do estoque e do financeiro.",
  itens_b=["Frente de caixa integrada à balança e à maquininha de cartão (TEF).",
           "Estoque com entradas, saídas e inventário.",
           "Contas a pagar e a receber, boletos, fluxo de caixa, conciliação bancária e DRE.",
           "Certificado digital A1 ou A3 emitido pela própria Gold Tech, implantação, treinamento e suporte humano de segunda a sexta, das 8h às 18h."],
  faq=[("O que é um sistema fiscal para loja?", "É o sistema que emite as notas fiscais da loja (NF-e e NFC-e), calcula os impostos, transmite tudo para a SEFAZ e guarda os arquivos que o contador precisa. Na Gold Tech ele vem junto do caixa, do estoque e do financeiro."),
       ("O sistema calcula os impostos sozinho?", "Calcula. Os impostos são calculados automaticamente na emissão e a nota é transmitida em tempo real para a SEFAZ."),
       ("Meu contador recebe os arquivos fiscais?", "Recebe. O sistema envia os XML das notas de entrada e saída, o SPED Fiscal e o Sintegra para o e-mail da contabilidade, e o contador ainda pode usar o Portal do Contador."),
       ("Quanto custa o sistema?", "Depende do tamanho da sua loja, do número de usuários e dos módulos que você precisa. Na demonstração gratuita você recebe o valor exato, sem compromisso.")],
  trilha="Sistema fiscal",
  wa="Olá, vim do site e queria saber mais sobre o sistema fiscal.",
  link="Sistema fiscal para lojas"),
 dict(slug="arquivos-fiscais-para-contador",
  titulo="XML, SPED Fiscal e Sintegra para o contador | Gold Tech Sistemas",
  desc="Sistema que envia os XML de entrada e saída, o SPED Fiscal e o Sintegra da loja para o e-mail do contador, com Portal do Contador. Menos retrabalho no fechamento.",
  selo="Arquivos fiscais para o contador",
  h1="XML, SPED Fiscal e Sintegra no e-mail do contador, sem o lojista juntar arquivo.",
  lede="Fechamento fiscal não precisa começar com cobrança de arquivo. Com a Gold Tech, a loja emite as notas e o sistema manda para a contabilidade o que ela precisa.",
  h2a="O que chega para a contabilidade",
  itens_a=["Os XML das notas de entrada e de saída.",
           "O arquivo do SPED Fiscal.",
           "O arquivo do Sintegra.",
           "Acesso ao Portal do Contador."],
  h2b="Por que o arquivo chega mais certo",
  texto_b="Arquivo bom nasce de nota bem emitida. O sistema cuida disso na origem, no caixa da loja.",
  itens_b=["Os impostos são calculados automaticamente e as notas são transmitidas em tempo real para a SEFAZ.",
           "Os produtos entram pelo XML das notas dos fornecedores, e a tributação do produto pode ser preenchida automaticamente.",
           "O cadastro de produto já tem a aba da Reforma Tributária.",
           "O cliente da contabilidade tem implantação, treinamento e suporte humano da Gold Tech, de segunda a sexta, das 8h às 18h."],
  faq=[("Como o contador recebe os arquivos da loja?", "Por e-mail. O sistema envia os XML das notas de entrada e saída, o SPED Fiscal e o Sintegra para o e-mail da contabilidade, e o contador ainda pode usar o Portal do Contador."),
       ("O lojista precisa fazer alguma coisa para enviar?", "Não precisa ficar juntando arquivo. O envio para o e-mail da contabilidade sai do próprio sistema."),
       ("Sou contador. Posso indicar o sistema para meus clientes?", "Pode. Fale com a gente pelo WhatsApp e mostramos o sistema funcionando, com o que chega para a contabilidade."),
       ("Vocês atendem fora de Sete Lagoas?", "Sim. Nossa sede é em Sete Lagoas-MG e atendemos empresas de todo o Brasil, com implantação e suporte a distância.")],
  trilha="Arquivos fiscais para o contador",
  wa="Olá, vim do site e queria saber mais sobre o envio de XML, SPED e Sintegra para o contador.",
  link="Arquivos fiscais para o contador"),
 dict(slug="sistema-para-loja-em-sete-lagoas",
  titulo="Sistema para loja em Sete Lagoas-MG com NF-e e NFC-e | Gold Tech",
  desc="Sistema para loja em Sete Lagoas-MG: emissor de NF-e e NFC-e, caixa, estoque e financeiro, com suporte humano de uma empresa da cidade. Demonstração gratuita.",
  selo="Sete Lagoas e região",
  h1="Sistema para loja em Sete Lagoas: nota fiscal, caixa e estoque com suporte daqui.",
  lede="A Gold Tech nasceu em Sete Lagoas com um propósito: tirar o peso fiscal das costas de quem vende. Nossa sede fica na Rua República Guiana, 40, Nova Cidade.",
  h2a="Para o comércio de Sete Lagoas",
  itens_a=["Emissor de NF-e e NFC-e com cálculo automático de impostos e transmissão em tempo real para a SEFAZ.",
           "Em Minas Gerais, a SEF/MG determina a NFC-e no lugar do cupom fiscal da antiga impressora fiscal (ECF). A NFC-e sai em impressora térmica comum, e a gente configura tudo na implantação.",
           "Frente de caixa integrada à balança e à maquininha de cartão, com contingência se a internet cair.",
           "Estoque e financeiro no mesmo sistema, e o contador recebe XML, SPED Fiscal e Sintegra por e-mail."],
  h2b="Uma equipe para cada etapa",
  texto_b="Você não fica sozinho com a parte fiscal. Cada etapa tem gente dedicada, do primeiro contato ao suporte do dia a dia.",
  itens_b=["Consultoria comercial: entende a rotina da sua loja e indica só o que você realmente precisa.",
           "Implantação e treinamento: configura o sistema, deixa as notas prontas para sair e treina sua equipe.",
           "Suporte especializado: atendimento humano e rápido, de segunda a sexta, das 8h às 18h.",
           "Certificado digital A1 ou A3 emitido pela própria Gold Tech."],
  faq=[("Onde fica a Gold Tech?", "Na Rua República Guiana, 40, Nova Cidade, Sete Lagoas-MG. O atendimento é de segunda a sexta, das 8h às 18h."),
       ("Ainda uso cupom fiscal. Preciso mudar para NFC-e?", "Em Minas Gerais, sim: a SEF/MG determina a NFC-e no lugar do cupom fiscal da antiga impressora fiscal (ECF). Ela sai em impressora térmica comum, sem lacre e sem a manutenção da ECF."),
       ("Vocês atendem cidades perto de Sete Lagoas?", "Sim. Nossa sede é em Sete Lagoas-MG e atendemos empresas de todo o Brasil, com implantação e suporte a distância."),
       ("Tem fidelidade ou multa para cancelar?", "Não. Aqui não tem fidelidade, e o valor vem por escrito na proposta, sem letra miúda.")],
  trilha="Sistema para loja em Sete Lagoas",
  wa="Olá, vim do site e queria saber mais sobre o sistema para minha loja em Sete Lagoas.",
  link="Sistema para loja em Sete Lagoas"),
]


def temas_links(atual=None):
    return "\n".join(f'<li><a href="/{t["slug"]}/">{e(t["link"])}</a></li>' for t in TEMAS if t is not atual)


def tema(p):
    url = f"{SITE}/{p['slug']}/"
    msg = quote(p["wa"])
    schema_faq = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
    schema_bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Gold Tech Sistemas", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": p["trilha"], "item": url}]}
    js = lambda d: json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    lista = lambda itens: "\n".join(f"<li>{e(t)}</li>" for t in itens)
    faq_html = "\n".join(f"<details><summary><span>{e(q)}</span></summary><p>{e(a)}</p></details>" for q, a in p["faq"])
    segs = "\n".join(f'<li><a href="/{o["slug"]}/">Sistema para {e(o["nome"])}</a></li>' for o in PAGINAS)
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
      <span class="eyebrow"><span>{e(p['selo'])}</span></span>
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
    <div class="wrap">
      <div class="sec-head"><h2>{e(p['h2a'])}</h2></div>
      <ul class="seg-list">
{lista(p['itens_a'])}
      </ul>
    </div>
  </section>
  <section class="sec alt">
    <div class="wrap">
      <div class="sec-head"><h2>{e(p['h2b'])}</h2><p>{e(p['texto_b'])}</p></div>
      <ul class="seg-list">
{lista(p['itens_b'])}
      </ul>
    </div>
  </section>
  <section class="sec">
    <div class="wrap">
      <div class="sec-head"><h2>Perguntas frequentes</h2></div>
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
      <p class="cta-note">Veja também:</p>
      <ul class="seg-links">
{temas_links(p)}
      </ul>
      <p class="cta-note">Segmentos que atendemos:</p>
      <ul class="seg-links">
{segs}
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
