# Gera as duas landing pages (GitHub Pages, pasta docs/). Nunca copiar os PDFs pagos para ca.
import json, pathlib, shutil, html, pymupdf
from PIL import Image
AQUI = pathlib.Path(__file__).resolve().parent
OUT = AQUI / "docs"; AS = OUT / "assets"
ORIG = pathlib.Path("C:/Users/Pedro/PHB-Operations/projects/neura-society/landing-pages/public/assets")
UP = pathlib.Path("C:/Users/Pedro/NeuraStudio/.playwright-mcp/up")
BASE = "https://thundergog0101.github.io/neurafit-guias"
PIXEL = "2801237946945844"
SUP = "p56507436@gmail.com"
e = html.escape

P = {
 "natal-fit": dict(nome="NeuraFit Natal Fit — 25 Receitas Festivas", curto="Natal Fit", id="neurafit-natalfit",
  checkout="https://pay.cakto.com.br/cjseewd_1411721", img="natal_a", pdf="NeuraFit_Natal_Fit_25_Receitas.pdf", amostras=(6, 14),
  cor="--main:#8E1522;--acc:#F0D9A0;--dark:#1F4D33", eyebrow="Edição de fim de ano",
  h1="25 receitas festivas para montar a sua mesa de Natal",
  sub="Entradas, acompanhamentos, pratos principais e sobremesas caseiras, com ingredientes, rendimento e preparo. Em PDF.",
  conteudo=[("Entradas e saladas", "Receitas 1 a 5"), ("Acompanhamentos", "Receitas 6 a 11"), ("Pratos principais", "Receitas 12 a 16, com opção vegetariana"),
            ("Petisco e sobremesas", "Receitas 17 a 25"), ("Bônus: cardápio flexível de 7 dias", "Inspiração para refeições variadas"), ("Lista de compras e conservação", "Para organizar as compras")],
  para="Quem vai cozinhar nas festas de fim de ano e quer ideias variadas, com o passo a passo organizado.",
  nao="Não é dieta, prescrição nutricional nem promessa de resultado. Quem tem alergia, intolerância ou condição de saúde deve conferir os ingredientes e buscar orientação profissional.",
  faq=[("É um livro impresso?", "Não. É um arquivo digital em PDF, com 14 páginas."), ("É um plano para emagrecer?", "Não. É uma coleção de receitas festivas. O cardápio de 7 dias é um modelo flexível de inspiração, não um plano alimentar individual.")]),
 "pilates-21-dias": dict(nome="NeuraFit Pilates em Casa — Guia de 21 Dias", curto="Pilates em Casa 21 Dias", id="neurafit-pilates21",
  checkout="https://pay.cakto.com.br/x3zts8r_1411724", img="pilates_b", pdf="NeuraFit_Pilates_em_Casa_21_Dias.pdf", amostras=(5, 9),
  cor="--main:#9E4A4E;--acc:#F3D8D3;--dark:#4F2A20", eyebrow="Guia introdutório para iniciantes",
  h1="Pilates em casa: um guia de 21 dias para começar com calma",
  sub="Movimentos suaves ilustrados, sessões de cerca de 10 minutos e calendário com dias de pausa. Em PDF, para adultos iniciantes.",
  conteudo=[("Antes de começar", "Cuidados e como regular o esforço"), ("Os movimentos ilustrados", "Passo a passo com adaptações"),
            ("Calendário de 21 dias", "Dias de prática leve e de recuperação"), ("Sessões guiadas", "Sessões curtas A e B"), ("Registro pessoal", "Espaço para anotar como foi")],
  para="Adultos iniciantes que querem conhecer movimentos suaves inspirados no Pilates, no próprio ritmo e sem equipamentos especiais.",
  nao="Não substitui avaliação ou acompanhamento individual e não promete mudanças no corpo. Consulte um profissional de saúde e de educação física antes de começar e pare se sentir dor.",
  faq=[("São aulas em vídeo?", "Não. É um guia em PDF, com 12 páginas e ilustrações esquemáticas."), ("Preciso de aparelho?", "Não. Uma superfície confortável e, em alguns movimentos, uma cadeira firme.")]),
}

JS = (ORIG / "site.js").read_text(encoding="utf-8").replace("""document.querySelectorAll('a[href^="/"]')""", "document.querySelectorAll('a[data-int]')")
CSS = (ORIG / "estilo.css").read_text(encoding="utf-8").replace("url(/assets/fontes/", "url(fontes/") + "\n.visual img.arte{border-radius:20px;width:100%;max-width:460px;margin:0 auto}\n"

