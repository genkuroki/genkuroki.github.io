import html, os, re
from bs4 import BeautifulSoup, NavigableString, Tag

HTML_FILE = "2026-12-22g 5次方程式x^5-5tx+4t=0のガロア群・子供のデッサン・正二十面体・ロジャース＝ラマヌジャン連分数.html"
OUT_TEX = "quintic_galois_icosahedron_rr.tex"

UNICODE_MAP = {
    "ℤ": r"$\mathbb{Z}$", "ℂ": r"$\mathbb{C}$", "ℝ": r"$\mathbb{R}$",
    "ℚ": r"$\mathbb{Q}$", "ℍ": r"$\mathbb{H}$", "𝔽": r"$\mathbb{F}$",
    "ℙ": r"$\mathbb{P}$", "↦": r"$\mapsto$", "→": r"$\to$",
    "−": "-", "×": r"$\times$", "≈": r"$\approx$", "≠": r"$\neq$",
    "≤": r"$\le$", "≥": r"$\ge$", "∞": r"$\infty$", "≅": r"$\cong$",
    "²": r"$^2$", "³": r"$^3$", "⁴": r"$^4$", "⁵": r"$^5$",
    "₅": r"$_5$", "₄": r"$_4$", "₃": r"$_3$", "₂": r"$_2$",
    "₁": r"$_1$", "₀": r"$_0$", "·": r"$\cdot$",
    "①": "(1)", "②": "(2)", "③": "(3)", "④": "(4)",
}

def escape_tex_text(s: str) -> str:
    # 数式プレースホルダ保護
    placeholders = []
    def save_math(m):
        placeholders.append(m.group(0))
        return f"@@MATH{len(placeholders)-1}@@"

    s = re.sub(r"\$\$.*?\$\$", save_math, s, flags=re.S)
    s = re.sub(r"\\\[.*?\\\]", save_math, s, flags=re.S)
    s = re.sub(r"\$(?!\$).*?\$", save_math, s, flags=re.S)
    s = re.sub(r"\\\(.*?\\\)", save_math, s, flags=re.S)

    s = html.unescape(s)
    # テキスト部分の特殊文字エスケープ
    rep = [
        ("\\", r"\textbackslash{}"),
        ("{", r"\{"), ("}", r"\}"),
        ("%", r"\%"), ("#", r"\#"), ("&", r"\&"),
        ("_", r"\_"), ("^", r"\textasciicircum{}"),
        ("~", r"\textasciitilde{}"),
    ]
    for a, b in rep:
        s = s.replace(a, b)
    for ch, cmd in UNICODE_MAP.items():
        s = s.replace(ch, cmd)

    # 数式の書き戻し
    for i, m in enumerate(placeholders):
        s = s.replace(f"@@MATH{i}@@", m)
    return s

def find_image(key: str) -> str:
    for ext in (".png", ".jpg", ".jpeg"):
        p = os.path.join("images", key + ext)
        if os.path.exists(p):
            return p.replace("\\", "/")
    return f"images/{key}.png"

