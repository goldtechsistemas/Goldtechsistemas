# Como editar o site

O site publicado é o `index.html` da raiz do repositório. Ele é montado a partir de `fonte/pagina.html`. Não edite o `index.html` direto, porque a próxima montagem apaga a mudança.

## Mudar textos, seções ou cores

1. Edite `fonte/pagina.html`. Os trechos entre chaves duplas, como `{{logo}}` e `{{wa}}`, são preenchidos na montagem.
2. Rode `python fonte/montar.py`. Ele gera o `index.html` da raiz e avisa se alguma tag ficou aberta ou se falta imagem.
3. Abra o `index.html` no navegador para conferir.
4. Faça commit e push. A Vercel publica sozinha em goldtechsistemas.vercel.app.
5. Na Hostinger (goldtechsistemas.com), envie o `index.html` novo, e as imagens novas se houver, para a pasta `public_html` pelo Gerenciador de Arquivos.

## Páginas de segmento e SEO

- `python fonte/montar.py` também gera as páginas `sistema-para-*/index.html` e o `sitemap.xml`, a partir de `fonte/segmentos.py`. Para mudar o texto de um segmento, edite a lista `PAGINAS` nesse arquivo.
- A meta tag `google-site-verification` (Search Console) fica no começo de `fonte/pagina.html`. Não remova, senão o site perde a verificação.
- Na Hostinger, envie também as pastas `sistema-para-*` e o `sitemap.xml` para `public_html`.

## Imagens

- Todas ficam em `img/`, em WebP.
- Para adicionar ou trocar uma tela do sistema:
  `python fonte/imagens.py print.png p_nome --desfocar 100,200,400,260`
  Depois use `{{p_nome}}` no `src` da imagem em `fonte/pagina.html`. Precisa do Pillow (`pip install pillow`).
- O repositório é público. Desfoque sempre nomes de clientes e fornecedores, chaves de nota, valores e contatos antes de subir um print.
- Ao trocar uma imagem, prefira um nome novo. Com o mesmo nome, quem já visitou o site pode ver a antiga por até 7 dias, por causa da regra de cache do `.htaccess`.

## Área de downloads da implantação

- No rodapé, o link discreto "Downloads" abre um campo de senha. Com a senha certa aparecem os links (Clipp Pro, atualização, acesso remoto e scripts).
- Os links ficam cifrados dentro de `fonte/pagina.html`: sem a senha, ninguém os encontra no código nem no GitHub. A senha não fica guardada em lugar nenhum do repositório.
- Para trocar links ou senha: crie um arquivo de texto fora do repositório, com uma linha por link no formato `Nome | https://...`, e rode `python fonte/downloads.py caminho/da/lista.txt` (precisa do pacote `cryptography`). Ele pede a senha nova. Depois rode `python fonte/montar.py` e publique.

## Onde fica cada coisa

- WhatsApp, segmentos e logos de clientes: no começo de `fonte/montar.py` (constante `WA` e lista `SEGMENTOS`).
- Formulário: envia pelo Formspree (`formspree.io/f/maqkenaz`) e registra o evento Lead no Pixel da Meta.
- Regra de cache da Hostinger: `.htaccess`.
- A pasta `fonte/` não vai para a Vercel (está no `.vercelignore`) e não precisa ir para a Hostinger.

## Páginas de tema (SEO)

- `fonte/temas.py` gera as páginas `sistema-fiscal/`, `arquivos-fiscais-para-contador/` e `sistema-para-loja-em-sete-lagoas/`, feitas para buscas no Google ("sistema fiscal", arquivos para o contador e Sete Lagoas). Para mudar um texto, edite a lista `TEMAS` e rode `python fonte/montar.py`.
- Na Hostinger, envie também essas três pastas, o `sitemap.xml` e o `.htaccess` para `public_html`. O `.htaccess` manda `www.goldtechsistemas.com` para `goldtechsistemas.com`.
