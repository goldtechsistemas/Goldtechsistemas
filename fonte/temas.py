"""Páginas de tema (busca no Google): sistema fiscal, contador, Sete Lagoas, Reforma Tributária (CBS/IBS),
emissor de nota, PDV, estoque e ERP.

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
 dict(slug="reforma-tributaria-cbs-ibs",
  titulo="Reforma Tributária no sistema: CBS, IBS e cClassTrib | Gold Tech",
  desc="Sistema para a Reforma Tributária: cadastro de produto com aba de CBS e IBS, para as notas NF-e e NFC-e saírem com os novos campos, como CST e cClassTrib.",
  selo="Reforma Tributária: CBS e IBS",
  h1="Reforma Tributária: CBS, IBS e cClassTrib no sistema da sua loja.",
  lede="A Reforma Tributária muda os impostos sobre o consumo e muda também a nota fiscal. Na Gold Tech, o cadastro de produto já tem a aba da Reforma Tributária, para a sua loja passar pela transição sem susto.",
  h2a="O que muda na nota fiscal",
  itens_a=["A Lei Complementar 214/2025 criou a CBS, que é federal, e o IBS, de estados e municípios.",
           "A CBS substitui o PIS e a Cofins a partir de 2027. O IBS substitui o ICMS e o ISS aos poucos, de 2029 a 2032.",
           "Desde 2026, a NF-e e a NFC-e têm campos próprios para o IBS e a CBS.",
           "Em cada item da nota entram o CST do IBS e da CBS e o cClassTrib, o código que diz qual regra da lei vale para aquele produto."],
  h2b="Como a Gold Tech ajuda na transição",
  texto_b="A parte difícil da Reforma Tributária é deixar cada produto com a classificação certa. Isso começa no cadastro.",
  itens_b=["O cadastro de produto já tem a aba da Reforma Tributária.",
           "A tributação do produto pode ser preenchida automaticamente.",
           "Os impostos são calculados na emissão e a nota vai em tempo real para a SEFAZ.",
           "O contador recebe os XML, o SPED Fiscal e o Sintegra por e-mail, e a equipe da Gold Tech dá suporte humano de segunda a sexta, das 8h às 18h."],
  faq=[("O que são CBS e IBS?", "São os novos impostos sobre o consumo criados pela Reforma Tributária. A CBS é federal e substitui o PIS e a Cofins. O IBS é de estados e municípios e substitui o ICMS e o ISS."),
       ("O que é o cClassTrib?", "É o Código de Classificação Tributária do IBS e da CBS. Ele vai em cada item da nota, junto com o CST, e diz qual regra da lei vale para aquele produto."),
       ("O sistema da Gold Tech está preparado para a Reforma Tributária?", "O cadastro de produto já tem a aba da Reforma Tributária, e a tributação do produto pode ser preenchida automaticamente. Na demonstração gratuita a gente mostra como fica com os produtos da sua loja."),
       ("Quando a Reforma Tributária termina?", "A transição começou em 2026 e vai até 2033, quando o ICMS e o ISS deixam de existir e ficam só a CBS e o IBS.")],
  trilha="Reforma Tributária",
  wa="Olá, vim do site e queria saber como o sistema trata a Reforma Tributária (CBS e IBS).",
  link="Reforma Tributária: CBS e IBS"),
 dict(slug="emissor-de-nota-fiscal",
  titulo="Emissor de NF-e e NFC-e: sistema para emitir nota fiscal | Gold Tech",
  desc="Sistema para emitir nota fiscal: NF-e, NFC-e no lugar do cupom fiscal, CT-e, MDF-e e NFS-e, com cálculo automático de impostos e envio em tempo real à SEFAZ.",
  selo="Emissor de nota fiscal",
  h1="Emissor de NF-e e NFC-e: a nota sai certa, do balcão ao contador.",
  lede="Emitir nota fiscal não precisa travar a venda. Na Gold Tech, os impostos são calculados sozinhos e a nota vai em tempo real para a SEFAZ, sem você precisar ser especialista em imposto.",
  h2a="As notas que o sistema emite",
  itens_a=["NF-e, a nota fiscal eletrônica de venda para empresas e para outras operações.",
           "NFC-e, a nota do consumidor, que substituiu o antigo cupom fiscal da impressora fiscal (ECF).",
           "CT-e e MDF-e para quem transporta mercadorias.",
           "NFS-e nas prefeituras atendidas."],
  h2b="Menos nota rejeitada, menos retrabalho",
  texto_b="O emissor faz parte de um sistema completo, então a nota já nasce com os dados do cadastro e da venda.",
  itens_b=["Impostos calculados automaticamente e transmissão em tempo real para a SEFAZ.",
           "Produtos cadastrados pelo XML das notas dos fornecedores, e a tributação pode ser preenchida automaticamente.",
           "Se a internet ou a SEFAZ cair, o PDV entra em contingência e continua emitindo NFC-e.",
           "Certificado digital A1 ou A3 emitido pela própria Gold Tech, e o contador recebe os XML por e-mail."],
  faq=[("Qual a diferença entre NF-e e NFC-e?", "A NFC-e é a nota da venda ao consumidor no caixa, a que substituiu o cupom fiscal. A NF-e é usada nas vendas para empresas e em outras operações, como devolução e transferência."),
       ("Ainda posso emitir cupom fiscal?", "Em Minas Gerais, a SEF/MG determina a NFC-e no lugar do cupom fiscal da antiga impressora fiscal (ECF). A NFC-e sai em impressora térmica comum, e a gente configura tudo na implantação."),
       ("Preciso de certificado digital para emitir nota?", "Precisa. A própria Gold Tech emite o certificado digital A1 ou A3 para a sua empresa."),
       ("O que acontece se a internet cair na hora da venda?", "O PDV entra em contingência e continua emitindo NFC-e, para a sua loja não parar de vender.")],
  trilha="Emissor de nota fiscal",
  wa="Olá, vim do site e queria saber mais sobre o emissor de NF-e e NFC-e.",
  link="Emissor de NF-e e NFC-e"),
 dict(slug="sistema-pdv-frente-de-caixa",
  titulo="Sistema PDV frente de caixa com NFC-e, balança e TEF | Gold Tech",
  desc="Sistema PDV para loja: frente de caixa com NFC-e emitida na hora, integrada à balança e à maquininha de cartão (TEF), com contingência se a internet cair.",
  selo="PDV e frente de caixa",
  h1="Sistema PDV: frente de caixa rápida, com NFC-e na hora e sem fila.",
  lede="O caixa é onde a loja ganha dinheiro, então ele não pode parar. O PDV da Gold Tech emite a NFC-e na hora, conversa com a balança e com a maquininha, e segue vendendo mesmo se a internet cair.",
  h2a="O que o PDV faz",
  itens_a=["Emite a NFC-e na hora da venda, a nota que substituiu o antigo cupom fiscal.",
           "Integra com a balança e com a maquininha de cartão (TEF).",
           "Se a internet ou a SEFAZ cair, entra em contingência e continua emitindo NFC-e.",
           "Monta orçamentos e envia pelo WhatsApp, em PDF ou por e-mail."],
  h2b="O caixa ligado ao resto da loja",
  texto_b="A frente de caixa faz parte do mesmo sistema do estoque, do financeiro e da parte fiscal.",
  itens_b=["Estoque com entradas, saídas, inventário, vários depósitos e alertas de reposição.",
           "Vendas no cartão e no PIX organizadas em contas a receber, com conciliação bancária.",
           "Impostos calculados automaticamente e notas transmitidas em tempo real para a SEFAZ.",
           "Implantação, treinamento da equipe do caixa e suporte humano de segunda a sexta, das 8h às 18h."],
  faq=[("PDV e frente de caixa são a mesma coisa?", "São. PDV quer dizer ponto de venda, e frente de caixa é o nome que o comércio usa para o mesmo lugar: onde a venda é registrada e paga."),
       ("O PDV emite cupom fiscal?", "Emite a NFC-e, que substituiu o cupom fiscal. Em Minas Gerais, a SEF/MG determina a NFC-e no lugar do cupom da antiga impressora fiscal (ECF)."),
       ("Funciona com balança e maquininha de cartão?", "Funciona. A frente de caixa é integrada à balança e à maquininha de cartão (TEF)."),
       ("E se a internet cair?", "O PDV entra em contingência e continua emitindo NFC-e, para a loja não parar.")],
  trilha="PDV e frente de caixa",
  wa="Olá, vim do site e queria saber mais sobre o PDV (frente de caixa).",
  link="PDV e frente de caixa"),
 dict(slug="sistema-de-estoque",
  titulo="Sistema de controle de estoque com nota fiscal | Gold Tech Sistemas",
  desc="Sistema de estoque para loja: entradas pelo XML do fornecedor, saídas, inventário, vários depósitos e alertas de reposição, junto com NF-e, NFC-e e financeiro.",
  selo="Controle de estoque",
  h1="Sistema de controle de estoque: saiba o que tem na loja sem contar na mão.",
  lede="Estoque errado é venda perdida ou dinheiro parado. Na Gold Tech, o estoque fica no mesmo sistema da nota fiscal e do caixa, então cada entrada e cada venda já mexem nele.",
  h2a="O que o controle de estoque faz",
  itens_a=["Registra entradas, saídas e inventário.",
           "Controla vários depósitos.",
           "Avisa quando um produto precisa de reposição.",
           "Cadastra o produto com preço, custo, estoque mínimo e código de barras."],
  h2b="Estoque, nota e caixa no mesmo sistema",
  texto_b="Controle de estoque funciona melhor quando ninguém precisa digitar a mesma coisa duas vezes.",
  itens_b=["Os produtos entram pelo XML das notas dos fornecedores, sem digitar item por item.",
           "A tributação do produto pode ser preenchida automaticamente, e o cadastro já tem a aba da Reforma Tributária.",
           "Frente de caixa integrada à balança e à maquininha, com NFC-e emitida na hora.",
           "Financeiro com contas a pagar e a receber, fluxo de caixa e DRE."],
  faq=[("O sistema de estoque emite nota fiscal?", "Emite. O estoque faz parte do mesmo sistema que emite NF-e e NFC-e, com cálculo automático dos impostos."),
       ("Consigo dar entrada na mercadoria pelo XML?", "Consegue. Os produtos entram pelo XML das notas dos fornecedores, sem digitar item por item."),
       ("Dá para controlar mais de um depósito?", "Dá. O sistema controla vários depósitos e avisa quando um produto precisa de reposição."),
       ("Quanto custa?", "Depende do tamanho da sua loja, do número de usuários e dos módulos que você precisa. Na demonstração gratuita você recebe o valor exato, sem compromisso.")],
  trilha="Sistema de estoque",
  wa="Olá, vim do site e queria saber mais sobre o controle de estoque.",
  link="Sistema de controle de estoque"),
 dict(slug="erp-para-varejo",
  titulo="ERP para varejo: gestão fiscal, estoque e financeiro | Gold Tech",
  desc="Sistema de gestão (ERP) para o comércio: controle fiscal com NF-e e NFC-e, PDV, estoque e financeiro com boletos, fluxo de caixa e DRE. Demonstração gratuita.",
  selo="ERP para o varejo",
  h1="ERP para o varejo: fiscal, caixa, estoque e financeiro num sistema só.",
  lede="Quando cada parte da loja fica num programa diferente, alguém passa o dia copiando dado. O ERP da Gold Tech junta tudo, para você cuidar de vender.",
  h2a="O que vem no sistema de gestão",
  itens_a=["Controle fiscal: NF-e, NFC-e, CT-e, MDF-e e NFS-e nas prefeituras atendidas, com impostos calculados automaticamente.",
           "PDV integrado à balança e à maquininha de cartão (TEF), com contingência se a internet cair.",
           "Estoque com entradas, saídas, inventário, vários depósitos e alertas de reposição.",
           "Financeiro com contas a pagar e a receber, boletos, cobrança pelo WhatsApp, fluxo de caixa, conciliação bancária e DRE."],
  h2b="Para quem é",
  texto_b="Mais de 230 empresas usam a Gold Tech, há mais de 15 anos.",
  itens_b=["Padarias, restaurantes, lojas de roupas, açougues, óticas, material de construção, hortifrútis e transportadoras.",
           "Também autopeças, agropecuárias, bicicletarias, revendas de gás e de bebidas.",
           "O contador recebe XML, SPED Fiscal e Sintegra por e-mail e pode usar o Portal do Contador.",
           "Backup automático, implantação, treinamento e suporte humano de segunda a sexta, das 8h às 18h."],
  faq=[("O que é um ERP?", "É o sistema de gestão que junta as áreas da empresa num lugar só. Na loja, isso quer dizer nota fiscal, caixa, estoque e financeiro conversando entre si."),
       ("O ERP faz o controle fiscal da loja?", "Faz. Ele emite as notas, calcula os impostos, transmite em tempo real para a SEFAZ e envia os arquivos fiscais para o contador."),
       ("Tem fidelidade?", "Não. Aqui não tem fidelidade, e o valor vem por escrito na proposta, sem letra miúda."),
       ("Vocês atendem fora de Sete Lagoas?", "Sim. Nossa sede é em Sete Lagoas-MG e atendemos empresas de todo o Brasil, com implantação e suporte a distância.")],
  trilha="ERP para varejo",
  wa="Olá, vim do site e queria saber mais sobre o sistema de gestão (ERP).",
  link="ERP para varejo"),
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
