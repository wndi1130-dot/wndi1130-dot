# rust-exception: platform (fontTools로 글자를 윤곽선으로 바꾸는 그림 생성기)
"""히어로 이미지. 깃허브 컨트리뷰션 그래프를 노출콘크리트 건물 입면으로 그린다.

층은 요일, 열은 주, 창은 하루에 해당한다. 기여가 많은 날일수록 창이 깊다.
음영은 건축 입면도 관례대로 왼쪽 위 45도 광원을 기준으로 한다.
오른쪽 끝에는 이어치기용 철근을 노출한다.
"""
import base64
import datetime as dt
import functools
import io
import json
import math
import pathlib
import random
import sys

from PIL import Image

from common import PAINT, mix, n, svg, text

D = json.loads((pathlib.Path(__file__).parent / "data.json").read_text("utf8"))

W, H = 846, 388
MW, MH = 23, 27            # 한 칸(1주 x 1층)
OW, OH = 16, 18            # 창
X0, Y0 = 0, 124            # 입면 왼쪽 위
BASE = 9                   # 바닥보 높이
PILOTI = 50                # 필로티 높이
WEEKS = 34                 # 그림 너비에 꽉 차는 주 수. 넘으면 오래된 주부터 빠진다

TONE = {
    "light": dict(ink="#101214", wall="#CBC9C4", joint="#AAA8A2", edge="#DEDCD7", hole="#8B8984", hi="#E6E4DF", back="#DAD8D3", shade="#54575C",
                  beam="#BDBBB5", under="#6E7074", pil="#C3C1BB", pillo="#8D8C88", ground="#101214", bar="#7E4A33", cap="#F0641E", man="#101214", helmet="#F0B51F",
                  glass="#3E454C", mull="#8D8C88"),
    "dark": dict(ink="#F3F5F7", wall="#2B323B", joint="#1E242B", edge="#3A434E", hole="#171C22", hi="#3C4550", back="#14181D", shade="#0B0E12",
                 beam="#252C34", under="#14191F", pil="#2B323B", pillo="#1A2027", ground="#55606D", bar="#8A5B45", cap="#FF7A33", man="#C6CED8", helmet="#FFC93C",
                 glass="#FFE2AE", mull="#2B323B"),
}