def node_to_tex(node) -> str:
    if isinstance(node, NavigableString):
        return escape_tex_text(str(node))
    if not isinstance(node, Tag):
        return ""
    name = node.name.lower()
    if name in ("script", "style", "button", "iframe"):
        return ""
    if "anchor-link" in (node.get("class") or []):
        return ""

    inner = "".join(node_to_tex(c) for c in node.children)

    # ltjsarticle 用に見出し階層を1段下げて調整
    if name == "h2":
        return f"\n\\subsection*{{{inner.strip()}}}\n"
    if name == "h3":
        return f"\n\\subsubsection*{{{inner.strip()}}}\n"
    if name == "h4":
        return f"\n\\paragraph*{{{inner.strip()}}}\n"
    if name == "p":
        return f"\n{inner.strip()}\n"
    if name == "strong":
        return f"\\textbf{{{inner}}}"
    if name == "em":
        return f"\\emph{{{inner}}}"
    if name == "code":
        return f"\\texttt{{{inner}}}"
    if name == "br":
        return r" \\ "
    if name == "hr":
        return "\n\\medskip\\hrule\\medskip\n"
    if name == "ul":
        return f"\n\\begin{{itemize}}\n{inner}\\end{{itemize}}\n"
    if name == "ol":
        return f"\n\\begin{{enumerate}}\n{inner}\\end{{enumerate}}\n"
    if name == "li":
        return f"  \\item {inner.strip()}\n"
    if name == "blockquote":
        return f"\n\\begin{{quote}}\n{inner.strip()}\n\\end{{quote}}\n"
    if name == "div" and "math-display" in (node.get("class") or []):
        raw = node.get_text().strip()
        if raw.startswith("$$") and raw.endswith("$$"):
            raw = raw[2:-2].strip()
        return f"\n\\[\n{raw}\n\\]\n"
    if name == "table":
        rows = node.find_all("tr")
        if not rows:
            return ""
        ncols = max(len(r.find_all(["th", "td"])) for r in rows)
        colspec = "|" + "|".join([f"p{{{0.92/ncols:.3f}\\linewidth}}"] * ncols) + "|"
        out = [f"\n\\begin{{longtable}}{{{colspec}}}\n\\hline"]
        for r in rows:
            cells = ["".join(node_to_tex(c) for c in td.children).strip() for td in r.find_all(["th", "td"])]
            cells += [""] * (ncols - len(cells))
            out.append(" & ".join(cells) + r" \\ \hline")
        out.append("\\end{longtable}\n")
        return "\n".join(out)
    return inner

with open(HTML_FILE, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), "html.parser")

preamble = r"""\documentclass[a4paper,10pt]{ltjsarticle}
\usepackage[margin=20mm]{geometry}
\usepackage{luatexja-fontspec}
\setmainjfont{HaranoAjiMincho-Regular}
\setsansjfont{HaranoAjiGothic-Regular}
\usepackage{amsmath,amssymb,mathtools}
\usepackage{graphicx}
\usepackage{float}
\usepackage{longtable,booktabs}
\usepackage[unicode=true,colorlinks=true,linkcolor=blue]{hyperref}

\title{5次方程式 $x^5-5tx+4t=0$ のガロア群・子供のデッサン・正二十面体・ロジャース＝ラマヌジャン連分数}
\author{}
\date{}

\begin{document}
\maketitle
\tableofcontents
"""

body_parts = []
for art in soup.find_all("article", class_="chapter"):
    ch_num = art.get("data-chapter", "")
    lbl_el = art.find(class_="ch-short-label")
    ch_title = lbl_el.get_text(strip=True) if lbl_el else f"Chapter {ch_num}"
    # ltjsarticle では \chapter ではなく \section を使用
    body_parts.append(f"\n\\section{{{escape_tex_text(ch_title)}}}\n")

    q_body = art.find(class_="question-body")
    if q_body:
        body_parts.append(f"\n\\begin{{quote}}\n\\textbf{{Q{ch_num}:}} {node_to_tex(q_body)}\n\\end{{quote}}\n")

    a_body = art.find(class_="answer-body")
    if a_body:
        body_parts.append(f"\n\\textbf{{A{ch_num}}}\n" + node_to_tex(a_body))

    viz = art.find("section", class_="viz-card")
    if viz:
        w = viz.get("data-widget", "")
        vtitle = viz.find(class_="viz-title")
        cap = vtitle.get_text(strip=True) if vtitle else f"V{w}"
        img_path = find_image(f"V{w}")
        body_parts.append(rf"""
\begin{{figure}}[H]
  \centering
  \includegraphics[width=\linewidth,height=0.78\textheight,keepaspectratio]{{{img_path}}}
  \caption{{V{w}: {escape_tex_text(cap)}}}
\end{{figure}}
""")

with open(OUT_TEX, "w", encoding="utf-8") as f:
    f.write(preamble + "\n".join(body_parts) + "\n\\end{document}\n")
print(f"Generated {OUT_TEX}")