# rust-exception: platform (fontTools·shapely로 글자와 도형을 길로 바꾸는 그림 생성기)
"""작품 카드, 등급 색 표시, 프로필 사진.

cards.py <나갈 폴더> <실제 화면을 찍어 둔 폴더>
"""
import base64
import io
import pathlib
import sys

from PIL import Image
from shapely import affinity
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

from common import PAINT, n, svg, text
from facade import TONE, grain

W, PIC = 420, 251
INK = {"light": ("#101214", "#59626D", "#101214", ".16"), "dark": ("#F3F5F7", "#9AA5B1", "#FFFFFF", ".16")}
GRADE = {"ko": ["대상", "최우수상", "우수상", "장려상"], "en": ["Grand prize", "First prize", "Excellence award", "Honorable mention"]}

# 이름, 파일, 자를 네모(왼쪽, 위, 너비), 한국어 제목과 설명, 영어 제목과 설명, 상
CARDS = [
    ("simin", "simin.png", (0, 0, 2555), "시민공동감시", ["지자체 예산이 제대로 쓰였는지", "원문까지 확인할 수 있는 지도"],
     "Simin Gamsi", ["Was this public money well spent?", "Find it on a map, then check the source"], None),
    ("shutout", "shutout.png", (0, 0, 2555), "Shut Out", ["처방 대상인데 임상시험에서는", "제외됐을 사람의 비율을 보여 주는 사이트"],
     "Shut Out", ["Counts the people a drug’s label covers", "but its trial would have turned away"], None),
    ("five", "five-open-sky.jpg", (0, 0, 1504), "FIVE HANDLES", ["다섯 명이 키를 하나씩 맡아", "트로피를 들어 올리는 75초 협동 게임"],
     "FIVE HANDLES", ["Five people, one key each, one golden cup.", "Nobody lifts it alone"], None),
    ("paper", "paper.png", (690, 0, 1740), "Works on Paper", ["스캔하면 AI 에이전트가", "내 언어로 답해 주는 종이 안내문"],
     "Works on Paper", ["A sheet of paper that is an AI agent.", "Scan it and it answers in your language"], None),
    ("industry", "industry.png", (12, 126, 1336), "한국 산업 지도", ["업종 1,206개, 시군구 228곳의", "산업 분포를 한눈에 보는 지도"],
     "Korea Industry Map", ["1,206 industries across 228 districts,", "unfolded on a single map"], None),
    ("night-relay", "nightrelay.png", (780, 330, 1740), "NIGHT RELAY", ["영수증 QR을 찍으면", "빈자리가 있는 다음 가게를 찾아 주는 서비스"],
     "NIGHT RELAY", ["Scan your receipt and it finds", "the next place with a free table"], 1),
    ("archos", "archos.png", (0, 0, 2555), "ArchOS", ["내역서 차이와 도면 근거를", "A4 한 장으로 정리하는 설계변경 검토 도구"],
     "ArchOS", ["Finds why a building’s cost changed", "and puts the answer on one A4 page"], None),
    ("ansim-ieum", "ansim.png", (1060, 200, 1500), "안심리듬 이음", ["카메라 없이 센서로", "독거 어르신의 생활 패턴을 확인하는 돌봄 콘솔"],
     "Ansim Rhythm Ieum", ["Reads the day of an older person living alone,", "with home sensors and no camera"], None),
]


def picture(raw, box):
    x, y, w = box
    im = Image.open(raw).convert("RGB")
    h = round(w * PIC / W)
    assert x + w <= im.width and y + h <= im.height, f"{raw}: 사진 밖을 자른다"
    im = im.crop((x, y, x + w, y + h)).resize((W * 2, PIC * 2), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "WEBP", quality=84, method=6)
    return base64.b64encode(b.getvalue()).decode()


def card(pic, title, lines, prize, lang, theme):
    ink, sub, edge, op = INK[theme]
    o = f'<image href="data:image/webp;base64,{pic}" width="{W}" height="{PIC}" preserveAspectRatio="none"/>'
    o += f'<rect x=".5" y=".5" width="{W-1}" height="{PIC-1}" fill="none" stroke="{edge}" stroke-opacity="{op}"/>'
    o += text(title, 0, PIC + 31, 20, ink, 700, -.02)
    if prize is not None:
        g = GRADE[lang][prize]
        o += text(g, W, PIC + 30, 13.5, PAINT[theme][prize], 700, 0, "end")
    for i, l in enumerate(lines):
        o += text(l, 0, PIC + 54 + i * 21, 14, sub, 400, -.005)
    return svg(W, PIC + 94, o, title + ". " + " ".join(lines))