def weeks():
    """[(주, 요일, 날짜, 기여 수)]. 일요일에 시작하는 최근 34주."""
    days = {dt.date.fromisoformat(k): v for k, v in D["days"].items()}
    end = dt.date.fromisoformat(D["as_of"])
    start = end - dt.timedelta(days=(end.weekday() + 1) % 7 + 7 * (WEEKS - 1))
    total = (end - start).days + 1
    return [(i // 7, i % 7, start + dt.timedelta(days=i), days.get(start + dt.timedelta(days=i), 0)) for i in range(total)]


@functools.lru_cache(None)
def grain(seed=5, size=160):
    """콘크리트 표면의 고운 얼룩. 이어 붙여도 이음매가 안 보이는 작은 그림 한 장."""
    r = random.Random(seed)
    lo = Image.new("L", (10, 10))
    lo.putdata([r.randint(70, 185) for _ in range(100)])
    big = Image.new("L", (30, 30))
    for i in range(3):
        for j in range(3):
            big.paste(lo, (i * 10, j * 10))
    big = big.resize((size * 3, size * 3), Image.BICUBIC).crop((size, size, size * 2, size * 2))
    px = [min(255, max(0, int(v * .55 + r.gauss(128, 26) * .45))) for v in big.get_flattened_data()]
    im = Image.new("LA", (size, size))
    im.putdata([(0 if v < 128 else 255, min(255, abs(v - 128) * 2)) for v in px])
    b = io.BytesIO()
    im.convert("RGBA").save(b, "WEBP", quality=60, method=6)
    return base64.b64encode(b.getvalue()).decode()


def pane(x, y, fills):
    """창 안쪽 면. 같은 날 상을 두 개 받았으면 대각선으로 나눠, 그늘이 져도 두 색이 다 보이게 한다."""
    o = f'<rect x="{n(x)}" y="{n(y)}" width="{OW}" height="{OH}" fill="{fills[0]}"/>'
    if len(fills) > 1:
        o += f'<path d="M{n(x)},{n(y+OH)}H{n(x+OW)}V{n(y)}Z" fill="{fills[1]}"/>'
    return o


def facade(theme):
    c, paint = TONE[theme], PAINT[theme]
    cells = weeks()
    cols = cells[-1][0] + 1
    fw, fh = cols * MW, 7 * MH
    top = max(v for *_, v in cells)
    won = {}
    for a in D["awards"]:
        won.setdefault(a["date"], []).append(a["grade"])
    o = f'<rect x="{X0}" y="{Y0-7}" width="{fw}" height="{fh+7}" fill="{c["wall"]}"/>'
    # 거푸집 한 판은 가로 두 칸, 세로 한 층. 판마다 콘크리트 색이 조금씩 다르다
    r = random.Random(11)
    for f in range(7):
        for p in range(math.ceil(cols / 2)):
            k = r.uniform(-.05, .05)
            pw = min(2, cols - p * 2) * MW
            o += f'<rect x="{X0+p*2*MW}" y="{Y0+f*MH}" width="{pw}" height="{MH}" fill="{"#fff" if k > 0 else "#000"}" fill-opacity="{abs(k):.3f}"/>'
    o += f'<rect x="{X0}" y="{Y0-7}" width="{fw}" height="{fh+7}" fill="url(#g)" opacity="{.16 if theme == "light" else .10}"/>'
    # 판 사이 줄눈
    v = "".join(f"M{X0+p*2*MW},{Y0}V{Y0+fh}" for p in range(1, math.ceil(cols / 2)))
    h = "".join(f"M{X0},{Y0+f*MH}H{X0+fw}" for f in range(7))
    o += f'<path d="{v}{h}" stroke="{c["joint"]}" stroke-width=".9"/>'
    o += f'<path d="{h}" transform="translate(0,.9)" stroke="{c["hi"]}" stroke-width=".7" stroke-opacity=".8"/>'
    # 옥상 난간 윗면
    o += f'<rect x="{X0}" y="{Y0-7}" width="{fw}" height="1.4" fill="{c["hi"]}"/>'

    open_cells = {(w, d) for w, d, day, cnt in cells if cnt or day.isoformat() in won}
    holes = ""
    for f in range(7):
        for p in range(math.ceil(cols / 2)):
            for i in range(3):
                for j in (.25, .75):
                    x = X0 + p * 2 * MW + (i * 2 + 1) * MW / 3
                    col = int((x - X0) // MW)
                    near = {int((x - X0 + e) // MW) for e in (-2.5, 2.5)}
                    if col < cols and not any((q, f) in open_cells for q in near):
                        holes += f"M{n(x)},{n(Y0+f*MH+j*MH)}h0"
    o += f'<path d="{holes}" transform="translate(.5,.6)" stroke="{c["hi"]}" stroke-width="2.9" stroke-linecap="round"/><path d="{holes}" stroke="{c["hole"]}" stroke-width="2.5" stroke-linecap="round"/>'

    for w, d, day, cnt in cells:
        grades = won.get(day.isoformat())
        if not cnt and not grades:
            continue
        x, y = X0 + w * MW + (MW - OW) / 2, Y0 + d * MH + (MH - OH) / 2
        lv = math.log1p(cnt) / math.log1p(top)
        delay = f' style="animation-delay:{.15 + w*.045:.2f}s"'
        if theme == "light":
            fills = [paint[g] for g in grades] if grades else [c["back"]]
            o += pane(x, y, fills)
            t = 1.8 + lv * 9.2
            o += f'<g fill="{c["shade"]}"{" fill-opacity=" + chr(34) + ".36" + chr(34) if grades else ""}>'
            o += f'<path class="s"{delay} d="M{n(x)},{n(y)}H{n(x+OW)}V{n(y+t)}H{n(x+t*.8)}V{n(y+OH)}H{n(x)}Z"/></g>'
            # 빛을 받는 아래턱과 오른쪽 옆면
            o += f'<path d="M{n(x)},{n(y+OH+.5)}H{n(x+OW+.5)}V{n(y)}" fill="none" stroke="{c["hi"]}" stroke-width="1.1"/>'
        else:
            o += f'<rect x="{n(x)}" y="{n(y)}" width="{OW}" height="{OH}" fill="{c["back"]}"/>'
            fills = [paint[g] for g in grades] if grades else [mix("#4A4436", "#FFE7B8", lv ** 1.15)]
            o += f'<g class="l"{delay}>'
            o += pane(x, y, fills)
            o += f'<path d="M{n(x)},{n(y+OH+.6)}H{n(x+OW)}" stroke="{fills[-1]}" stroke-opacity=".45" stroke-width="1.2"/></g>'
            o += f'<path d="M{n(x)},{n(y+1)}H{n(x+OW)}" stroke="{c["shade"]}" stroke-opacity=".35" stroke-width="2"/>'
    return o, fw, fh


def rebar(x, y, h, theme):
    """이어치기용 철근. 이음 위치가 겹치지 않게 길이를 엇갈리고 끝에 안전 캡을 씌운다."""
    c = TONE[theme]
    bars, caps = "", ""
    rows = 21
    for i in range(rows):
        yy = y + (i + .5) * h / rows
        end = x + (55 if i % 2 else 36)
        bars += f"M{x-1},{n(yy)}H{n(end)}"
        caps += f"M{n(end)},{n(yy)}h2.6"
    beam = y + h - 2  # 바닥보 윗면
    main = f"M{x-1},{n(beam+2.4)}H{x+46}M{x-1},{n(beam+6.6)}H{x+58}"
    ties = "".join(f"M{x+k},{y-5}V{n(beam+7.4)}" for k in (11, 23))
    o = f'<path d="{ties}" stroke="{c["bar"]}" stroke-width="1.5"/>'
    o += f'<path d="{bars}" stroke="{c["bar"]}" stroke-width="2"/>'
    o += f'<path d="{bars}" stroke="#000" stroke-opacity=".28" stroke-width="2" stroke-dasharray=".7 1.5"/>'  # 이형철근의 마디
    o += f'<path d="{caps}" stroke="{c["cap"]}" stroke-width="4" stroke-linecap="round"/>'
    o += f'<path d="{main}" stroke="{c["bar"]}" stroke-width="2.8"/><path d="{main}" stroke="#000" stroke-opacity=".28" stroke-width="2.8" stroke-dasharray=".8 1.8"/>'
    o += f'<path d="M{x+46},{n(beam+2.4)}h2.6M{x+58},{n(beam+6.6)}h2.6" stroke="{c["cap"]}" stroke-width="4.4" stroke-linecap="round"/>'
    return o


def ground(fw, y, theme):
    c = TONE[theme]
    o = f'<rect x="{X0}" y="{n(y)}" width="{fw}" height="{BASE}" fill="{c["beam"]}"/><rect x="{X0}" y="{n(y)}" width="{fw}" height="1" fill="{c["joint"]}"/>'
    o += f'<rect x="{X0}" y="{n(y+BASE-1.6)}" width="{fw}" height="1.6" fill="{c["under"]}" fill-opacity=".55"/>'
    y += BASE
    g = y + PILOTI
    # 현관 유리
    gx, gw = 5 * 92 + 34, 92 * 1 - 22
    o += f'<rect x="{gx}" y="{n(y)}" width="{gw}" height="{PILOTI}" fill="{c["glass"]}"{"" if theme == "light" else " fill-opacity=" + chr(34) + ".82" + chr(34)}/>'
    o += f'<path d="M{gx+gw/3:.1f},{n(y)}V{n(g)}M{gx+gw*2/3:.1f},{n(y)}V{n(g)}M{gx},{n(y+15)}H{gx+gw}" stroke="{c["mull"]}" stroke-width="1.4"/>'
    if theme == "light":
        o += f'<rect x="{gx}" y="{n(y)}" width="{gw}" height="15" fill="#000" fill-opacity=".35"/>'
    # 필로티. 위가 넓고 아래로 갈수록 좁다
    for i in range(9):
        cx = 23 + i * 92
        o += f'<path d="M{cx-15},{n(y)}H{cx+15}C{cx+13},{n(y+20)} {cx+8},{n(y+34)} {cx+7.5},{n(g)}H{cx-7.5}C{cx-8},{n(y+34)} {cx-13},{n(y+20)} {cx-15},{n(y)}Z" fill="url(#p)"/>'
        if theme == "light":
            o += f'<path d="M{cx-15},{n(y)}H{cx+15}C{cx+14.5},{n(y+5)} {cx+14},{n(y+9)} {cx+13.3},{n(y+12)}C{cx+6},{n(y+15.5)} {cx-7},{n(y+14.5)} {cx-14},{n(y+8.5)}C{cx-14.5},{n(y+6)} {cx-14.8},{n(y+3)} {cx-15},{n(y)}Z" fill="{c["shade"]}" fill-opacity=".62"/>'
    o += f'<rect x="0" y="{n(g)}" width="{W}" height="2" fill="{c["ground"]}"/>'
    # 철근 끝을 올려다보는 사람. 키 1.75m, 한 층 2.9m
    px = fw + 34
    o += (f'<g transform="translate({px},{n(g)})"><path d="M-3.1,0L-2.4,-7.6C-3.3,-9.6 -3,-12.2 -1.4,-12.9H1.2C2.8,-12.4 3.2,-10 2.6,-7.6L3.3,0H1L.1,-5.8L-.9,0Z" fill="{c["man"]}"/>'
          f'<circle cx="-.5" cy="-14.9" r="1.9" fill="{c["man"]}"/><path d="M-3.2,-15.6C-2.9,-18 .9,-18.6 1.7,-16.2L1.9,-15.5Z" fill="{c["helmet"]}"/></g>')
    return o


STYLE = {"light": ".s{animation:sun 1.5s both cubic-bezier(.2,.7,.2,1);transform-box:fill-box;transform-origin:0 0}@keyframes sun{from{transform:scale(0);opacity:0}}",
         "dark": ".l{animation:on .5s both ease-out}@keyframes on{from{opacity:0}}"}


def hero(theme, lang):
    c = TONE[theme]
    body, fw, fh = facade(theme)
    body += rebar(X0 + fw, Y0 - 2, fh + 4, theme)
    body += ground(fw, Y0 + fh, theme)
    name = text("안석환", -1, 84, 100, c["ink"], 900, -.045) if lang == "ko" else text("Seokhwan An", -3, 82, 92, c["ink"], 900, -.045)
    defs = (f'<pattern id="g" width="160" height="160" patternUnits="userSpaceOnUse"><image href="data:image/webp;base64,{grain()}" width="160" height="160"/></pattern>'
            f'<linearGradient id="p"><stop offset="0" stop-color="{c["hi"]}"/><stop offset=".3" stop-color="{c["pil"]}"/><stop offset="1" stop-color="{c["pillo"]}"/></linearGradient>')
    label = {"ko": "안석환. 최근 34주 깃허브 컨트리뷰션 그래프를 노출콘크리트 건물로 그린 이미지. 활동이 많은 날일수록 창이 깊고, 수상한 날은 창에 색이 칠해져 있다.",
             "en": "Seokhwan An. The last 34 weeks of my GitHub contribution graph, drawn as a concrete building. Busier days have deeper windows, and days with an award are painted."}[lang]
    return svg(W, H, name + body, label, defs, STYLE[theme])


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    for lang in ("ko", "en"):
        for theme in ("light", "dark"):
            (out / f"hero{'-en' if lang == 'en' else ''}-{theme}.svg").write_text(hero(theme, lang), "utf8", newline="\n")
