# rust-exception: platform (fontTools·shapely로 글자와 도형을 길로 바꾸는 그림 생성기)
"""README.md와 README.en.md를 함께 쓴다. 숫자와 날짜는 data.json 한 곳에서 온다."""
import json
import pathlib

from cards import CARDS, GRADE

ROOT = pathlib.Path(__file__).parent.parent
D = json.loads((pathlib.Path(__file__).parent / "data.json").read_text("utf8"))
ME = "https://github.com/wndi1130-dot"
DEMO = "https://github.com/rnlwpql0928-ui"
SITE = "https://wndi1130-dot.github.io"

LIVE = {
    "simin": (f"{SITE}/simin-gamsi/", f"{ME}/simin-gamsi"),
    "shutout": ("https://rnlwpql0928-ui.github.io/shutout/", f"{DEMO}/shutout"),
    "five": (f"{SITE}/five-handles/tour.html", f"{ME}/five-handles"),
    "paper": ("https://works-on-paper.vercel.app", f"{ME}/works-on-paper"),
    "industry": (f"{SITE}/kr-industry-map/", f"{ME}/kr-industry-map"),
    "night-relay": ("https://night-relay-893737404072.asia-northeast3.run.app", f"{ME}/night-relay"),
    "archos": (f"{SITE}/archos/", f"{ME}/archos"),
    "ansim-ieum": (f"{SITE}/ansim-ieum-demo/", f"{ME}/ansim-ieum-demo"),
}

ENTRY = {  # 출품작, 대회
    "barn-panel": ("축사 전기 화재 예방 분전함", "2026 전북 아이디어 경진대회",
                   "An electrical panel that helps prevent barn fires", "Jeonbuk Idea Competition"),
    "night-relay": ("빈자리가 있는 다음 가게를 찾아 주는 QR 서비스", "2026 서울 야간경제 활성화 해커톤",
                    "A QR service that finds the next place with a free table", "Seoul Night Economy Hackathon"),
    "denominator": ("사회적기업 우선구매 비율 산정 방식 개선안", "제2회 전국 대학생 사회적기업 우수사례발굴 경진대회",
                    "A better way to measure purchasing from social enterprises", "National student contest on social enterprises"),
    "budget-reader": ("예산서에서 온실가스 관련 사업을 찾는 AI", "대구광역시 기후·환경·탄소중립 공공데이터 AI 활용대회",
                      "An AI that finds climate-related projects in city budgets", "Daegu climate open-data AI contest"),
    "pothole": ("고속도로 포트홀 위험 구간 예보 기획안", "한국도로공사 AI 활용 아이디어 공모전",
                "A plan for forecasting potholes on expressways", "Korea Expressway Corporation AI idea contest"),
    "banchul": ("데이터 반출 심사 사전 점검 도구", "제주 AI·빅데이터 활용 AI Agent 개발 챌린지 2026",
                "A pre-check tool for data export reviews", "Jeju AI Agent Challenge"),
    "employment-radar": ("고용이 꾸준히 늘어나는 전북 기업 찾기", "제4회 전북 청년 AI·빅데이터 경진대회",
                         "Finding Jeonbuk companies with steady job growth", "Jeonbuk youth AI and big data contest"),
    "reverse-alley": ("골목길 청소차 후진을 없애는 배출 위치 개선안", "2026 ESG경영 주민 아이디어 공모전",
                      "Moving pickup spots so garbage trucks don’t reverse in alleys", "Residents’ ESG idea contest"),
    "income-bridge": ("퇴직 후 연금 수령까지 60개월 재무설계", "제1회 전국 대학생 AI 재무설계 콘테스트",
                      "A financial plan for the 60 months between retirement and pension", "National student AI financial planning contest"),
    "heading-9705": ("관세 품목분류에서 수집품을 인정하는 기준 연구", "2026년도 관세연구 공모전",
                     "A study of when customs classifies an item as a collectible", "Customs research contest"),
    "itda-ramp": ("말아서 휴대하는 휠체어 경사로", "2026 NEXT WAVE-UP 아이디어 리그",
                  "A wheelchair ramp you can roll up and carry", "NEXT WAVE-UP idea league"),
    "thin-green": ("큰 나무를 심기 위한 토심 확보 방안", "‘100년 서울’ 미래공간 아이디어 공모",
                   "Securing enough soil depth for large trees", "Seoul future spaces idea contest"),
}

