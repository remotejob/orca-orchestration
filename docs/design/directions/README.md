# Three visual directions

**Chosen: B, «Маршрут»** (by the owner, 29 December 2026). A and C were not chosen and are kept as they
were when the choice was made. The site is not built from these files.

![Overview: A on the left, B in the middle, C on the right](screenshots/overview.png)

Every direction shows the same real content: the home page and the `ai-agents-in-go` case study.

| | A. «Чертёж» (drawing) | B. «Маршрут» (route) | C. «Журнал» (magazine) |
| --- | --- | --- | --- |
| Idea | An engineering drawing: frame, title block, numbered parts | Station signs: one line runs through the page, each section is a stop | A popular-science magazine: contents on the cover, terms explained in the margin |
| First screen | Name, a working diagram, key facts, CV, contact | Role, then four large signs: projects, experience, CV, contact | Role, CV, contact and, on desktop, all five projects |
| Architecture diagram | Precise, with numbered parts and a parts list | The agent's loop as a ring line | Five illustrated steps |
| Type | Sofia Sans, Sofia Sans Condensed | Golos Text | Literata (serif) |
| Colour | Blue ink on pale blue | Deep green and yellow on white | Yellow and dark violet |
| Themes | Light, and dark as a blueprint | One theme | Light and dark |

## Recommendation: B, «Маршрут» (chosen)

The first readers are recruiters with a minute to spare. B is the only one whose first screen, on a
phone too, is a set of plain signs to what they need: projects, experience, CV, contact. It has one
obvious main action, and a non-engineer needs no technical vocabulary to use it.

If technical credibility matters more to you than speed for recruiters, choose A. If you plan to write
longer texts, choose C.

## Strengths and trade-offs