def chip(grade, theme):
    """건물의 칠한 창과 같은 모양. 낮에는 45도 그늘이 지고 밤에는 불이 켜진다."""
    shade = f'<path d="M0,0H14V3.4H2.8V14H0Z" fill="{TONE["light"]["shade"]}" fill-opacity=".36"/>' if theme == "light" else ""
    return svg(14, 14, f'<rect width="14" height="14" fill="{PAINT[theme][grade]}"/>{shade}', GRADE["ko"][grade])


def path(geom):
    d = ""
    for p in getattr(geom, "geoms", [geom]):
        for ring in (p.exterior, *p.interiors):
            c = list(ring.coords)[:-1]
            d += "M" + "L".join(f"{n(x)},{n(y)}" for x, y in c) + "Z"
    return d


def swallow():
    """원 두 개와 세모 두 개로 만든 제비."""
    wing = Point(0, 214).buffer(352, 128).difference(Point(0, 330).buffer(372, 128))
    body = Point(-118, -62).buffer(176, 128).intersection(Point(118, -62).buffer(176, 128))
    tail = unary_union([Polygon([(-40, 20), (40, 20), (-118, 318)]), Polygon([(40, 20), (-40, 20), (118, 318)])])
    s = unary_union([wing, body, tail]).buffer(.5)
    return affinity.translate(affinity.rotate(s, 40, origin=(0, 0)), 512, 462)


def avatar():
    """프로필 사진. 콘크리트 판에 제비 모양 거푸집을 넣어 파낸 자리에 그림자가 진다."""
    c = TONE["light"]
    hole = swallow()
    # 빛이 왼쪽 위 45도에서 오니, 테두리 선을 깊이만큼 비스듬히 민 자리가 그늘이다
    c0, dep = list(hole.exterior.coords), 22
    sweep = [Polygon([a, b, (b[0] + dep, b[1] + dep), (a[0] + dep, a[1] + dep)]) for a, b in zip(c0, c0[1:])]
    lit = hole.difference(unary_union([q.buffer(.05) for q in sweep if q.area > 1e-6]))
    lip = affinity.translate(hole, 5, 5).difference(hole)
    o = f'<rect width="1000" height="1000" fill="{c["wall"]}"/><rect width="1000" height="1000" fill="url(#g)" opacity=".13"/>'
    o += f'<path d="M0,120H1000M0,880H1000" stroke="{c["joint"]}" stroke-width="5"/><path d="M0,124.5H1000M0,884.5H1000" stroke="{c["hi"]}" stroke-width="3"/>'
    for x, y in ((210, 205), (790, 205), (210, 795), (790, 795)):
        o += f'<circle cx="{x+3}" cy="{y+3}" r="21" fill="{c["hi"]}"/><circle cx="{x}" cy="{y}" r="19" fill="{c["hole"]}"/><path d="M{x-19},{y}A19,19 0 0,1 {x+13.4},{y-13.4}A26,26 0 0,0 {x-13.4},{y+13.4}A19,19 0 0,1 {x-19},{y}Z" fill="{c["shade"]}"/>'
    o += f'<path d="{path(lip)}" fill="{c["hi"]}"/><path d="{path(hole)}" fill="#7E2113"/><path d="{path(lit)}" fill="{PAINT["light"][1]}"/>'
    defs = f'<pattern id="g" width="260" height="260" patternUnits="userSpaceOnUse"><image href="data:image/webp;base64,{grain()}" width="260" height="260"/></pattern>'
    return svg(1000, 1000, o, "콘크리트에 파낸 제비", defs)


if __name__ == "__main__":
    out, raw = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    put = lambda name, s: (out / name).write_text(s, "utf8", newline="\n")
    only = sys.argv[3:]  # 이름을 적으면 그 카드만 다시 만든다
    for key, f, box, ko, kol, en, enl, prize in CARDS:
        if only and key not in only:
            continue
        pic = picture(raw / f, box)
        for theme in ("light", "dark"):
            put(f"{key}-{theme}.svg", card(pic, ko, kol, prize, "ko", theme))
            put(f"{key}-en-{theme}.svg", card(pic, en, enl, prize, "en", theme))
    for g in range(4):
        for theme in ("light", "dark"):
            put(f"paint-{g}-{theme}.svg", chip(g, theme))
    put("avatar.svg", avatar())