PRS = [
    ("nushell/nushell", 20390, "여러 파일을 열 때 SQLite 파일이 섞여 있으면 나머지 결과가 사라지던 버그",
     "Opening several files at once silently dropped the rest if one was a SQLite database"),
    ("dtolnay/thiserror", 482, "`where` 절이 있는 타입에서 `where`가 중복 생성되던 매크로 버그",
     "The derive macro emitted a second `where` clause when the type already had one"),
    ("skim-rs/skim", 1264, "한글 같은 멀티바이트 문자를 입력하고 단어를 지울 때 발생하던 패닉",
     "Deleting a word in the search box could panic on multi-byte text"),
    ("modelcontextprotocol/rust-sdk", 1786, "표준을 지킨 SSE 응답을 클라이언트가 처리하지 못하던 문제",
     "The streaming client rejected SSE lines that the spec allows"),
    ("ouch-org/ouch", 1188, "파일명이 한글이나 é로 끝나는 RAR 파일에서 발생하던 패닉",
     "It panicked on RAR names ending in a multi-byte letter like é"),
    ("hyperium/http", 911, "URI 스킴에 쓸 수 없는 `~`를 허용하던 문제",
     "It accepted `~` in a URI scheme, which the standard forbids"),
]

TOOLS = [
    (("AI 에이전트", "AI agents"), [
        ("agent-harness-rs", "에이전트가 위험한 명령을 실행하기 전에 차단하고 작업 상태를 모니터링", "blocks risky agent commands before they run and monitors the job"),
        ("codex-notch", "Codex와 Claude 작업 상태를 화면 상단 노치에 표시하는 윈도우 앱", "a Windows notch that shows the status of Codex and Claude sessions"),
        ("gui-token-diet", "에이전트가 화면에서 필요한 부분만 읽게 하는 스킬 (테스트 기준 21,116자에서 95자로 감소)", "a skill that makes agents read only the part of the screen they need (21,116 characters down to 95 in testing)"),
        ("mcp-a2a-rust-bridge", "하나의 기능을 MCP와 A2A로 함께 제공하는 Rust 예제 (장문 채점 99.7ms에서 1.1ms로 단축)", "one Rust core served over both MCP and A2A (long-text scoring went from 99.7 ms to 1.1 ms)"),
        ("deepbug", "오픈소스 저장소에서 버그 후보를 찾고 오탐을 걸러내는 도구", "finds bug candidates in open-source repos and filters out false positives"),
        ("open-onto", "주장마다 출처를 연결하고 근거가 없는 주장을 찾아 주는 도구", "links every claim to its source and flags the ones without evidence"),
        ("boteye", "자바스크립트를 실행하지 않는 AI 크롤러가 사이트를 얼마나 읽을 수 있는지 측정", "measures how much of a site AI crawlers can read without JavaScript"),
        ("poteto-playbook", "반복되는 실수를 규칙과 테스트로 막는 코딩 에이전트용 스킬 모음", "coding-agent skills that turn repeated mistakes into rules and tests"),
        ("blender-aaa-art-loop", "레퍼런스와 렌더를 비교하면서 수정하는 Blender 작업 스킬", "a Blender skill for comparing renders against references while modeling"),
    ]),
    (("PC·모바일", "Desktop and mobile"), [
        ("moa", "공모전 사이트 18곳의 일정을 모아 보는 윈도우 앱 (수집 시간 8.2초에서 1.98초로 단축)", "a Windows app that tracks deadlines from 18 contest sites (fetching went from 8.2 s to 1.98 s)"),
        ("phone-bridge", "클라우드 없이 안드로이드와 윈도우 사이에서 텍스트, 사진, 파일 전송", "sends text, photos and files between Android and Windows without a cloud"),
        ("pocket-compute", "안 쓰는 안드로이드폰을 연산 노드로 활용", "turns a spare Android phone into a compute node"),
        ("refclip", "X와 Pinterest 이미지를 원본 화질로 저장하는 크롬 확장", "a Chrome extension that saves X and Pinterest images at original quality"),
        ("chalkak-pdf", "문서를 촬영해 PDF로 저장하는 오프라인 안드로이드 스캐너", "an offline Android scanner that saves documents as PDF"),
        ("github-ko-turbo", "코드는 그대로 두고 GitHub 메뉴와 문서를 한국어로 번역하는 크롬 확장", "a Chrome extension that translates GitHub menus and docs into Korean and leaves code alone"),
        ("hancom-visual-qa-accelerator", "한글(HWPX) 문서 검수 자동화 (28분에서 9분으로 단축)", "automated checks for Hangul (HWPX) documents (28 minutes down to 9)"),
    ]),
    (("데이터·검증", "Data and verification"), [
        ("thermo-core", "백테스트에 미래 데이터가 섞였는지 검사하는 린터", "a linter that catches look-ahead bias in backtests"),
        ("algo-mathematician", "하이퍼그래프 램지 수 하한 증명 (Lean 4로 검증, 제3자 재현 전)", "lower bounds for hypergraph Ramsey numbers, checked in Lean 4 (not yet replicated by a third party)"),
        ("ramsey-orbit", "하이퍼그래프 램지 수 R(6,6;5) 고속 검증기", "a fast verifier for the hypergraph Ramsey number R(6,6;5)"),
        ("univ-ai-models-atlas", "대학과 연구소가 공개한 AI 모델 210종 정리", "a catalog of 210 open AI models from universities and labs"),
        ("same-sign", "점자와 글자 내용이 다른 표지판 조사, 앱 디자인", "research and app design around signs whose braille and print disagree"),
    ]),
]


