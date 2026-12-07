"""Gera o site estático da NOOZ. Rode: python3 src/build.py (a partir da raiz do site)."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://nooz.design"
EMAIL = "oi@nooz.design"
PHONE = "+55 11 96479-7799"
WHATS = "https://wa.me/5511964797799"
FORM_ACTION = f"https://formsubmit.co/{EMAIL}"

ARROW = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M4.5 11.5L11.5 4.5M11.5 4.5H5.5M11.5 4.5V10.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LOGO = (ROOT / "assets/img/logo.svg").read_text().replace('fill="#0B0B0B"', "")

def btn(label, href, kind="primary"):
    return f'<a class="btn btn-{kind}" href="{href}">{escape(label)}{ARROW}</a>'

# ---------------------------------------------------------------- dados dos cases
CASES = [
    dict(slug="selecao-invisivel", title="Seleção Invisível", client="SP Invisível", img="selecao.jpg",
         summary="Campanha fez do clima de Copa uma forma de arrecadar recursos para ONG voltada à população em situação de rua.",
         services=["Direção criativa", "Logo", "Design", "Social"], tags=["Campanha", "Direção criativa", "Branding"]),
    dict(slug="ecoe-essas-vozes", title="#EcoeEssasVozes", client="ACNUR", img="ecoe.jpg",
         summary="Campanha “vaza” áudios de mulheres refugiadas.",
         services=["Social", "Design", "Direção criativa", "Filme"], tags=["Campanha", "Direção criativa", "Filme"]),
    dict(slug="45-anos-visao-mundial", title="45 anos da Visão Mundial Brasil", client="Visão Mundial", img="vm45.png",
         summary="Campanha convidou brasileiros a serem heróis anônimos para crianças e adolescentes do Brasil.",
         services=["Web design", "Branding", "Logo", "Direção criativa", "Social", "Filme", "Design"], tags=["Campanha", "Branding", "Filme"]),
    dict(slug="escolhido", title="Escolhido", client="Visão Mundial", img="escolhido.jpg",
         summary="Inovação em apadrinhamento trouxe o melhor resultado digital na história da Visão Mundial Brasil.",
         services=["Web design", "Branding", "Design", "Direção criativa", "Logo", "Social", "Filme"], tags=["Campanha", "Branding", "Filme"]),
    dict(slug="pode-ser-abuso", title="Pode ser abuso", client="Fundação Abrinq", img="abuso.png",
         summary="Campanha que promoveu o combate ao abuso e à exploração sexual de crianças e adolescentes alcançou 7 milhões de pessoas nas mídias sociais.",
         services=["Filme", "Design", "Web design", "Branding", "Direção criativa"], tags=["Campanha", "Filme", "Branding"]),
    dict(slug="match-do-bem", title="Match do Bem", client="Transforma Brasil", img="match.png",
         summary="Plataforma de voluntariado com uma inteligência que fomenta o “match do bem”, conectando organizações a voluntários.",
         services=["Tecnologia", "Desenvolvimento de produto", "Branding", "Direção criativa", "Design", "Logo"], tags=["Tecnologia", "Branding"]),
    dict(slug="a-pandemia-que-ninguem-ve", title="Livro: A pandemia que ninguém vê", client="SP Invisível", img="pandemia.jpg",
         summary="Obra reuniu relatos de pessoas que não tinham teto para se proteger ou precisavam sair de casa para trabalhar durante a pandemia.",
         services=["Direção criativa", "Design"], tags=["Editorial", "Direção criativa"]),
    dict(slug="a-cidade-que-ninguem-ve", title="Livro: A cidade que ninguém vê", client="SP Invisível", img="cidade.jpg",
         summary="Obra que contou 100 histórias ouvidas pela ONG teve 2 mil exemplares vendidos.",
         services=["Direção criativa", "Design"], tags=["Editorial", "Direção criativa"]),
    dict(slug="festival-miolo-mole", title="Festival Miolo Mole", client="Doutores da Alegria", img="miolo.jpg",
         summary="Evento que comemorou os 30 anos da ONG e promoveu arrecadação de fundos, mobilizando diversas áreas de criação.",
         services=["Web design", "Branding", "Direção criativa", "Logo", "Filme", "Design", "Social"], tags=["Evento", "Branding", "Filme"]),
]
BY_SLUG = {c["slug"]: c for c in CASES}
FILTERS = ["Campanha", "Branding", "Direção criativa", "Filme", "Tecnologia", "Editorial", "Evento"]

# Conteúdo longo por case (o resto usa o resumo)
DETAIL = {
    "ecoe-essas-vozes": dict(
        client_full="ACNUR, a Agência da ONU para Refugiados",
        delivery="Site mulheresrefugiadas.org e campanha com artistas nas redes sociais",
        sections=[
            ("O contexto", "E se parássemos para escutar?", [
                "No começo da guerra na Ucrânia, o Brasil foi surpreendido por áudios vazados que objetificavam mulheres do país invadido. Eles vieram à tona enquanto a maior crise de refugiados na Europa desde a 2ª Guerra Mundial dominava as manchetes.",
                "A violência e a discriminação que atingem mulheres e meninas se multiplicam em situações de deslocamento forçado. A ideia, nascida no Instituto Máquina do Bem, deu início à campanha #EcoeEssasVozes, do ACNUR Brasil: criamos o site mulheresrefugiadas.org para chamar atenção para a vulnerabilidade dessas mulheres e engajar doadores em ações específicas para elas.",
            ]),
        ],
        highlight="Mulheres são metade das 82 milhões de pessoas obrigadas a deixar suas casas no mundo.",
        gallery=["ecoe-2.jpg", "ecoe-3.jpg"],
        execution=("A execução", "Vozes conhecidas para ecoar vozes invisíveis.",
                   "Junto do ACNUR, convidamos artistas para interpretar e “vazar” áudios de mulheres refugiadas em suas redes sociais, ecoando essas histórias para milhões de pessoas no Brasil.",
                   ["Letícia Spiller", "Daniele Suzuki", "Carolina Ferraz", "Paloma Bernardi", "Xuxa", "Zezé Motta", "Isabella Prata", "Maria da Penha"]),
        video=("dxuOvbGlp7M", "Filme da campanha #EcoeEssasVozes"),
        press=["Folha de S.Paulo", "Quebrando o Tabu", "Projetemos"],
    ),
    "45-anos-visao-mundial": dict(
        client_full="Visão Mundial Brasil",
        delivery="Identidade da campanha, peças digitais, landing pages, checkouts, papelaria e OOH",
        sections=[
            ("O cliente", "Fé que se traduz em proteção à infância.", [
                "Fundada em 1950, a Visão Mundial é uma organização cristã de desenvolvimento, incidência política e resposta a emergências, que atua para superar pobreza e injustiça sem distinção de credo, etnia ou gênero. No Brasil desde 1975, protege crianças e adolescentes em situação de maior vulnerabilidade.",
            ]),
            ("O trabalho", "Heróis anônimos.", [
                "O Instituto Máquina do Bem foi responsável pela campanha que celebrou os 45 anos da Visão Mundial no Brasil. Com objetivo institucional e de captação, o trabalho envolveu identidade visual, comunicações digitais (posts, e-mails, landing pages e checkouts), papelaria e peças out of home.",
                "O apelo central convidou doadores a serem heróis anônimos. A iniciativa alcançou milhares de pessoas pelo Brasil e ajudou a construir a imagem da Visão Mundial no país.",
            ]),
        ],
    ),
    "escolhido": dict(
        client_full="Visão Mundial Brasil",
        quote=("O Escolhido trouxe muito afeto para o dia a dia de toda a equipe envolvida. Para mim, foi tão emocionante que me inscrevi para apadrinhar a Ana, de 4 anos, que falou que me escolheu porque eu sou muito bonita.",
               "Luciana Petersen", "Redatora da Máquina do Bem"),
    ),
}

# ---------------------------------------------------------------- partes
NAV = [("Sobre", "/sobre/"), ("Cases", "/cases/"), ("Serviços", "/#servicos"), ("Contato", "/#contato")]

def header(active=None, dark=False):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if l == active else ""}>{l}</a></li>' for l, h in NAV)
    return f'''<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header{' is-dark' if dark else ''}">
  <div class="wrap">
    <a class="logo" href="/" aria-label="NOOZ — página inicial">{LOGO}</a>
    <nav class="nav" id="nav" aria-label="Principal"><ul>{items}</ul></nav>
    <div class="header-cta">{btn("Vamos conversar", "/#contato")}</div>
    <button class="menu-toggle" type="button" aria-controls="nav" aria-expanded="false" aria-label="Abrir menu">
      <svg width="18" height="12" viewBox="0 0 18 12" aria-hidden="true"><path d="M1 2h16M1 10h16" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
    </button>
  </div>
</header>'''

FOOTER = f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand">
        <a class="logo" href="/" aria-label="NOOZ — página inicial">{LOGO}</a>
        <p>Design para um mundo melhor.<br>Estúdio de marca e design em São Paulo.</p>
        {btn("Vamos conversar", "/#contato")}
      </div>
      <div class="footer-cols">
        <div><h2>Navegação</h2><ul>{"".join(f'<li><a href="{h}">{l}</a></li>' for l, h in NAV)}</ul></div>
        <div><h2>Contato</h2><ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{WHATS}" rel="noopener">{PHONE}</a></li>
          <li>São Paulo, Brasil</li></ul></div>
        <div><h2>Redes</h2><ul><li><a href="https://www.behance.net/noozdesign" rel="noopener">Behance</a></li></ul></div>
      </div>
    </div>
    <div class="footer-wordmark"><img src="/assets/img/wordmark.svg" alt="" width="1468" height="98" loading="lazy"></div>
    <div class="footer-bottom"><span>© <span id="year">2026</span> NOOZ Serviços de Design e Marketing Ltda.</span><span>Feito em São Paulo</span></div>
  </div>
</footer>'''

def page(title, description, path, body, active=None, dark=False, og_image="/assets/img/og.jpg"):
    full = f"{title} | NOOZ" if title != "NOOZ" else "NOOZ — Design para um mundo melhor"
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NOOZ">
<meta property="og:title" content="{escape(full)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B0B0B">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
</head>
<body>
{header(active, dark)}
<main id="conteudo">
{body}
</main>
{FOOTER}
<script src="/assets/js/main.js" defer></script>
</body>
</html>
'''

def img(name, alt, w=1600, h=1200, eager=False):
    # Sem arquivo da imagem ainda: bloco neutro no lugar, sem ícone quebrado
    if not (ROOT / "assets/img/cases" / name).exists():
        return f'<div class="img-placeholder" style="aspect-ratio:{w}/{h}" aria-hidden="true"></div>'
    lazy = "" if eager else ' loading="lazy"'
    return f'<img src="/assets/img/cases/{name}" alt="{escape(alt)}" width="{w}" height="{h}"{lazy} decoding="async">'

CLIENTS = [("unicef", "Unicef"), ("acnur", "ACNUR"), ("fundacao-abrinq", "Fundação Abrinq"), ("visao-mundial", "Visão Mundial"),
           ("doutores-da-alegria", "Doutores da Alegria"), ("transforma-brasil", "Transforma Brasil"), ("fundo-brasil", "Fundo Brasil"),
           ("forum-seguranca-publica", "Fórum Brasileiro de Segurança Pública"), ("habitat", "Habitat for Humanity")]

def case_card(c, heading="h3", big=False, show_summary=False):
    tags = "".join(f'<span class="tag">{escape(t)}</span>' for t in c["tags"][:3])
    summary = f'<p class="summary">{escape(c["summary"])}</p>' if show_summary else ""
    return f'''<a class="case-card" href="/cases/{c["slug"]}/" data-tags="{escape("|".join(c["tags"]))}">
  <div class="media">{img(c["img"], f'Imagem do case {c["title"]}')}</div>
  <div class="meta"><span class="eyebrow">{escape(c["client"])}</span></div>
  <{heading} class="{'h3' if big else 'h4'}">{escape(c["title"])}</{heading}>
  {summary}
  <div class="tags">{tags}</div>
</a>'''

def cta_band(text="Tem uma causa que precisa ser contada?"):
    return f'''<section class="section bg-orange"><div class="wrap cta-band">
  <h2 class="h2">{escape(text)}</h2>{btn("Vamos conversar", "/#contato", "dark")}
</div></section>'''

# ---------------------------------------------------------------- home
SERVICES = [
    ("Branding e identidade visual", "Quando a marca não comunica quem ela realmente é, construímos identidade do zero ou repaginamos o que já existe: nome, narrativa, sistema visual e voz, tudo amarrado para contar uma história coerente, não só “ficar bonito”.",
     ["Estratégia de marca", "Naming", "Arquitetura de marca", "Identidade visual", "Tom de voz", "Brandbook"]),
    ("Direção criativa", "Conceito e direção de arte para campanhas, produtos e lançamentos. Da ideia central à última peça, garantimos que tudo fale a mesma língua e mobilize quem precisa ser mobilizado.",
     ["Conceito de campanha", "Direção de arte", "Filme e foto", "Peças digitais e impressas"]),
    ("Comunicação especializada", "Planejamento, redação e redes para levar a causa mais longe: campanhas de captação, conteúdo e posicionamento para organizações sociais e marcas com propósito.",
     ["Planejamento de comunicação", "Campanhas de captação", "Gestão de redes sociais", "Diagnóstico de marca"]),
    ("Tecnologia acessível", "Sites, landing pages e produtos digitais simples e humanizados, pensados para converter e para que a sua equipe consiga manter.",
     ["Sites e landing pages", "Produtos digitais", "Mecanismos de doação", "UX e UI"]),
]

def home():
    services = ""
    for i, (title, text, items) in enumerate(SERVICES):
        open_ = i == 0
        chips = "".join(f'<li class="tag">{escape(x)}</li>' for x in items)
        services += f'''<div class="service{' is-open' if open_ else ''}">
  <h3><button class="service-btn" type="button" aria-expanded="{'true' if open_ else 'false'}" aria-controls="serv-{i}" id="serv-btn-{i}">
    <span class="num">0{i+1}</span><span class="h3">{escape(title)}</span><span class="service-icon" aria-hidden="true"></span>
  </button></h3>
  <div class="service-panel" id="serv-{i}" role="region" aria-labelledby="serv-btn-{i}"{'' if open_ else ' hidden'}>
    <p>{escape(text)}</p>
    <div class="deliverables"><span class="eyebrow">Entregas</span><ul class="tags">{chips}</ul></div>
  </div>
</div>'''
    f = BY_SLUG["selecao-invisivel"]
    grid = "".join(case_card(BY_SLUG[s]) for s in ["ecoe-essas-vozes", "45-anos-visao-mundial", "pode-ser-abuso"])
    chips = "".join(
        f'<input type="radio" name="interesse" id="int-{i}" value="{v}"{" checked" if i == 0 else ""}><label class="tag" for="int-{i}">{v}</label>'
        for i, v in enumerate(["Branding", "Direção criativa", "Comunicação", "Tecnologia", "Outro"]))
    body = f'''
<section class="hero" aria-labelledby="hero-title">
  <div class="hero-pattern" aria-hidden="true"><img src="/assets/img/wordmark.svg" alt=""><img src="/assets/img/wordmark.svg" alt=""></div>
  <div class="wrap hero-inner">
    <p class="eyebrow hero-eyebrow">Estúdio de marca e design em São Paulo</p>
    <h1 class="display-xl" id="hero-title">Design para<br>um mundo <span class="accent">melhor.</span></h1>
    <div class="hero-sub">
      <p class="body-l">A NOOZ é um estúdio-autor que transforma causas e negócios em marcas críveis. Estratégia, identidade e comunicação para quem quer fazer o bem, bem feito.</p>
      <div class="btn-row">{btn("Vamos conversar", "#contato")}{btn("Ver cases", "/cases/", "outline")}</div>
    </div>
    <div class="hero-foot eyebrow"><span>ONGs, negócios de impacto e marcas com propósito</span></div>
  </div>
</section>

<section class="section bg-white clients" aria-labelledby="clientes-title" style="padding-block:80px">
  <div class="wrap">
    <div class="clients-head"><h2 class="eyebrow" id="clientes-title">Quem já confia</h2></div>
    <ul class="client-logos">{"".join(f'<li><img src="/assets/img/clientes/{s}.png" alt="{escape(n)}" loading="lazy"></li>' for s, n in CLIENTS)}</ul>
  </div>
</section>

<section class="section" aria-labelledby="manifesto-title">
  <div class="wrap split">
    <div class="label"><p class="eyebrow">Manifesto</p></div>
    <div>
      <h2 class="display-l" id="manifesto-title">Nó é o problema.<br><span class="accent">Nós é a resposta.</span></h2>
      <div class="manifesto-cols">
        <p class="body-l">Moholy-Nagy dizia que design não é profissão, é atitude. A NOOZ leva isso a sério. Design começa antes do software: começa na decisão de encarar um problema em vez de só embelezá-lo. Nooz é nó e é nós: o emaranhado que a gente desata, e o nós de quem constrói junto.</p>
        <div class="stack-28"><p class="body-l muted">Marca é ativo de negócio. Propósito que não se prova no dia a dia vira enfeite. Bom design não deixa a causa bonita: deixa ela crível, sustentável e capaz de aguentar o escrutínio de quem está do lado de fora.</p>
        {btn("Conheça a NOOZ", "/sobre/", "outline")}</div>
      </div>
    </div>
  </div>
</section>

<section class="section bg-white" aria-labelledby="cases-title">
  <div class="wrap">
    <div class="section-head"><div class="titles"><p class="eyebrow">Cases</p><h2 class="h2" id="cases-title">Trabalhos que fazem o bem funcionar de verdade.</h2></div>{btn("Ver todos os cases", "/cases/", "outline")}</div>
    <a class="featured" href="/cases/{f["slug"]}/">
      <div class="media">{img(f["img"], "Cartazes da campanha Seleção Invisível com rostos de pessoas em situação de rua")}</div>
      <div class="info">
        <p class="eyebrow"><span class="accent">Em destaque</span>&nbsp;&nbsp;{escape(f["client"])}</p>
        <h3 class="h3">{escape(f["title"])}</h3>
        <p>{escape(f["summary"])}</p>
        <div class="tags">{"".join(f'<span class="tag">{t}</span>' for t in f["tags"])}</div>
        <span class="btn btn-dark">Ver case completo{ARROW}</span>
      </div>
    </a>
    <div class="grid-3">{grid}</div>
  </div>
</section>

<section class="section" id="servicos" aria-labelledby="servicos-title">
  <div class="wrap">
    <div class="section-head"><div class="titles"><p class="eyebrow">Serviços</p><h2 class="h2" id="servicos-title">Do nó à marca que se sustenta.</h2></div></div>
    <div class="services">{services}</div>
    <div class="services-cta"><p class="body-l">Não sabe por onde começar? Conte o seu desafio e a gente ajuda a encontrar o nó.</p>{btn("Começar um projeto", "#contato")}</div>
  </div>
</section>

<section class="section bg-ink" aria-labelledby="numeros-title">
  <div class="wrap">
    <div class="section-head"><div class="titles"><p class="eyebrow">Na prática</p><h2 class="h2" id="numeros-title">Quase duas décadas fazendo marca virar resultado.</h2></div></div>
    <ul class="stats">
      <li class="stat"><span class="display-l"><span class="accent">+</span>15</span><p>anos em marca, design e comunicação para o terceiro setor e grandes marcas</p></li>
      <li class="stat"><span class="display-l"><span class="accent">+</span>35</span><p>pessoas lideradas à frente do Instituto Máquina do Bem</p></li>
      <li class="stat"><span class="display-l"><span class="accent">+</span>80%</span><p>de Share of Voice conquistado na Printi como Head de Branding</p></li>
      <li class="stat"><span class="display-l">Top 4</span><p>mundial em Design Gráfico no WorldSkills Japão, 2007</p></li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="lider-title">
  <div class="wrap about">
    <div class="photo"><img src="/assets/img/leon.jpg" width="1080" height="1368" loading="lazy" alt="Retrato de Thiago Leon Marti, de óculos e camiseta escura, sorrindo em estúdio"></div>
    <div class="about-body">
      <p class="eyebrow">Quem lidera a NOOZ</p>
      <div><h2 class="h2" id="lider-title">Thiago Leon Marti</h2><p class="body-l accent" style="margin-top:8px">Fundador e Diretor Criativo</p></div>
      <p class="body-l">Autor de uma visão que trata marca e design como ativo de negócio, e não como acabamento. Quase duas décadas conduzindo identidade, estratégia de marca e comunicação para ONGs, times criativos e grandes organizações em momentos de virada.</p>
      <div class="about-blocks">
        <div><h3 class="eyebrow">Trajetória</h3><p class="small muted">Head de Branding, Design e Comunicação na Printi. Diretor Executivo do Instituto Máquina do Bem, com projetos para World Vision, Fundação Abrinq, Diaconia e ACNUR. Co-autor do relatório global Marketing Shots, da HubSpot.</p></div>
        <div><h3 class="eyebrow">Formação e ensino</h3><p class="small muted">Design Estratégico e Inovação pelo IED-SP e Design e Comunicação Visual pela Escola de Belas Artes de Budapeste. Mentor em direção de arte e estratégia de marca.</p></div>
      </div>
      {btn("Sobre a NOOZ", "/sobre/", "dark")}
    </div>
  </div>
</section>

<section class="section bg-orange" id="contato" aria-labelledby="contato-title">
  <div class="wrap contact">
    <div class="contact-intro">
      <p class="eyebrow">Contato</p>
      <h2 class="display-l" id="contato-title">Vamos desatar esse nó juntos?</h2>
      <p class="body-l measure">Não precisa ter tudo pronto. Conte o que está travando a sua marca e a gente responde em até 2 dias úteis.</p>
      <div class="contact-direct h4"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{WHATS}" rel="noopener">{PHONE} no WhatsApp</a></div>
    </div>
    <form class="form" action="{FORM_ACTION}" method="POST">
      <input type="hidden" name="_subject" value="Novo contato pelo site nooz.design">
      <input type="hidden" name="_next" value="{SITE}/obrigado/">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_captcha" value="false">
      <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="form-row">
        <div class="field"><label for="f-nome">Nome *</label><input id="f-nome" name="nome" required autocomplete="name" placeholder="Como podemos te chamar?"></div>
        <div class="field"><label for="f-email">E-mail *</label><input id="f-email" name="email" type="email" required autocomplete="email" placeholder="voce@organizacao.org"></div>
      </div>
      <div class="form-row">
        <div class="field"><label for="f-org">Organização ou projeto</label><input id="f-org" name="organizacao" autocomplete="organization" placeholder="Nome da instituição"></div>
        <div class="field"><label for="f-tel">Telefone</label><input id="f-tel" name="telefone" type="tel" autocomplete="tel" placeholder="(11) 90000-0000"></div>
      </div>
      <fieldset class="field"><legend>Como podemos ajudar?</legend><div class="chips">{chips}</div></fieldset>
      <div class="field"><label for="f-msg">Mensagem *</label><textarea id="f-msg" name="mensagem" required placeholder="Conte brevemente o desafio, prazos e o que você imagina."></textarea></div>
      <div class="form-foot"><p>Usamos seus dados só para responder a este contato.</p><button class="btn btn-dark" type="submit">Enviar mensagem{ARROW}</button></div>
    </form>
  </div>
</section>'''
    return page("NOOZ", "Estúdio de marca e design em São Paulo. Estratégia, identidade e comunicação para ONGs, negócios de impacto e marcas com propósito.", "/", body, dark=True)

# ---------------------------------------------------------------- cases
def cases_page():
    filters = f'<button class="tag" type="button" data-filter="todos" aria-pressed="true">Todos ({len(CASES)})</button>' + "".join(
        f'<button class="tag" type="button" data-filter="{t}" aria-pressed="false">{t}</button>' for t in FILTERS)
    cards = "".join(case_card(c, "h2", big=True, show_summary=True) for c in CASES)
    body = f'''
<section class="wrap page-intro">
  <div class="page-intro-row">
    <div><p class="eyebrow accent">Cases</p><h1 class="display-l">Fazer o bem,<br>bem feito.</h1></div>
    <p class="body-l">Campanhas, marcas e produtos criados com organizações da sociedade civil, negócios de impacto e marcas com propósito, muitos deles à frente do Instituto Máquina do Bem.</p>
  </div>
</section>
<section class="wrap cases-grid" aria-label="Lista de cases">
  <div class="filters" role="group" aria-label="Filtrar cases por tipo">{filters}</div>
  <p class="visually-hidden" id="filter-status" aria-live="polite"></p>
  <div class="grid-2">{cards}</div>
</section>
{cta_band()}'''
    return page("Cases", "Campanhas, marcas e produtos para ACNUR, Visão Mundial, Fundação Abrinq, SP Invisível e outras organizações.", "/cases/", body, active="Cases")

def case_page(c):
    d = DETAIL.get(c["slug"], {})
    i = CASES.index(c)
    nxt = CASES[(i + 1) % len(CASES)]
    facts = [("Cliente", d.get("client_full", c["client"])), ("Serviços", ", ".join(c["services"]))]
    if d.get("delivery"):
        facts.append(("Entrega", d["delivery"]))
    facts_html = "".join(f'<div><span class="eyebrow">{k}</span><span>{escape(v)}</span></div>' for k, v in facts)
    parts = []
    for n, (eb, title, paras) in enumerate(d.get("sections", [])):
        ps = "".join(f'<p class="body-l">{escape(p)}</p>' for p in paras)
        parts.append(f'<section class="section{" bg-white" if n % 2 else ""}"><div class="wrap split"><div class="label"><p class="eyebrow">{eb}</p><h2 class="h3">{escape(title)}</h2></div><div class="stack-28">{ps}</div></div></section>')
    if not d.get("sections"):
        parts.append(f'<section class="section"><div class="wrap split"><div class="label"><p class="eyebrow">O projeto</p></div><div class="stack-28"><p class="h3">{escape(c["summary"])}</p></div></div></section>')
    if d.get("highlight"):
        parts.append(f'<section class="section bg-ink highlight"><div class="wrap"><p class="eyebrow" style="margin-bottom:24px">O dado</p><p class="display-l">{escape(d["highlight"])}</p></div></section>')
    if d.get("gallery"):
        g = "".join(img(x, f"Peça da campanha {c['title']}", 1256, 1040) for x in d["gallery"])
        parts.append(f'<section class="section" style="padding-bottom:0"><div class="wrap gallery">{g}</div></section>')
    if d.get("execution"):
        eb, title, text, names = d["execution"]
        tags = "".join(f'<li class="tag">{escape(x)}</li>' for x in names)
        parts.append(f'<section class="section"><div class="wrap split"><div class="label"><p class="eyebrow">{eb}</p><h2 class="h3">{escape(title)}</h2></div><div class="stack-28"><p class="body-l">{escape(text)}</p><ul class="tags">{tags}</ul></div></div></section>')
    if d.get("video"):
        vid, label = d["video"]
        parts.append(f'<section class="section" style="padding-top:0"><div class="wrap"><div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" title="{escape(label)}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div></div></section>')
    if d.get("press"):
        li = "".join(f'<li><span class="h3">{escape(p)}</span></li>' for p in d["press"])
        parts.append(f'<section class="section bg-white"><div class="wrap split"><div class="label"><p class="eyebrow">Repercussão</p><h2 class="h3">A campanha chegou a veículos de destaque.</h2></div><ul class="press">{li}</ul></div></section>')
    if d.get("quote"):
        q, who, role = d["quote"]
        parts.append(f'<section class="section bg-white"><div class="wrap split"><div class="label"><p class="eyebrow">Bastidores</p></div><figure class="quote"><blockquote>“{escape(q)}”</blockquote><figcaption><strong>{escape(who)}</strong><br><span class="small muted">{escape(role)}</span></figcaption></figure></div></section>')
    body = f'''
<section class="wrap page-intro">
  <nav class="breadcrumb" aria-label="Você está em"><a href="/cases/">Cases</a> / <span aria-current="page">{escape(c["title"])}</span></nav>
  <div class="case-head">
    <div><p class="eyebrow">{escape(d.get("client_full", c["client"]))}</p><h1 class="display-l">{escape(c["title"])}</h1><p class="h3 muted">{escape(c["summary"])}</p></div>
    <div class="factsheet">{facts_html}</div>
  </div>
</section>
<div class="case-hero">{img(c["img"], f"Imagem principal do case {c['title']}", 1920, 1080, eager=True)}</div>
{"".join(parts)}
<section class="section bg-orange" aria-label="Próximo trabalho">
  <div class="wrap"><a class="next" href="/cases/{nxt["slug"]}/">
    <div><p class="eyebrow">Próximo trabalho</p><h2 class="display-l">{escape(nxt["title"])}</h2><p class="body-l measure">{escape(nxt["summary"])}</p><span class="btn btn-dark">Ver case{ARROW}</span></div>
    {img(nxt["img"], "", 960, 720)}
  </a></div>
</section>'''
    return page(c["title"], f'{c["client"]}: {c["summary"]}', f'/cases/{c["slug"]}/', body, active="Cases", og_image=f'/assets/img/cases/{c["img"]}')

# ---------------------------------------------------------------- sobre
def sobre():
    pillars = [
        ("Design", "Direção de arte que faz diferença: identidade da organização ou das campanhas, com soluções que geram engajamento.", ["Conceito criativo de campanhas", "Logo e identidade visual", "Branding", "Direção de arte", "Materiais impressos e digitais"]),
        ("Comunicação", "Planejamento, redação e redes para levar a causa mais longe e mobilizar quem pode apoiar.", ["Planejamento de comunicação", "Criação e gestão de campanhas", "Captação de recursos", "Gestão de redes sociais", "Diagnóstico de branding"]),
        ("Tecnologia", "Soluções digitais simples e humanizadas para os maiores desafios da organização.", ["Landing pages e sites", "Produtos digitais", "Sistemas integrados", "Mecanismos de doação"]),
    ]
    ph = "".join(f'<div class="pillar"><h3 class="h3">{t}</h3><p>{escape(d)}</p><ul>{"".join(f"<li>{escape(x)}</li>" for x in items)}</ul></div>' for t, d, items in pillars)
    body = f'''
<section class="wrap page-intro">
  <p class="eyebrow accent" style="margin-bottom:32px">Sobre a NOOZ</p>
  <h1 class="display-l" style="max-width:1180px">Um estúdio-autor para quem quer fazer o bem, <span class="accent">bem feito.</span></h1>
</section>
<section class="section bg-white"><div class="wrap split">
  <div class="label"><p class="eyebrow">Nossa história</p><h2 class="h3">Do terceiro setor ao estúdio-autor.</h2></div>
  <div class="stack-28">
    <p class="body-l">A NOOZ nasce de quase duas décadas de prática. Por quase oito anos, Leon conduziu o Instituto Máquina do Bem, startup de design e comunicação para o terceiro setor, até a diretoria executiva, com projetos para World Vision, Fundação Abrinq, Diaconia e ACNUR.</p>
    <p class="body-l">Depois vieram a liderança de branding na Printi e a estratégia de impacto na eduk. A NOOZ reúne esse repertório num só lugar: um estúdio para conduzir projetos de marca com propósito.</p>
    <p class="body-l">O que não mudou: existimos para fazer o bem funcionar. Nossa causa é amplificar a sua.</p>
  </div>
</div></section>
<section class="section bg-ink"><div class="wrap split">
  <div class="label"><p class="eyebrow">O que somos</p><h2 class="h3">Agência, consultoria ou estúdio?</h2></div>
  <div class="stack-28">
    <p class="h2">Pensamos como consultoria, criamos como agência e entregamos como estúdio.</p>
    <p class="body-l muted">Encaixar o trabalho em funções prontas ajuda a explicar, mas não dá conta do que fazemos. Cada projeto junta estratégia, criação e execução, com uma rede de especialistas montada para cada desafio. É o nós do nome.</p>
  </div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><div class="titles"><p class="eyebrow">Frentes de trabalho</p><h2 class="h2">Três frentes, um mesmo nó a desatar.</h2></div></div>
  <div class="pillars">{ph}</div>
</div></section>
<section class="section bg-white"><div class="wrap leader">
  <div class="photo"><img src="/assets/img/leon.jpg" width="1080" height="1368" loading="lazy" alt="Retrato de Thiago Leon Marti"></div>
  <div>
    <p class="eyebrow">Liderança</p>
    <div><h2 class="h2">Thiago Leon Marti</h2><p class="body-l accent" style="margin-top:8px">Fundador e Diretor Criativo</p></div>
    <p class="muted">Especialista em Design Estratégico e Inovação (IED-SP) e em Design e Comunicação Visual (Escola de Belas Artes de Budapeste). Top 4 mundial em Design Gráfico no WorldSkills, Japão, 2007. Co-autor do relatório global Marketing Shots, da HubSpot.</p>
    <ul class="tags"><li class="tag">Instituto Máquina do Bem</li><li class="tag">Printi</li><li class="tag">eduk</li></ul>
    <div class="btn-row">{btn("Ver cases", "/cases/", "dark")}{btn("Vamos conversar", "/#contato", "outline")}</div>
  </div>
</div></section>
{cta_band("Vamos desatar esse nó juntos?")}'''
    return page("Sobre", "A NOOZ é um estúdio-autor de marca e design em São Paulo, fundado por Thiago Leon Marti.", "/sobre/", body, active="Sobre")

def simple(title, heading, text, path, cta):
    body = f'<section class="wrap simple"><h1 class="display-l">{escape(heading)}</h1><p class="body-l measure muted">{escape(text)}</p>{cta}</section>'
    return page(title, text, path, body)

# ---------------------------------------------------------------- escrever
def write(rel, html):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")

write("index.html", home())
write("cases/index.html", cases_page())
for c in CASES:
    write(f"cases/{c['slug']}/index.html", case_page(c))
write("sobre/index.html", sobre())
write("obrigado/index.html", simple("Mensagem enviada", "Mensagem enviada.", "Recebemos seu contato e respondemos em até 2 dias úteis.", "/obrigado/", btn("Voltar para o início", "/", "dark")))
write("404.html", simple("Página não encontrada", "Essa página não existe.", "O endereço pode ter mudado. Veja os cases ou volte para o início.", "/404.html", btn("Ver cases", "/cases/", "dark")))
urls = ["/", "/cases/", "/sobre/"] + [f"/cases/{c['slug']}/" for c in CASES]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("CNAME", "nooz.design\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
write("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0B0B0B"/><path d="M16 22h32a10 10 0 0 1 0 20H16a10 10 0 0 1 0-20zm0 6a4 4 0 0 0 0 8h32a4 4 0 0 0 0-8z" fill="#FF4000"/></svg>\n')
print("ok:", len(urls) + 3, "páginas")
