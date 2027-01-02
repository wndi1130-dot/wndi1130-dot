# rust-exception: platform (fontTools로 글자를 윤곽선으로 바꾸는 그림 생성기)
"""그림들이 함께 쓰는 글자와 색."""
import functools
import pathlib
import tempfile

from fontTools import subset
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

KR = "C:/Windows/Fonts/NotoSansKR-VF.ttf"
LATIN = pathlib.Path.home() / "AppData/Local/Microsoft/Windows/Fonts"
LATIN_CUT = {400: "Regular", 500: "Medium", 700: "Bold", 900: "ExtraBold"}

# 상 등급마다 칠한 색. 콘크리트에 원색을 칠하던 근대건축의 방식이다.
PAINT = {"light": ["#F0B51F", "#D63B26", "#1F55A5", "#2E7D5B"], "dark": ["#FFC93C", "#FF5A3C", "#4C8DFF", "#3FB984"]}


@functools.lru_cache(None)
def font(face, wght):
    """한글은 Noto Sans KR, 영문과 숫자는 DM Sans. 굵기를 정한 한글 사본은 임시 폴더에 둔다."""
    if face == "latin":
        f = TTFont(LATIN / f"DMSans-{LATIN_CUT[wght]}.ttf")
    else:
        path = pathlib.Path(tempfile.gettempdir()) / "profile-fonts" / f"sans-{wght}.ttf"
        if not path.exists():
            hangul = "".join(bytes([h, l]).decode("euc-kr") for h in range(0xB0, 0xC9) for l in range(0xA1, 0xFF))
            f = TTFont(KR)
            sub = subset.Subsetter(subset.Options(layout_features=[], notdef_outline=True, hinting=False))
            sub.populate(text="".join(map(chr, range(32, 127))) + "·’“”→–…" + hangul)
            sub.subset(f)
            instantiateVariableFont(f, {"wght": wght}, inplace=True)
            path.parent.mkdir(exist_ok=True)
            f.save(path)
        f = TTFont(path)
    return f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm


def runs(s, wght):
    for c in s:
        face = "latin" if ord(c) < 0x2E80 and ord(c) in font("latin", wght)[1] else "kr"
        gs, cm, upm = font(face, wght)
        yield gs[cm[ord(c)]], upm


def measure(s, size, wght=400, track=0.0):
    return sum(g.width * size / u for g, u in runs(s, wght)) + track * size * (len(s) - 1)


def text(s, x, y, size, fill, wght=400, track=0.0, anchor="start"):
    """글자를 윤곽선으로 바꿔서 어느 기기에서나 같은 모양으로 보이게 한다."""
    if anchor == "end":
        x -= measure(s, size, wght, track)
    d = ""
    for g, u in runs(s, wght):
        pen = SVGPathPen(None, ntos=n)
        k = size / u
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        d += pen.getCommands()
        x += g.width * k + track * size
    return f'<path d="{d}" fill="{fill}"/>'


def n(v):
    return f"{v:.2f}".rstrip("0").rstrip(".") or "0"


def mix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}" for i in (0, 2, 4))


def svg(w, h, body, label, defs="", style=""):
    st = f"<style>{style}</style>" if style else ""
    df = f"<defs>{defs}</defs>" if defs else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(w)} {n(h)}" width="{n(w)}" height="{n(h)}" '
            f'role="img" aria-label="{label}">{st}{df}{body}</svg>\n')