def day(iso, en):
    y, m, d = map(int, iso.split("-"))
    return f"{'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[m-1]} {d}, {y}" if en else f"{y}.{m}.{d}"


def pic(name, en, alt, width, link=None):
    """밤 그림은 조건 하나로만 고른다. 조건을 겹치면 깃허브 화면을 어둡게 고정한 사람에게 엉뚱한 그림이 간다."""
    e = "-en" if en else ""
    s = (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}{e}-dark.svg">'
         f'<img src="assets/{name}{e}-light.svg" width="{width}" alt="{alt}"></picture>')
    return f'<a href="{link}">{s}</a>' if link else s


def page(en):
    k = 1 if en else 0
    lang = "en" if en else "ko"
    alt = ("Seokhwan An. The last 34 weeks of my GitHub contribution graph, drawn as a concrete building." if en else
           "안석환. 최근 34주 깃허브 잔디를 노출콘크리트 건물로 그린 이미지.")
    o = [f"<p>{pic('hero', en, alt, '100%')}</p>\n"]
    if en:
        o += ["### When I need something, I build it\n",
              "I’m a third-year business student at Jeonbuk National University in Korea. I enter competitions as **Gwijebi**, a team of one. It’s the Korean name for the red-rumped swallow, which builds its nest out of mud.\n",
              "The building above is the last 34 weeks of my GitHub contribution graph. Busier days get deeper windows, and the lights come on in dark mode. Painted windows are days I won an award. The rebar on the right is there because it’s still under construction.\n",
              f"[Portfolio (Korean)]({SITE}/) · [Blog (Korean)]({SITE}/blog/) · [Threads](https://www.threads.com/@wndi1130) · [X](https://x.com/rnlwpql1234) · [한국어](README.md)\n",
              "## Projects\n", "Click an image to open the live demo.\n"]
    else:
        o += ["### 필요한 게 있으면 일단 만들어서 써요\n",
              "전북대 경영학과 3학년이에요. 공모전에는 **귀제비**라는 1인 팀으로 나가고 있어요. 팀 이름은 진흙으로 둥지를 짓는 제비에서 따왔어요.\n",
              "맨 위 건물은 최근 34주 깃허브 잔디예요. 활동이 많은 날일수록 창이 깊고, 다크 모드에서는 불이 켜져요. 색이 칠해진 창은 상 받은 날이에요. 오른쪽에 철근이 나와 있는 건 아직 공사 중이라서 그래요.\n",
              f"[포트폴리오]({SITE}/) · [블로그]({SITE}/blog/) · [Threads](https://www.threads.com/@wndi1130) · [X](https://x.com/rnlwpql1234) · [English](README.en.md)\n",
              "## 프로젝트\n", "이미지를 클릭하면 데모가 바로 열려요.\n"]
    rows = []
    for key, _f, _b, ko, kol, ent, enl, prize in CARDS:
        name, lines = (ent, enl) if en else (ko, kol)
        badge = f" ({GRADE[lang][prize]})" if prize is not None else ""
        rows.append(pic(key, en, f"{name}{badge}. {' '.join(lines)}", 420, LIVE[key][0]))
    o.append("<p>\n" + "\n".join(rows) + "\n</p>\n")
    code = " · ".join(f"[{c[5] if en else c[3]}]({LIVE[c[0]][1]})" for c in CARDS)
    more = [(("법령 지도", "Korean Law Atlas"), "https://rnlwpql0928-ui.github.io/kr-law-atlas/"),
            (("법령 학습 지도", "Delegation Atlas"), "https://rnlwpql0928-ui.github.io/kr-delegation-atlas/"),
            (("약관레이더", "Terms Radar"), "https://terms-radar-2026.vercel.app"),
            (("AI 모델 도감", "AI Model Atlas"), f"{SITE}/univ-ai-models-atlas/")]
    o.append(("Code: " if en else "코드: ") + code + "<br>" + ("More demos: " if en else "다른 데모: ") + " · ".join(f"[{t[k]}]({u})" for t, u in more) + "\n")

    o.append(f"## {len(D['awards'])} awards\n" if en else f"## 수상 {len(D['awards'])}건\n")
    for g in range(4):  # 표는 휴대폰에서 글자가 세로로 쪼개져서 등급별 목록으로 둔다
        won = sorted((a for a in D["awards"] if a["grade"] == g), key=lambda a: a["date"], reverse=True)
        o.append(pic(f"paint-{g}", False, "", 12) + f" **{GRADE[lang][g]}**\n")
        o.append("\n".join("- [{}]({}/work/{}/): {} ({})".format(ENTRY[a["id"]][k * 2], SITE, a["id"], ENTRY[a["id"]][k * 2 + 1], day(a["date"], en)) for a in won) + "\n")

    q = "https://github.com/search?q=is%3Apr+is%3Amerged+author%3Awndi1130-dot+-user%3Awndi1130-dot+-user%3Arnlwpql0928-ui&type=pullrequests"
    if en:
        o += ["## Open-source contributions\n", f"[{D['merged_prs']} of my pull requests]({q}) have been merged into {D['merged_repos']} projects. Some of the bug fixes:\n", "| Project | Bug |\n|---|---|"]
    else:
        o += ["## 오픈소스 기여\n", f"오픈소스 프로젝트 {D['merged_repos']}곳에 [PR {D['merged_prs']}건]({q})이 머지됐어요. 그중 버그 수정 몇 가지만 적었어요.\n", "| 프로젝트 | 수정한 내용 |\n|---|---|"]
    o.append("\n".join(f"| [{r.split('/')[1] if r.split('/')[1] != 'rust-sdk' else 'MCP rust-sdk'}](https://github.com/{r}/pull/{num}) | {(ko, e)[k]} |" for r, num, ko, e in PRS) + "\n")

    count = sum(len(t) for _, t in TOOLS)
    o += (["## Tools\n", f"<details>\n<summary>{count} tools I built for myself</summary><br>\n"] if en else ["## 도구\n", f"<details>\n<summary>직접 만들어 쓰는 도구 {count}개</summary><br>\n"])
    for name, items in TOOLS:
        o.append(f"**{name[k]}**\n\n" + "\n".join(f"- [{r}]({ME}/{r}): {(ko, e)[k]}" for r, ko, e in items) + "\n")
    o.append("Performance numbers were measured on my own PC.\n" if en else "성능 수치는 제 PC에서 측정한 값이에요.\n")
    o.append("</details>\n")
    return "\n".join(o)


if __name__ == "__main__":
    (ROOT / "README.md").write_text(page(False), "utf8", newline="\n")
    (ROOT / "README.en.md").write_text(page(True), "utf8", newline="\n")
