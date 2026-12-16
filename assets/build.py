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


def text(x, y, s, size=14, fill="", weight=400, anchor="start"):
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>'


def circle(x, y, r, fill, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:g}" fill="{fill}" {extra}/>'


def rect(x, y, w, h, fill, r=3, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{fill}" {extra}/>'


def line(x1, y1, x2, y2, color, width=1, extra=""):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{color}" stroke-width="{width}" {extra}/>'


def svg(w, h, body, title, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" font-family="{FONT}">'
            f"<title>{escape(title)}</title><style>{style}</style>{''.join(body)}</svg>\n")


def mix(a, b, t):
    a, b = ([int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def header(c):
    """Scattered points that settle into a grid: raw data becoming something usable."""
    rng = random.Random(7)
    w, h = 846, 274
    out = [rect(0.5, 0.5, w - 1, h - 1, c["panel"], 14, f'stroke="{c["line"]}"')]
    out += [text(40, 76, "Lusi Zhang", 54, c["text"], 700),
            text(41, 114, "I build data and AI systems that help people make decisions.", 23, c["soft"])]
    columns, rows, step = 43, 5, 18
    for i in range(columns):
        t = i / (columns - 1)
        mess = max(0.0, 1 - t / 0.72) ** 1.3
        for j in range(rows):
            x = 45 + i * step + rng.uniform(-16, 16) * mess
            y = 172 + j * step + rng.uniform(-24, 18) * mess
            color = mix(c["soft"], c["main"], min(1, t / 0.72))
            if mess > 0.02:
                dx, dy = rng.uniform(-9, 9) * mess, rng.uniform(-9, 9) * mess
                move = f'style="--x:{dx:.1f}px;--y:{dy:.1f}px;animation-delay:-{rng.uniform(0, 7):.1f}s" class="d"'
            else:
                move = ""
            if (i, j) == (columns - 5, 2):
                out.append(circle(x, y, 7, c["hot"]))
                continue
            out.append(circle(x, y, 2.6 + 1.6 * t, color, f'opacity="{0.45 + 0.55 * t:.2f}" {move}'))
    style = ("@keyframes m{from{transform:translate(0,0)}to{transform:translate(var(--x),var(--y))}}"
             ".d{animation:m 7s ease-in-out infinite alternate}"
             "@media (prefers-reduced-motion:reduce){.d{animation:none}}")
    return svg(w, h, out, "Lusi Zhang. I build data and AI systems that help people make decisions.", style)


W, H = 412, 268


def card(c, name, lines, tools, picture):
    out = [rect(0.5, 0.5, W - 1, H - 1, c["bg"], 12, f'stroke="{c["line"]}"'),
           f'<path d="M1 124V12.5A11.5 11.5 0 0 1 12.5 1H{W - 12.5}A11.5 11.5 0 0 1 {W - 1} 12.5V124Z" fill="{c["panel"]}"/>']
    out += picture(c)
    out.append(text(20, 156, name, 18, c["text"], 700))
    out += [text(20, 180 + 20 * i, s, 13.5, c["soft"]) for i, s in enumerate(lines)]
    out.append(text(20, 248, tools, 12.5, c["main"], 600))
    return svg(W, H, out, f"{name}. {' '.join(lines)}")


def acme(c):
    """152 of 153 answers correct: 17 x 9 dots, one missed."""
    dots = [circle(26 + 11.4 * i, 19 + 10.9 * j, 3.9, c["main"]) for i in range(17) for j in range(9) if (i, j) != (11, 5)]
    dots.append(circle(26 + 11.4 * 11, 19 + 10.9 * 5, 3.4, "none", f'stroke="{c["hot"]}" stroke-width="2"'))
    return dots + [text(236, 62, "152 of 153", 26, c["text"], 700), text(236, 84, "test questions right", 13.5, c["soft"])]


def citi(c):
    """Penalty units over the test period: 6,740 against 4,050."""
    full = 214
    return [text(20, 30, "Cost of wrong predictions", 13.5, c["soft"]),
            rect(20, 44, full, 24, c["pale"]), text(30, 61, "Repeat last week", 13, c["text"], 600),
            rect(20, 76, full * 4050 / 6740, 24, c["main"]), text(30, 93, "Model", 13, c["on"], 600),
            text(262, 80, "40%", 34, c["text"], 700), text(262, 100, "lower", 13.5, c["soft"])]


def loans(c):
    """Loans are split by year; 2017 is the test set."""
    out = []
    for i, year in enumerate((2014, 2015, 2016, 2017)):
        test = year == 2017
        x = 20 + i * 94
        out += [rect(x, 26, 88, 40, c["main"] if test else c["pale"], 5),
                text(x + 44, 52, str(year), 17, c["on"] if test else c["text"], 700, "middle")]
    return out + [line(20, 78, 290, 78, c["soft"]), text(155, 98, "learn from the past", 13.5, c["soft"], 400, "middle"),
                  line(302, 78, 390, 78, c["main"], 2), text(390, 98, "test on 314,212", 13.5, c["text"], 600, "end")]


def trading(c):
    """Ending value against holding NVDA in the final run, on a log scale."""
    from math import log
    hold = [18.83, 391.61, 64.64, 289.56]
    agents = [("DDQN", c["main"], [50.16, 155.97, -10.65, 343.56]), ("PPO", c["hot"], [31.32, 283.86, 55.16, 233.23]),
              ("TD3", c["soft"], [19.21, 164.09, -24.59, 257.6])]
    y = lambda v: 50 - 58 * log(v)
    out = [line(20, 50, 318, 50, c["soft"], 1, 'stroke-dasharray="4 4"'), text(326, 54, "just hold", 12.5, c["soft"])]
    for i, period in enumerate(("2018–19", "2020–21", "2022–23", "2024–25")):
        x = 56 + i * 74
        out.append(text(x, 116, period, 11.5, c["soft"], 400, "middle"))
        out += [circle(x + (k - 1) * 14, y((1 + v[i] / 100) / (1 + hold[i] / 100)), 5, color) for k, (_, color, v) in enumerate(agents)]
    for k, (label, color, _) in enumerate(agents):
        out += [circle(331, 72 + k * 17, 4.5, color), text(341, 76 + k * 17, label, 12.5, c["text"])]
    return out


def bearing(c):
    """Macro F1 on the easier test and on an unseen fault size."""
    y = lambda v: 20 + (1 - v) * 215
    out = [line(130, 14, 130, 102, c["line"]), line(290, 14, 290, 102, c["line"])]
    for after in (0.660, 0.666, 0.666):
        out += [line(130, y(1), 290, y(after), c["soft"], 2), circle(290, y(after), 4, c["soft"])]
    out += [circle(130, y(1), 4, c["soft"]), line(130, y(0.899), 290, y(0.967), c["main"], 3.5),
            circle(130, y(0.899), 5, c["main"]), circle(290, y(0.967), 5, c["main"])]
    return out + [text(120, y(1) + 5, "3 models 1.00", 12.5, c["soft"], 400, "end"),
                  text(120, y(0.899) + 5, "physics 0.90", 12.5, c["main"], 600, "end"),
                  text(300, y(0.967) + 5, "0.97", 15, c["main"], 700), text(300, y(0.663) + 5, "0.66", 15, c["text"], 700),
                  text(130, 117, "easy test", 11.5, c["soft"], 400, "middle"), text(290, 117, "new fault size", 11.5, c["soft"], 400, "middle")]


def pdfs(c):
    """Mean accuracy over five splits, from results/summary.csv."""
    grid = [("SVM", [.988, .989, .988, .553, .934, .987]), ("Linear", [.998, .997, .998, .982, .578, .934]),
            ("Forest", [.991, .991, .991, .859, .572, .990]), ("Neural", [.9855, .984, .9855, .939, .602, .893])]
    out = [text(94 + 50 * j + 23, 22, s, 11, c["soft"], 400, "middle") for j, s in enumerate(("clean", "noise", "JPEG", "low res", "crop", "4-bit"))]
    for i, (name, values) in enumerate(grid):
        y = 29 + i * 22
        out.append(text(86, y + 14, name, 12, c["soft"], 400, "end"))
        for j, v in enumerate(values):
            t = max(0, (v - 0.5) / 0.5)
            out += [rect(94 + 50 * j, y, 47, 19, mix(*c["heat"], t)),
                    text(94 + 50 * j + 23.5, y + 14, f"{v:.0%}".rstrip("%"), 11.5, c["on"] if t > 0.6 else c["text"], 600, "middle")]
    return out


CARDS = {
    "acme": ("Acme Sports Buy Planner", ["Plans factory orders and explains each one,", "with an AI agent. Team project."], "Python · FastAPI · React · OpenAI API", acme),
    "citi-bike": ("Citi Bike Demand Platform", ["Cleans 60 million rides and predicts demand", "every hour at the busiest station."], "Spark · Iceberg · Airflow · LightGBM · Docker", citi),
    "loans": ("Loan Default Prediction", ["Scores credit risk in a web app and through", "a tool AI assistants can call. Team project."], "Databricks · Delta Lake · XGBoost · MCP", loans),
    "trading": ("Deep RL for Stock Trading", ["Four agents built from scratch, and where they", "fail to beat holding the stock. Team project."], "PyTorch · Gymnasium · PPO · DDQN · TD3 · SAC", trading),
    "bearing": ("Bearing Fault Detection", ["Perfect scores can hide a weak model. A simple", "one based on physics held up on new damage."], "Signal processing · scikit-learn", bearing),
    "pdf-origin": ("Which Program Made This PDF?", ["Four models look the same on clean images,", "then break in different ways on damaged ones."], "Digital forensics · scikit-learn", pdfs),
}

TOOLS = [("AI and ML", ["PyTorch", "LLM agents", "Evaluation", "MCP", "XGBoost", "LightGBM", "scikit-learn", "Optuna"]),
         ("Data", ["SQL", "Spark", "Databricks", "Delta Lake", "Iceberg", "Airflow", "PostgreSQL"]),
         ("Apps", ["Python", "FastAPI", "Streamlit", "Docker"])]


def slug(name):
    return name.lower().replace(" ", "-")


def chip(c, name):
    w = round(len(name) * 7.4 + 26)
    return svg(w, 32, [rect(0.5, 0.5, w - 1, 31, c["panel"], 15.5, f'stroke="{c["line"]}"'),
                       text(w / 2, 20.5, name, 13.5, c["text"], 500, "middle")], name)


for theme, colors in THEMES.items():
    (HERE / f"header-{theme}.svg").write_text(header(colors))
    (HERE / "tools").mkdir(exist_ok=True)
    for name in (n for _, names in TOOLS for n in names):
        (HERE / "tools" / f"{slug(name)}-{theme}.svg").write_text(chip(colors, name))
    for key, (name, lines, stack, picture) in CARDS.items():
        (HERE / f"{key}-{theme}.svg").write_text(card(colors, name, lines, stack, picture))
