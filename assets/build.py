"""Draw the profile images. Run: python assets/build.py

Every number here comes from the README or results file of the project it describes.
"""
import random
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    "light": dict(bg="#ffffff", panel="#f4f7f6", line="#d3dcd9", text="#12312b", soft="#52665f", main="#0b7a66",
                  pale="#b9d9d1", hot="#d9622b", heat=("#dcebe7", "#0b7a66"), on="#ffffff"),
    "dark": dict(bg="#0d1117", panel="#131b1d", line="#2c3a3b", text="#e8f1ee", soft="#9db0aa", main="#3fc1a5",
                 pale="#26564c", hot="#ff9563", heat=("#1c3531", "#3fc1a5"), on="#0d1117"),
}


def text(x, y, s, size=14, fill="", weight=400, anchor="start", extra=""):
    return f'<text {extra} x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>'


def circle(x, y, r, fill, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:g}" fill="{fill}" {extra}/>'


def rect(x, y, w, h, fill, r=3, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{fill}" {extra}/>'


def line(x1, y1, x2, y2, color, width=1, extra=""):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{color}" stroke-width="{width}" {extra}/>'


def svg(w, h, body, title, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" font-family="{FONT}">'
            f"<title>{escape(title)}</title><style>{style}</style>{''.join(body)}</svg>\n")


# Every animation repeats, because a visitor may scroll to a card after it has played.
# Visitors who ask for less motion get the "-still" copies, which show the finished state.
MOTION = """
@keyframes pop{0%{opacity:0;transform:scale(0)}4%{opacity:1;transform:scale(var(--o))}6%,94%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(0)}}
@keyframes grow{0%{transform:scaleX(0)}12%,94%{transform:scaleX(1)}100%{transform:scaleX(0)}}
@keyframes rise{0%{opacity:0;transform:translateY(9px)}6%,94%{opacity:1;transform:none}100%{opacity:0;transform:none}}
@keyframes fall{0%,4%{transform:translateY(var(--y))}16%,92%{transform:none}100%{transform:translateY(var(--y))}}
@keyframes draw{0%{stroke-dashoffset:1}14%,94%{stroke-dashoffset:0;opacity:1}99%{stroke-dashoffset:0;opacity:0}100%{stroke-dashoffset:1;opacity:0}}
@keyframes ring{0%{transform:scale(1);opacity:.9}70%,100%{transform:scale(var(--s,3.4));opacity:0}}
@keyframes flow{to{stroke-dashoffset:-16}}
.pop,.grow,.rise,.fall,.draw{animation:10s cubic-bezier(.2,.8,.3,1) infinite backwards}
.pop{animation-name:pop;--o:1.25;transform-box:fill-box;transform-origin:center}
.grow{animation-name:grow;transform-box:fill-box;transform-origin:left}
.rise{animation-name:rise}.fall{animation-name:fall}
.draw{animation-name:draw;stroke-dasharray:1}
.ring{animation:ring 2.2s ease-out infinite;transform-box:fill-box;transform-origin:center}
.flow{animation:flow 1.2s linear infinite}
"""
STILL = "*{animation:none!important}.ring,.only{display:none}"
CALM = "@media (prefers-reduced-motion:reduce){" + STILL + "}"


def go(name, delay=0.0, more=""):
    """Attributes that start the named animation after a delay in seconds."""
    return f'class="{name}" style="animation-delay:{delay:.2f}s;{more}"'


def mix(a, b, t):
    a, b = ([int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


WORDS = ["data pipelines.", "AI agents.", "machine learning.", "apps they can use."]


def header(c):
    """Scattered points settle into a grid, column by column: raw data becoming something usable."""
    rng = random.Random(7)
    w, h = 846, 274
    lead = "I help people make decisions with "
    out = [rect(0.5, 0.5, w - 1, h - 1, c["panel"], 14, f'stroke="{c["line"]}"'),
           text(40, 76, "Lusi Zhang", 54, c["text"], 700)]
    for i, word in enumerate(WORDS):  # an invisible copy of the lead keeps each word in place in any font
        out.append(f'<text x="41" y="114" font-size="23" class="word{" only" if i else ""}" style="animation-delay:{i * 3 - 12 if i else -12}s">'
                   f'<tspan fill-opacity="0">{lead}</tspan><tspan fill="{c["main"]}" font-weight="700">{word}</tspan></text>')
    out.append(text(41, 114, lead, 23, c["soft"]))
    columns, rows, step = 43, 5, 18
    star = (columns - 6, 2)
    for i in range(columns):
        for j in range(rows):
            x, y = 45 + i * step, 168 + j * step
            dx = min(max(rng.gauss(0, 95), 22 - x), w - 22 - x)
            dy = rng.uniform(146, 256) - y
            place = f"--x:{dx:.0f}px;--y:{dy:.0f}px;animation-delay:{i * 0.05 + rng.uniform(0, 0.35):.2f}s"
            if (i, j) == star:
                out.append(circle(x, y, 7, "none", f'stroke="{c["hot"]}" stroke-width="2" class="ring" style="--s:4"'))
                out.append(circle(x, y, 7, c["hot"]))
                continue
            far = ((i - star[0]) ** 2 + (j - star[1]) ** 2) ** 0.5
            color = mix(c["soft"], c["main"], min(1, 0.25 + i / columns))
            out.append(f'<g class="d" style="{place}">'
                       + circle(x, y, 3.9, color, f'class="p" style="animation-delay:{far * 0.07 - 4:.2f}s"') + "</g>")
    style = MOTION + """
@keyframes settle{0%{transform:translate(var(--x),var(--y));opacity:.35}22%,80%{transform:none;opacity:1}100%{transform:translate(var(--x),var(--y));opacity:.35}}
@keyframes beat{0%,12%,100%{transform:none}5%{transform:scale(1.75)}}
@keyframes word{0%{opacity:0;transform:translateY(12px)}3%,22%{opacity:1;transform:none}25%,100%{opacity:0;transform:translateY(-12px)}}
.d{animation:settle 13s cubic-bezier(.5,0,.2,1) infinite backwards}
.p{animation:beat 4s ease-out infinite;transform-box:fill-box;transform-origin:center}
.word{animation:word 12s ease-out infinite}
""" + CALM
    return svg(w, h, out, "Lusi Zhang. I help people make decisions with data pipelines, AI agents, machine learning and apps they can use.", style)


W, H = 412, 268


def card(c, name, lines, tools, picture):
    out = [rect(0.5, 0.5, W - 1, H - 1, c["bg"], 12, f'stroke="{c["line"]}"'),
           f'<path d="M1 124V12.5A11.5 11.5 0 0 1 12.5 1H{W - 12.5}A11.5 11.5 0 0 1 {W - 1} 12.5V124Z" fill="{c["panel"]}"/>']
    out += picture(c)
    out.append(text(20, 156, name, 18, c["text"], 700))
    out += [text(20, 180 + 20 * i, s, 13.5, c["soft"]) for i, s in enumerate(lines)]
    out.append(text(20, 248, tools, 12.5, c["main"], 600))
    return svg(W, H, out, f"{name}. {' '.join(lines)}", MOTION + CALM)


def wide(c, name, lines, tools, picture):
    """The first project, across the full width."""
    w, h = 828, 190
    out = [rect(0.5, 0.5, w - 1, h - 1, c["bg"], 12, f'stroke="{c["line"]}"'),
           f'<path d="M412 1V{h - 1}H12.5A11.5 11.5 0 0 1 1 {h - 12.5}V12.5A11.5 11.5 0 0 1 12.5 1Z" fill="{c["panel"]}"/>',
           '<g transform="translate(8 32)">', *picture(c), "</g>",
           text(440, 58, name, 22, c["text"], 700)]
    out += [text(440, 88 + 22 * i, s, 15, c["soft"]) for i, s in enumerate(lines)]
    out.append(text(440, 156, tools, 13.5, c["main"], 600))
    return svg(w, h + 7, out, f"{name}. {' '.join(lines)}", MOTION + CALM)  # the extra 7 px is the gap to the next row


def acme(c):
    """152 of 153 answers correct: 17 x 9 dots, one missed."""
    miss = (11, 5)
    at = lambda i, j: (26 + 11.4 * i, 19 + 10.9 * j)
    out = [circle(*at(i, j), 3.9, c["main"], go("pop", 0.07 * i + 0.04 * j)) for i in range(17) for j in range(9) if (i, j) != miss]
    out += [circle(*at(*miss), 3.4, "none", f'stroke="{c["hot"]}" stroke-width="2" class="ring"'),
            circle(*at(*miss), 3.4, "none", f'stroke="{c["hot"]}" stroke-width="2"')]
    return out + [text(236, 62, "152 of 153", 26, c["text"], 700, extra=go("rise", 1.5)),
                  text(236, 84, "test questions right", 13.5, c["soft"], extra=go("rise", 1.7))]


def citi(c):
    """Penalty units over the test period: 6,740 against 4,050."""
    full = 214
    return [text(20, 30, "Cost of wrong predictions", 13.5, c["soft"]),
            rect(20, 44, full, 24, c["pale"], extra=go("grow", 0.2)), text(30, 61, "Repeat last week", 13, c["text"], 600, extra=go("rise", 0.7)),
            rect(20, 76, full * 4050 / 6740, 24, c["main"], extra=go("grow", 1)), text(30, 93, "Model", 13, c["on"], 600, extra=go("rise", 1.4)),
            text(262, 80, "40%", 34, c["text"], 700, extra=go("pop", 2.1, "--o:1.1")), text(262, 100, "lower", 13.5, c["soft"], extra=go("rise", 2.4))]


def loans(c):
    """Loans are split by year; 2017 is the test set."""
    out = []
    for i, year in enumerate((2014, 2015, 2016, 2017)):
        test = year == 2017
        x, start = 20 + i * 94, i * 0.5 + (0.6 if test else 0)
        out += [rect(x, 26, 88, 40, c["main"] if test else c["pale"], 5, go("rise", start)),
                text(x + 44, 52, str(year), 17, c["on"] if test else c["text"], 700, "middle", go("rise", start + 0.15))]
    return out + [rect(20, 77, 270, 2, c["soft"], 1, go("grow", 0.2)), text(155, 98, "learn from the past", 13.5, c["soft"], 400, "middle", go("rise", 0.9)),
                  rect(302, 77, 88, 2, c["main"], 1, go("grow", 2.2)), text(390, 98, "test on 314,212", 13.5, c["text"], 600, "end", go("rise", 2.5))]


def trading(c):
    """Ending value against holding NVDA in the final run, on a log scale."""
    from math import log
    hold = [18.83, 391.61, 64.64, 289.56]
    agents = [("DDQN", c["main"], [50.16, 155.97, -10.65, 343.56]), ("PPO", c["hot"], [31.32, 283.86, 55.16, 233.23]),
              ("TD3", c["soft"], [19.21, 164.09, -24.59, 257.6])]
    y = lambda v: 50 - 58 * log(v)
    out = [line(20, 50, 318, 50, c["soft"], 1, 'stroke-dasharray="4 4" class="flow"'), text(326, 54, "just hold", 12.5, c["soft"])]
    for i, period in enumerate(("2018–19", "2020–21", "2022–23", "2024–25")):
        x = 56 + i * 74
        out.append(text(x, 116, period, 11.5, c["soft"], 400, "middle"))
        for k, (_, color, v) in enumerate(agents):  # each agent starts level with holding, then moves to its result
            end = y((1 + v[i] / 100) / (1 + hold[i] / 100))
            out.append(circle(x + (k - 1) * 14, end, 5, color, go("fall", i * 0.45 + k * 0.12, f"--y:{50 - end:.1f}px")))
    for k, (label, color, _) in enumerate(agents):
        out += [circle(331, 72 + k * 17, 4.5, color), text(341, 76 + k * 17, label, 12.5, c["text"])]
    return out


def bearing(c):
    """Macro F1 on the easier test and on an unseen fault size."""
    y = lambda v: 20 + (1 - v) * 215
    draw = lambda delay: 'pathLength="1" ' + go("draw", delay)
    out = [line(130, 14, 130, 102, c["line"]), line(290, 14, 290, 102, c["line"])]
    for after in (0.660, 0.666, 0.666):
        out += [line(130, y(1), 290, y(after), c["soft"], 2, draw(0.4)), circle(290, y(after), 4, c["soft"], go("pop", 1.4))]
    out += [circle(130, y(1), 4, c["soft"]), line(130, y(0.899), 290, y(0.967), c["main"], 3.5, draw(2)),
            circle(130, y(0.899), 5, c["main"]), circle(290, y(0.967), 5, c["main"], go("pop", 3))]
    return out + [text(120, y(1) + 5, "3 models 1.00", 12.5, c["soft"], 400, "end"),
                  text(120, y(0.899) + 5, "physics 0.90", 12.5, c["main"], 600, "end"),
                  text(300, y(0.967) + 5, "0.97", 15, c["main"], 700, extra=go("rise", 3.1)),
                  text(300, y(0.663) + 5, "0.66", 15, c["text"], 700, extra=go("rise", 1.5)),
                  text(130, 117, "easy test", 11.5, c["soft"], 400, "middle"), text(290, 117, "new fault size", 11.5, c["soft"], 400, "middle")]


CARDS = {
    "acme": ("Acme Sports Buy Planner", ["Plans factory orders and explains each one,", "with an AI agent. Team project."], "Python · FastAPI · React · OpenAI API", acme),
    "citi-bike": ("Citi Bike Demand Platform", ["Cleans 60 million rides and predicts demand", "every hour at the busiest station."], "Spark · Iceberg · Airflow · LightGBM · Docker", citi),
    "loans": ("Loan Default Prediction", ["Scores credit risk in a web app and through", "a tool AI assistants can call. Team project."], "Databricks · Delta Lake · XGBoost · MCP", loans),
    "trading": ("Deep RL for Stock Trading", ["Four agents built from scratch, and where they", "fail to beat holding the stock. Team project."], "PyTorch · Gymnasium · PPO · DDQN · TD3 · SAC", trading),
    "bearing": ("Bearing Fault Detection", ["Perfect scores can hide a weak model. A simple", "one based on physics held up on new damage."], "Signal processing · scikit-learn", bearing),
}

TOOLS = [("AI and ML", ["PyTorch", "LLM agents", "Evaluation", "MCP", "XGBoost", "LightGBM", "scikit-learn", "Optuna"]),
         ("Data", ["SQL", "Spark", "Databricks", "Delta Lake", "Iceberg", "Airflow", "PostgreSQL"]),
         ("Apps", ["Python", "FastAPI", "Streamlit", "Docker"])]


def slug(name):
    return name.lower().replace(" ", "-")


def chip(c, name, order):
    """Tool labels light up one after another."""
    w = round(len(name) * 7.4 + 26)
    style = (f"@keyframes lit{{0%,10%,100%{{stroke:{c['line']};fill:{c['panel']}}}4%{{stroke:{c['main']};fill:{c['pale']}}}}}"
             ".lit{animation:lit 8s ease-in-out infinite}" + CALM)
    return svg(w, 32, [rect(0.5, 0.5, w - 1, 31, c["panel"], 15.5, f'stroke="{c["line"]}" class="lit" style="animation-delay:{order * 0.3:.1f}s"'),
                       text(w / 2, 20.5, name, 13.5, c["text"], 500, "middle")], name, style)


def save(name, theme, image):
    (HERE / f"{name}-{theme}.svg").write_text(image)
    (HERE / f"{name}-still-{theme}.svg").write_text(image.replace("</style>", STILL + "</style>"))


(HERE / "tools").mkdir(exist_ok=True)
for theme, colors in THEMES.items():
    save("header", theme, header(colors))
    save("acme-wide", theme, wide(colors, *CARDS["acme"]))
    for key, details in CARDS.items():
        save(key, theme, card(colors, *details))
    for order, name in enumerate(n for _, names in TOOLS for n in names):
        (HERE / "tools" / f"{slug(name)}-{theme}.svg").write_text(chip(colors, name, order))