def pagina(slug, titulo, desc, corpo, raiz, cfg, estilo="", og="", barra=""):
    consent = ('<div class="ck" hidden>Usamos cookies de medição para entender o desempenho das páginas e dos anúncios. '
               f'Não enviamos dados de saúde ou corporais. <a data-int href="{raiz}privacidade/">Saiba mais</a><br>'
               '<button value="1">Aceitar</button><button value="0">Recusar</button></div>')
    st = f' style="{estilo}"' if estilo else ""
    doc = f"""<!doctype html><html lang="pt-BR"{st}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(titulo)}</title><meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">{og}<link rel="canonical" href="{BASE}/{slug}">
<link rel="icon" href="{raiz}favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{raiz}assets/estilo.css"></head><body>
<header class="topo"><div class="w"><a class="marca" data-int href="{raiz}"><i></i>NeuraFit</a><nav><a data-int href="{raiz}">Produtos</a><a data-int href="{raiz}ajuda/">Ajuda</a></nav></div></header>
<main>{corpo}</main>
<footer><div class="w"><p><b>NeuraFit</b> · uma marca PHB Group. Suporte: <a href="mailto:{SUP}">{SUP}</a></p>
<a data-int href="{raiz}termos/">Termos de uso</a><a data-int href="{raiz}privacidade/">Privacidade</a><a data-int href="{raiz}reembolso/">Reembolso</a><a data-int href="{raiz}ajuda/">Ajuda e suporte</a>
<p>Conteúdo educativo; não substitui orientação médica, nutricional ou de profissional de educação física. Imagens ilustrativas, criadas com inteligência artificial.</p></div></footer>
{barra}{consent}<script>window.NF={json.dumps(cfg, ensure_ascii=False)}</script><script src="{raiz}assets/site.js" defer></script></body></html>"""
    d = OUT / slug; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(doc, encoding="utf-8")

AS.mkdir(parents=True, exist_ok=True)
shutil.copytree(ORIG / "fontes", AS / "fontes", dirs_exist_ok=True)
(AS / "estilo.css").write_text(CSS, encoding="utf-8")
(AS / "site.js").write_text(JS, encoding="utf-8")
base_cfg = {"pixel": PIXEL, "icNaCakto": True}
cards = ""
for slug, p in P.items():
    d = AS / slug; d.mkdir(exist_ok=True)
    im = Image.open(UP / f"{p['img']}.jpg").convert("RGB")
    im.save(d / "arte.webp", quality=80)
    im.resize((640, 853)).save(d / "arte-s.webp", quality=76)
    im.save(d / "og.jpg", quality=82)
    pdf = pymupdf.open(UP / p["pdf"])
    for i, pg in enumerate(p["amostras"], 1):
        pix = pdf[pg - 1].get_pixmap(dpi=68)
        Image.frombytes("RGB", (pix.width, pix.height), pix.samples).save(d / f"amostra{i}.webp", quality=75)
    a = f"../assets/{slug}"
    btn = lambda t: f'<a class="btn" data-buy href="{p["checkout"]}" rel="noopener">{t}</a>'
    mods = "".join(f"<li><div><b>{e(t)}</b><span>{e(x)}</span></div></li>" for t, x in p["conteudo"])
    faq = p["faq"] + [("Como recebo o acesso?", "Depois que o pagamento é confirmado, a Cakto envia o acesso para o e-mail usado na compra. Você entra na área de membros e baixa o PDF."),
                      ("Posso pedir reembolso?", "Sim. Você tem 7 dias corridos após a compra.")]
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(r)}</p></details>" for q, r in faq)
    corpo = f"""<div class="hero"><div class="w"><div><span class="eyebrow">{e(p['eyebrow'])}</span><h1>{e(p['h1'])}</h1><p class="sub">{e(p['sub'])}</p>
{btn("Quero o meu por R$ 9,90")}<p class="nota">Pagamento único pela Cakto · Pix ou cartão · 7 dias para pedir reembolso</p></div>
<div class="visual"><img class="arte" src="{a}/arte.webp" srcset="{a}/arte-s.webp 640w, {a}/arte.webp 1080w" sizes="(min-width:860px) 460px, 100vw" alt="{e(p['curto'])}: imagem ilustrativa" width="1080" height="1440" fetchpriority="high"></div></div></div>
<section><div class="w"><h2>O que você recebe</h2><ul class="modulos">{mods}</ul></div></section>
<section><div class="w"><h2>Veja por dentro</h2><div class="amostras"><img src="{a}/amostra1.webp" alt="Página de amostra do guia" loading="lazy" width="560" height="792"><img src="{a}/amostra2.webp" alt="Outra página de amostra do guia" loading="lazy" width="560" height="792"></div></div></section>
<section><div class="w duas"><div class="card"><h3>É para você?</h3><p>{e(p['para'])}</p></div><div class="card"><h3>Importante saber</h3><p>{e(p['nao'])}</p></div></div></section>
<section class="escuro" id="preco"><div class="w"><div class="preco"><h2>{e(p['nome'])}</h2><div class="valor">R$ 9,90</div><p>Pagamento único. No checkout podem aparecer ofertas adicionais opcionais; só são cobradas se você marcar. O checkout pode incluir uma taxa de serviço; o total aparece antes de você confirmar.</p>{btn("Ir para o pagamento seguro")}</div></div></section>
<section><div class="w prosa"><h2>Perguntas frequentes</h2>{faq}</div></section>"""
    cfg = dict(base_cfg, slug=slug, produto=p["id"], nome=p["nome"], valor=9.9)
    pagina(f"{slug}/", f"{p['curto']} | NeuraFit", p["sub"], corpo, "../", cfg, p["cor"],
           f'<meta property="og:image" content="{BASE}/assets/{slug}/og.jpg">', f'<div class="barra"><b>R$ 9,90</b>{btn("Comprar agora")}</div>')
    cards += f'<a class="card" data-int style="text-decoration:none" href="{slug}/"><img src="assets/{slug}/arte-s.webp" alt="" loading="lazy" width="640" height="853" style="border-radius:10px;margin-bottom:16px"><h3>{e(p["curto"])}</h3><p>{e(p["eyebrow"])} · R$ 9,90</p></a>'

