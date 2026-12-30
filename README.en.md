<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-en-dark.svg"><img src="assets/hero-en-light.svg" width="100%" alt="Seokhwan An. When I need something, I build it. A swallow drawn with vertical bars."></picture></p>

I'm a third-year business student at Jeonbuk National University in Korea. Programming isn’t my major, but when I need something I build it, mostly in Rust. Gwijebi, the red-rumped swallow, is my one-person team name for competitions. The bird builds its nest under the eaves, one pellet of mud at a time.

[Portfolio (Korean)](https://wndi1130-dot.github.io/) · [Blog (Korean)](https://wndi1130-dot.github.io/blog/) · [Threads](https://www.threads.com/@wndi1130) · [X](https://x.com/rnlwpql1234) · [한국어](README.md)

## Selected work

<a href="https://github.com/wndi1130-dot/archos"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-archos-en-dark.svg"><img src="assets/card-archos-en-light.svg" width="412" alt="ArchOS. Finds why a building’s cost changed and puts it on the drawing, on one A4 page"></picture></a>
<a href="https://github.com/rnlwpql0928-ui/shutout"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-shutout-en-dark.svg"><img src="assets/card-shutout-en-light.svg" width="412" alt="Shut Out. Counts who a drug’s label covers but its trials would have turned away"></picture></a>
<a href="https://github.com/wndi1130-dot/night-relay"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-night-relay-en-dark.svg"><img src="assets/card-night-relay-en-light.svg" width="412" alt="NIGHT RELAY(First Prize). Scan your receipt to ask the next bar for. a table If it says no, the next one is asked"></picture></a>
<a href="https://github.com/wndi1130-dot/ansim-ieum-demo"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-ansim-ieum-en-dark.svg"><img src="assets/card-ansim-ieum-en-light.svg" width="412" alt="Ansim Rhythm Ieum. Reads the daily rhythm of an older person living alone, with sensors and no camera"></picture></a>
<a href="https://github.com/rnlwpql0928-ui/kr-law-atlas"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-law-atlas-en-dark.svg"><img src="assets/card-law-atlas-en-light.svg" width="412" alt="Korean Law Atlas. A map of how Korean statutes cite each other, and where a citation is broken"></picture></a>
<a href="https://github.com/wndi1130-dot/boteye"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-boteye-en-dark.svg"><img src="assets/card-boteye-en-light.svg" width="412" alt="BotEye. Shows how much of your site an AI crawler can read when it doesn’t run JavaScript"></picture></a>

These run in the browser, nothing to install: [ArchOS](https://wndi1130-dot.github.io/archos/) · [Shut Out](https://rnlwpql0928-ui.github.io/shutout/) · [NIGHT RELAY](https://night-relay-893737404072.asia-northeast3.run.app) · [Ansim Rhythm Ieum](https://wndi1130-dot.github.io/ansim-ieum-demo/) · [Korean Law Atlas](https://rnlwpql0928-ui.github.io/kr-law-atlas/) · [Terms Radar](https://terms-radar-2026.vercel.app)

## Before and after

<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench-en-dark.svg"><img src="assets/bench-en-light.svg" width="100%" alt="Bar chart of before and after. Characters an AI had to read: 21,116 to 95, Scoring one long text: 99.7 ms to 1.1 ms, Sending 102 files: 496 ms to 113 ms, Fetching contest listings: 8.2 s to 1.98 s, Checking Hangul documents: 28m 3s to 9m 5s, Status bar memory: 175 MB to 104 MB."></picture></p>

Gray is before, amber is after. I measured all of these on my own PC, so expect different numbers on yours. From top to bottom they come from [gui-token-diet](https://github.com/wndi1130-dot/gui-token-diet), [mcp-a2a-rust-bridge](https://github.com/wndi1130-dot/mcp-a2a-rust-bridge), [pocket-compute](https://github.com/wndi1130-dot/pocket-compute), [moa](https://github.com/wndi1130-dot/moa), [hancom-visual-qa-accelerator](https://github.com/wndi1130-dot/hancom-visual-qa-accelerator), [codex-notch](https://github.com/wndi1130-dot/codex-notch).

## Fixes in other people's projects

So far [22 of my pull requests](https://github.com/search?q=is%3Apr+is%3Amerged+author%3Awndi1130-dot+-user%3Awndi1130-dot+-user%3Arnlwpql0928-ui&type=pullrequests) have been merged into 13 projects (as of December 30, 2026).

| Project | What was wrong |
|---|---|
| [nushell](https://github.com/nushell/nushell/pull/20381) | The config explorer counted bytes instead of characters |
| [modelcontextprotocol/rust-sdk](https://github.com/modelcontextprotocol/rust-sdk/pull/1786) | The streaming client choked on lines the spec allows |
| [skim](https://github.com/skim-rs/skim/pull/1263) | Fuzzy matches came back with the wrong start position |
| [ouch](https://github.com/ouch-org/ouch/pull/1188) | It crashed on RAR names ending in a letter like é |

## Tools

**Working with AI agents**

- [agent-harness-rs](https://github.com/wndi1130-dot/agent-harness-rs): stops a risky agent command before it runs, and watches the job until it finishes
- [codex-notch](https://github.com/wndi1130-dot/codex-notch): a strip at the top of the Windows screen showing what each AI is doing and which one is waiting for me
- [deepbug](https://github.com/wndi1130-dot/deepbug): looks for bug candidates in large open-source repos and throws out the false alarms
- [open-onto](https://github.com/wndi1130-dot/open-onto): keeps every claim tied to its evidence and points out the ones with none
- [mcp-a2a-rust-bridge](https://github.com/wndi1130-dot/mcp-a2a-rust-bridge): one feature, callable over two agent protocols
- [gui-token-diet](https://github.com/wndi1130-dot/gui-token-diet): instructions that get an AI to read the part of the screen it needs instead of all of it
- [poteto-playbook](https://github.com/wndi1130-dot/poteto-playbook): turns the mistakes I keep repeating into rules and tests
- [blender-aaa-art-loop](https://github.com/wndi1130-dot/blender-aaa-art-loop): a routine for checking a 3D model against its reference before exporting

**On my PC and phone**

- [moa](https://github.com/wndi1130-dot/moa): pulls contest and hackathon listings from 18 sites and shows each one from sign-up to results on a single line
- [phone-bridge](https://github.com/wndi1130-dot/phone-bridge): sends text, photos and files between Android and Windows with no cloud in between
- [refclip](https://github.com/wndi1130-dot/refclip): saves reference images and videos from the web at original quality
- [chalkak-pdf](https://github.com/wndi1130-dot/chalkak-pdf): photographs a sheet of paper, straightens it and saves a PDF
- [pocket-compute](https://github.com/wndi1130-dot/pocket-compute): puts the old Android phone in my drawer to work on compute jobs
- [github-ko-turbo](https://github.com/wndi1130-dot/github-ko-turbo): shows GitHub menus and prose in Korean and leaves the code alone
- [hancom-visual-qa-accelerator](https://github.com/wndi1130-dot/hancom-visual-qa-accelerator): checks the structure of Hangul documents before anyone opens them

**Data and verification**

- [thermo-core](https://github.com/wndi1130-dot/thermo-core): catches future data leaking into trading backtests
- [univ-ai-models-atlas](https://github.com/wndi1130-dot/univ-ai-models-atlas): 210 open AI models from universities and labs, searchable by size and use
- [same-sign](https://github.com/wndi1130-dot/same-sign): a collection of signs whose print and braille disagree

## Awards

Twelve so far. The top one was a grand prize for a way to protect electrical panels in dusty, damp livestock barns (2026 Jeonbuk Idea Competition). NIGHT RELAY won First Prize at the 2026 Seoul night economy hackathon, and a proposal on how social-enterprise purchasing is measured won First Prize in a national student contest. The rest are in the [portfolio](https://wndi1130-dot.github.io/), with pictures.
