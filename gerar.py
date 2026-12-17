# Gera as imagens (SVG) do README de perfil do GitHub.
# Edite o bloco CONFIG e rode:  python3 gerar.py
import os
from xml.sax.saxutils import escape as esc

CONFIG = {
    "user": "lucas",
    "nome": "Lucas Shinozaki",
    "subtitulo": "ANÁLISE & ENGENHARIA DE DADOS  ·  PYTHON  ·  SQL",
    "digitando": "construindo pipelines de dados",
    "tags": "PYTHON · PANDAS · SQL · ETL · DATA VIZ",
    "codigo": [  # (chave, valor) do card de código no banner
        ("local", '"Brasil"'),
        ("foco", '["dados", "python", "etl"]'),
        ("stack", '["pandas", "sql", "jupyter"]'),
        ("projeto", '"pipeline medalhão"'),
        ("status", '"aberto a oportunidades"'),
    ],
    "bio": [
        "Estudante de dados apaixonado por transformar dados brutos em",
        "informação útil: da ingestão e limpeza até a análise e a",
        "visualização que ajuda alguém a tomar uma decisão.",
    ],
    "linhas": [  # (rótulo, cor, texto)
        ("AGORA", "#22d3ee", "Estudando análise e engenharia de dados com Python"),
        ("CONSTRUINDO", "#4ade80", "Pipeline com arquitetura Medalhão (Bronze → Prata → Ouro)"),
        ("ANALISANDO", "#a78bfa", "Catálogo da Netflix com Pandas e visualização de dados"),
        ("APRENDENDO", "#f472b6", "SQL avançado, orquestração de pipelines e cloud"),
        ("IDIOMAS", "#fb923c", "Português nativo"),
    ],
    "projetos": [
        {
            "arquivo": "proj-pipeline", "rotulo": "ENGENHARIA DE DADOS · ETL",
            "titulo": "Pipeline Medalhão", "cor": "#22d3ee", "tint": "#0b2530",
            "desc": ["Pipeline de dados em camadas Bronze, Prata e",
                     "Ouro: ingestão do dado bruto, limpeza e",
                     "tabelas prontas para análise."],
            "chips": ["Python", "ETL", "Medallion"],
        },
        {
            "arquivo": "proj-netflix", "rotulo": "ANÁLISE DE DADOS · VIZ",
            "titulo": "Netflix Data Analysis", "cor": "#f472b6", "tint": "#2a0f22",
            "desc": ["Análise exploratória do catálogo da Netflix:",
                     "gêneros, países, lançamentos por ano e",
                     "tendências, com gráficos em Python."],
            "chips": ["Python", "Pandas", "Jupyter"],
        },
    ],
    "stack": [
        ("LINGUAGENS", "#22d3ee", ["Python", "SQL"]),
        ("DADOS & ANÁLISE", "#4ade80", ["Pandas", "NumPy", "Matplotlib", "Seaborn", "Jupyter"]),
        ("ENGENHARIA DE DADOS", "#a78bfa", ["ETL", "Arquitetura Medalhão", "Parquet", "CSV"]),
        ("FERRAMENTAS", "#fb923c", ["Git", "GitHub", "VS Code"]),
    ],
    "contato": "Aberto a estágios, projetos e boas conversas sobre dados.",
}

MONO = "'JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"
SANS = "'Segoe UI',Inter,-apple-system,Helvetica,Arial,sans-serif"
W = 840
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)