pagina("", "NeuraFit | Guias digitais", "Receitas festivas e Pilates em casa em guias digitais.",
       f'<section><div class="w"><h1>Guias digitais NeuraFit</h1><div class="grid">{cards}</div></div></section>', "", base_cfg)
mail = f'<a href="mailto:{SUP}">{SUP}</a>'
inst = {
 "termos": ("Termos de uso", f"<p>Ao comprar ou acessar os produtos NeuraFit, você concorda com estes termos.</p><h3>Produtos</h3><p>Conteúdos digitais educativos em PDF, entregues pela plataforma Cakto, com acesso individual e intransferível.</p><h3>Uso</h3><p>Uso pessoal. Não é permitido copiar, revender ou compartilhar o conteúdo ou o acesso.</p><h3>Saúde e resultados</h3><p>O conteúdo não substitui orientação médica, nutricional ou de profissional de educação física. Não garantimos resultados.</p><h3>Pagamento e entrega</h3><p>Pagamentos processados pela Cakto. O acesso é liberado após a confirmação do pagamento.</p><h3>Reembolso</h3><p>Conforme a <a data-int href='../reembolso/'>política de reembolso</a>.</p><h3>Contato</h3><p>{mail}</p>"),
 "privacidade": ("Política de privacidade", f"<p>Tratamos dados pessoais conforme a Lei Geral de Proteção de Dados (Lei 13.709/2018).</p><h3>Dados de compra</h3><p>Nome, e-mail e dados de pagamento são coletados e tratados pela Cakto para processar o pedido e liberar o acesso. Estas páginas não têm formulários nem coletam dados de saúde ou corporais.</p><h3>Cookies e anúncios</h3><p>Nestas páginas, usamos o Meta Pixel para medir visitas e cliques somente se você aceitar. A página de pagamento pertence à Cakto e também usa o Meta Pixel para registrar o início do checkout e a compra, independentemente da escolha feita aqui. Recusar não impede a navegação nem a compra. Parâmetros de campanha (UTM) são guardados apenas durante a sua visita e repassados ao checkout.</p><h3>Hospedagem</h3><p>O provedor de hospedagem pode registrar dados técnicos de acesso, como endereço IP, por segurança.</p><h3>Seus direitos</h3><p>Para pedir acesso, correção ou exclusão de dados, escreva para {mail}.</p>"),
 "reembolso": ("Política de reembolso", f"<p>Você pode desistir da compra em até <strong>7 dias corridos</strong>, sem precisar justificar (art. 49 do Código de Defesa do Consumidor).</p><h3>Como pedir</h3><p>Escreva para {mail} informando o e-mail usado na compra, ou solicite pela própria Cakto. A devolução segue o meio de pagamento utilizado e seus prazos.</p>"),
 "ajuda": ("Ajuda e suporte", f"<h3>Como acesso o que comprei?</h3><p>Após a aprovação do pagamento, a Cakto envia o acesso para o seu e-mail. Confira também as pastas de spam e promoções.</p><h3>Paguei no Pix e não recebi</h3><p>Confira a caixa de spam. Se o acesso não chegar em até 30 minutos, fale com o suporte.</p><h3>Fale com a gente</h3><p>E-mail: {mail}</p>"),
}
for slug, (t, c) in inst.items():
    pagina(f"{slug}/", f"{t} | NeuraFit", t, f'<section><div class="w prosa"><h1>{t}</h1>{c}</div></section>', "../", base_cfg)
(OUT / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><circle cx="16" cy="16" r="15" fill="#0F4D33"/><circle cx="16" cy="16" r="6" fill="#C7E96B"/></svg>', encoding="utf-8")
(OUT / ".nojekyll").write_text("")
print("ok")