**A. «Чертёж»** (not chosen)
- Note: its desktop home page resembles bazukin.dev, see [below](#how-the-files-were-made).
- Strengths: looks most like engineering work. The diagram is the main image, and the experience scale
  shows how long each job lasted.
- Trade-offs: the most technical of the three, so a recruiter may find the first diagram hard to read.
  Dense tables. Sofia Sans draws Bulgarian letterforms by default; the Russian ones appear only when the
  page declares `lang="ru"` and the font file keeps its `locl` feature. The mockups do both.

**B. «Маршрут»** (chosen)
- Strengths: fastest to find things, large touch targets, strongest on a phone. The line gives the site
  something to remember without a photo or illustrations.
- Trade-offs: one theme only. Less room for technical detail on the first screen. The line must stay
  aligned on every page, which takes care in the build. The green and yellow are strong and will define
  the site's character.

**C. «Журнал»** (not chosen)
- Strengths: the best for reading. Terms are explained beside the text, and the diagram is the easiest
  to understand without technical knowledge.
- Trade-offs: the least technical look. Yellow covers a large area. Each case study needs its own
  drawings. On a phone the menu and language switch come after the cover.

## Screenshots

Full page, in `screenshots/`. Names are `<direction>_<page>_<width>[_dark].png`.

| Page | A | B | C |
| --- | --- | --- | --- |
| Home, 1280 | [light](screenshots/a-chertezh_home_1280.png), [dark](screenshots/a-chertezh_home_1280_dark.png) | [light](screenshots/b-marshrut_home_1280.png) | [light](screenshots/c-zhurnal_home_1280.png), [dark](screenshots/c-zhurnal_home_1280_dark.png) |
| Home, 390 | [light](screenshots/a-chertezh_home_390.png), [dark](screenshots/a-chertezh_home_390_dark.png) | [light](screenshots/b-marshrut_home_390.png) | [light](screenshots/c-zhurnal_home_390.png), [dark](screenshots/c-zhurnal_home_390_dark.png) |
| Case study, 1280 | [light](screenshots/a-chertezh_case_1280.png), [dark](screenshots/a-chertezh_case_1280_dark.png) | [light](screenshots/b-marshrut_case_1280.png) | [light](screenshots/c-zhurnal_case_1280.png), [dark](screenshots/c-zhurnal_case_1280_dark.png) |
| Case study, 390 | [light](screenshots/a-chertezh_case_390.png), [dark](screenshots/a-chertezh_case_390_dark.png) | [light](screenshots/b-marshrut_case_390.png) | [light](screenshots/c-zhurnal_case_390.png), [dark](screenshots/c-zhurnal_case_390_dark.png) |
| English home, 1280 | [light](screenshots/a-chertezh_home-en_1280.png) | [light](screenshots/b-marshrut_home-en_1280.png) | [light](screenshots/c-zhurnal_home-en_1280.png) |
| English home, 390 | [light](screenshots/a-chertezh_home-en_390.png) | [light](screenshots/b-marshrut_home-en_390.png) | [light](screenshots/c-zhurnal_home-en_390.png) |

## Text that may change

- Texts come from `docs/content/` and are shortened to fit. The site uses the current texts from there.
- `gpu-homelab-use` replaced `cef-classification-agent` after the choice. B shows the final five
  projects; A, C and the overview still show the old list. All project rows link to the one case study
  that was mocked up.
- The short notes in the margins of C, apart from «AI-агент» and «Контекст», are written for the mockup.
- Skills are a selection of six per group; «Все навыки» would lead to the full list.
- There is no photo. If one appears, it fits beside the name in A, under the lead text in B, and in the
  empty upper part of the cover in C.

## Fonts

All under the SIL Open Font License 1.1, cut down to Latin and Cyrillic. Source: the Google Fonts
repository.

| File in `fonts/` | Used in | Licence text |
| --- | --- | --- |
| `SofiaSans.woff2`, `SofiaSansCondensed.woff2` | A | `OFL-SofiaSans.txt` |
| `GolosText.woff2` | B | `OFL-GolosText.txt` |
| `Literata.woff2` | C | `OFL-Literata.txt` |

## Colours and contrast

WCAG 2.2 AA asks for 4.5:1 for normal text and 3:1 for large text and meaningful graphics. Calculated by
`contrast.py` from the colours in the mockups.

| Direction | Use | Colour | Background | Ratio |
| --- | --- | --- | --- | --- |
| A light | text | `#12264A` | `#F2F6FB` | 13.8:1 |
| A light | secondary text | `#42587F` | `#F2F6FB` | 6.6:1 |
| A light | role, numbers, lines | `#2C5AA0` | `#F2F6FB` | 6.3:1 |
| A light | diagram text | `#12264A` | `#DCE7F6` | 12.0:1 |
| A light | diagram notes | `#42587F` | `#DCE7F6` | 5.7:1 |
| A light | buttons | `#FFFFFF` | `#1B4A94` | 8.6:1 |
| A dark | text | `#F1F6FD` | `#10305F` | 12.0:1 |
| A dark | secondary text | `#C3D5EF` | `#10305F` | 8.7:1 |
| A dark | role, numbers, lines | `#9FC0EC` | `#10305F` | 7.0:1 |
| A dark | diagram text | `#F1F6FD` | `#1C427A` | 9.2:1 |
| A dark | diagram notes | `#C3D5EF` | `#1C427A` | 6.7:1 |
| A dark | buttons | `#10305F` | `#F1F6FD` | 12.0:1 |
| B light | text on green | `#FFFFFF` | `#0B4A3B` | 10.2:1 |
| B light | secondary on green | `#CFE6DC` | `#0B4A3B` | 7.8:1 |
| B light | signs | `#FFFFFF` | `#0F5D4A` | 7.8:1 |
| B light | sign notes | `#CFE6DC` | `#0F5D4A` | 6.0:1 |
| B light | CV and contact buttons | `#0C241D` | `#FFCB2E` | 10.8:1 |
| B light | text | `#0C241D` | `#FFFFFF` | 16.3:1 |
| B light | secondary text | `#41594F` | `#FFFFFF` | 7.6:1 |
| B light | skill years | `#0C241D` | `#E9F2EE` | 14.3:1 |
| B light | line on green | `#FFCB2E` | `#0B4A3B` | 6.7:1 |
| C light | text | `#2C1733` | `#FBF9FC` | 15.7:1 |
| C light | secondary text | `#66506E` | `#FBF9FC` | 6.8:1 |
| C light | links | `#6A2C7E` | `#FBF9FC` | 8.8:1 |
| C light | text on yellow | `#2C1733` | `#EFB93A` | 9.1:1 |
| C light | diagram text | `#2C1733` | `#EFE6F2` | 13.5:1 |
| C light | diagram notes | `#66506E` | `#EFE6F2` | 5.9:1 |
| C light | footer | `#FFFFFF` | `#4B2458` | 12.4:1 |
| C dark | text | `#F4ECF6` | `#221127` | 15.4:1 |
| C dark | secondary text | `#CDB9D4` | `#221127` | 9.8:1 |
| C dark | links | `#F3C963` | `#221127` | 11.3:1 |
| C dark | text on yellow | `#2C1733` | `#EFB93A` | 9.1:1 |
| C dark | diagram text | `#F4ECF6` | `#351D3D` | 13.0:1 |
| C dark | diagram notes | `#CDB9D4` | `#351D3D` | 8.2:1 |
| C dark | footer | `#2C1733` | `#EFB93A` | 9.1:1 |

In B the yellow line on white is below 3:1. It is decoration: the stops on it have dark outlines, and
the headings carry the meaning. Thin rules between rows are also decoration.

## How the files were made

Throwaway files, not connected to the Astro build. `python3 build.py` writes the HTML pages from
`content.py` and one script per direction. `shots.mjs` captures them in Chrome through Playwright at 390
and 1280 px; it also reports horizontal overflow, small link targets and fonts that did not load.

The directions come from the brief and `PRODUCT.md`. bazukin.dev was not viewed as rendered while they
were made: it needs JavaScript, and only its page title and demo notice were read. The reviewer compared
them afterwards and found likenesses to weigh when choosing:

- **A resembles bazukin.dev on the desktop home page:** a two-line condensed navy name with a coloured
  role line, a pale background, and an experience timeline drawn to scale.
- **B uses the same text typeface,** Golos Text, with a different layout.

Nothing was copied. If A is chosen, its home page should be moved further from the reference.

The reviewer's automated accessibility check and the overflow found in B and C at 320 px are in the
Milestone 1 review; the site built in Milestone 2 passes both checks, the mockups were not changed. Not checked by the author: screen readers,
keyboard use, browsers other than Chrome.