def save(nome, h, corpo, defs=""):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xml:space="preserve" width="{W}" height="{h}" '
           f'viewBox="0 0 {W} {h}"><defs>{defs}</defs>{corpo}</svg>')
    with open(os.path.join(OUT, nome + ".svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def card(h, w=W, x=0, fill="#0d1117", stroke="#21262d"):
    return f'<rect x="{x+1}" y="1" width="{w-2}" height="{h-2}" rx="12" fill="{fill}" stroke="{stroke}"/>'


# ---------- banner ----------
def header():
    c = CONFIG
    h = 250
    defs = """
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0f1a"/><stop offset="1" stop-color="#140e2b"/></linearGradient>
<linearGradient id="nm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e9d5ff"/><stop offset=".55" stop-color="#a78bfa"/><stop offset="1" stop-color="#22d3ee"/></linearGradient>
<filter id="blur"><feGaussianBlur stdDeviation="40"/></filter>
<clipPath id="cl"><rect x="0" y="0" width="840" height="250" rx="14"/></clipPath>
<clipPath id="type"><rect x="48" y="155" height="26" width="0">
 <animate attributeName="width" values="0;290;290;0" keyTimes="0;.45;.85;1" dur="6s" repeatCount="indefinite"/></rect></clipPath>"""
    linhas = []
    y = 92
    for k, v in c["codigo"]:
        linhas.append(f'<text x="530" y="{y}" font-family="{MONO}" font-size="11.5">'
                      f'<tspan fill="#9ca3af">  </tspan><tspan fill="#f9a8d4">"{esc(k)}"</tspan>'
                      f'<tspan fill="#9ca3af">: </tspan><tspan fill="#a5f3fc">{esc(v)}</tspan>'
                      f'<tspan fill="#9ca3af">,</tspan></text>')
        y += 19
    corpo = f"""
<g clip-path="url(#cl)">
<rect width="840" height="250" fill="url(#bg)"/>
<circle cx="120" cy="40" r="110" fill="#7c3aed" opacity=".28" filter="url(#blur)"/>
<circle cx="700" cy="230" r="120" fill="#0891b2" opacity=".18" filter="url(#blur)"/>
</g>
<rect x="1" y="1" width="838" height="248" rx="14" fill="none" stroke="#2a2342"/>
<text x="36" y="40" font-family="{MONO}" font-size="11" fill="#6b7280">lucashinozaki22 / README.md</text>
<text x="34" y="112" font-family="{SANS}" font-size="46" font-weight="800" fill="url(#nm)">{esc(c['nome'])}</text>
<text x="36" y="140" font-family="{MONO}" font-size="11" letter-spacing="2" fill="#a78bfa">{esc(c['subtitulo'])}</text>
<text x="36" y="173" font-family="{MONO}" font-size="14" fill="#22d3ee" font-weight="700">›</text>
<g clip-path="url(#type)"><text x="52" y="173" font-family="{MONO}" font-size="14" fill="#e5e7eb">{esc(c['digitando'])}</text></g>
<rect x="56" y="161" width="8" height="15" fill="#a78bfa"><animate attributeName="x" values="56;346;346;56" keyTimes="0;.45;.85;1" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
<text x="36" y="214" font-family="{MONO}" font-size="10" letter-spacing="2" fill="#4b5563">{esc(c['tags'])}</text>
<rect x="508" y="28" width="306" height="196" rx="10" fill="#0d1117" fill-opacity=".92" stroke="#30363d"/>
<circle cx="526" cy="46" r="5" fill="#ff5f57"/><circle cx="543" cy="46" r="5" fill="#febc2e"/><circle cx="560" cy="46" r="5" fill="#28c840"/>
<text x="796" y="50" text-anchor="end" font-family="{MONO}" font-size="10" fill="#6b7280">{esc(CONFIG['user'])}.py</text>
<line x1="508" y1="60" x2="814" y2="60" stroke="#21262d"/>
<text x="524" y="76" font-family="{MONO}" font-size="11.5"><tspan fill="#c4b5fd">{esc(CONFIG['user'])}</tspan><tspan fill="#9ca3af"> = {{</tspan></text>
{''.join(linhas)}
<text x="524" y="{y}" font-family="{MONO}" font-size="11.5" fill="#9ca3af">}}</text>
"""
    save("header", h, corpo, defs)


# ---------- cabeçalhos de seção ----------
def secao(n, cmd, rotulo):
    h = 46
    u = CONFIG["user"]
    prompt = f"{n:02d}  {u}@github:~$ {cmd}"
    cx = 22 + len(prompt) * 7.6 + 6
    corpo = f"""
<rect x="0" y="12" width="3" height="22" rx="1.5" fill="#a78bfa"/>
<text x="16" y="28" font-family="{MONO}" font-size="13"><tspan fill="#4b5563">{n:02d}  </tspan><tspan fill="#4ade80" font-weight="700">{esc(u)}@github</tspan><tspan fill="#9ca3af">:~$ </tspan><tspan fill="#f3f4f6" font-weight="700">{esc(cmd)}</tspan></text>
<rect x="{cx:.0f}" y="16" width="8" height="15" fill="#a78bfa"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
<text x="836" y="28" text-anchor="end" font-family="{MONO}" font-size="10" letter-spacing="3" fill="#4b5563">{esc(rotulo)}</text>
"""
    save(f"sec-{n:02d}", h, corpo)


# ---------- whoami ----------
def whoami():
    c = CONFIG
    y0 = 44
    bio = "".join(f'<text x="32" y="{y0 + i*22}" font-family="{SANS}" font-size="14.5" fill="#d1d5db">{esc(t)}</text>'
                  for i, t in enumerate(c["bio"]))
    yb = y0 + len(c["bio"]) * 22 - 4
    linhas = ""
    y = yb + 34
    for rot, cor, txt in c["linhas"]:
        linhas += (f'<path d="M36 {y-8} l4 4 l-4 4 l-4 -4z" fill="{cor}"/>'
                   f'<text x="50" y="{y}" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="2" fill="{cor}">{esc(rot)}</text>'
                   f'<text x="200" y="{y}" font-family="{SANS}" font-size="13.5" fill="#cbd5e1">{esc(txt)}</text>')
        y += 25
    h = y + 6
    corpo = card(h) + bio + f'<rect x="32" y="{yb}" width="36" height="3" rx="1.5" fill="#a78bfa"/>' + linhas
    save("whoami", h, corpo)


# ---------- cards de projeto ----------
def projetos():
    for p in CONFIG["projetos"]:
        w, h = 412, 200
        cor = p["cor"]
        defs = (f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["tint"]}"/>'
                f'<stop offset="1" stop-color="#0d1117"/></linearGradient>')
        desc = "".join(f'<text x="24" y="{102 + i*19}" font-family="{SANS}" font-size="13" fill="#9ca3af">{esc(t)}</text>'
                       for i, t in enumerate(p["desc"]))
        chips, x = "", 24
        for ch in p["chips"]:
            cw = len(ch) * 6.6 + 20
            chips += (f'<rect x="{x}" y="166" width="{cw:.0f}" height="20" rx="10" fill="{cor}" fill-opacity=".08" stroke="{cor}" stroke-opacity=".5"/>'
                      f'<text x="{x + cw/2:.0f}" y="180" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{cor}">{esc(ch)}</text>')
            x += cw + 8
        corpo = f"""
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="url(#g)" stroke="#21262d"/>
<rect x="1" y="1" width="{w-2}" height="3" rx="1.5" fill="{cor}"/>
<text x="24" y="38" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="2" fill="{cor}">{esc(p['rotulo'])}</text>
<rect x="{w-92}" y="24" width="70" height="20" rx="10" fill="#4ade80" fill-opacity=".1" stroke="#4ade80" stroke-opacity=".5"/>
<circle cx="{w-80}" cy="34" r="3" fill="#4ade80"/>
<text x="{w-50}" y="38" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#4ade80">PÚBLICO</text>
<text x="24" y="72" font-family="{SANS}" font-size="22" font-weight="800" fill="#f9fafb">{esc(p['titulo'])}</text>
{desc}{chips}"""
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xml:space="preserve" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
               f'<defs>{defs}</defs>{corpo}</svg>')
        with open(os.path.join(OUT, p["arquivo"] + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg)


# ---------- stack ----------
def stack():
    corpo, y = "", 38
    for rot, cor, itens in CONFIG["stack"]:
        corpo += (f'<path d="M30 {y-8} l4 4 l-4 4 l-4 -4z" fill="{cor}"/>'
                  f'<text x="44" y="{y}" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="2" fill="#e5e7eb">{esc(rot)}</text>')
        x = 26
        for it in itens:
            cw = len(it) * 6.6 + 22
            corpo += (f'<rect x="{x:.0f}" y="{y+10}" width="{cw:.0f}" height="22" rx="6" fill="#161b22" stroke="#30363d"/>'
                      f'<text x="{x + cw/2:.0f}" y="{y+25}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{cor}">{esc(it)}</text>')
            x += cw + 8
        y += 60
    h = y - 14
    save("stack", h, card(h) + corpo)


# ---------- contato ----------
def contato():
    h = 70
    corpo = (card(h) +
             f'<text x="420" y="42" text-anchor="middle" font-family="{SANS}" font-size="15" font-style="italic" fill="#d1d5db">{esc(CONFIG["contato"])}</text>')
    save("contato", h, corpo)


header()
secao(1, "whoami", "SOBRE")
secao(2, "ls projetos/ --destaque", "PROJETOS")
secao(3, "cat stack.json", "TECNOLOGIAS")
secao(4, "git log --stat --all", "ATIVIDADE")
secao(5, "./contato.sh", "CONTATO")
whoami()
projetos()
stack()
contato()
print("ok:", sorted(os.listdir(OUT)))
