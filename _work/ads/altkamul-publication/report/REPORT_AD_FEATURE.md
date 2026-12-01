# Altkamul Robotics — 8-page advertising feature (inside an existing magazine)
Built from the client's Word file «ملف العدد.docx», with every text read directly from the file · 1 Dec 2026

## 1. What changed from the previous version
- **This is now an advertising feature, not a magazine.** There is no cover, back cover, contents page, section dividers, running heads or page numbers. Page 1 is the opening advertisement and page 8 ends with the contact details built into the layout.
- **14 pages became 8**: two products per page, each photo directly beside its full description.
- **Bigger type**: headline 40 pt · intro lead 19 pt · intro text 14 pt · product names 24 pt · product headlines 17 pt · **body 13.5 pt** (line height 1.72) · contact details 14 pt. No thin weights: body is Regular, headlines Medium/SemiBold/Bold.
- **Tighter margins**: 12 mm top, bottom and outer edges, 14 mm on the binding side, 6 mm gutters. Every page fills its live area exactly (automated check: 0 mm overflow on all 8 pages).
- **Larger photos** on pale mist "stages" with angled corners, natural contact shadows and fine registration ticks. Stage sizes vary with each photo's quality and the text length.
- A small brand line on pages 2–8 (logo, «شركة التكامل للروبوتات», ALTKAMUL ROBOTICS) identifies the advertiser on every page.

## 2. Page plan (facing pages: odd on the right, even on the left)
| Page | Content |
|---|---|
| 1 | Logo · «شركة التكامل للروبوتات» · headline «بيع أو تأجير / روبوتات التوصيل / وروبوتات الفعاليات» · introduction (both source paragraphs) · G1 + Lucki Pro photo · **Lucki Pro** full text |
| 2 | **Ketty Bot** · **Mini** (two columns, photo above text) |
| 3 | **G1** (large photo beside text) · **Pepper** |
| 4 | **Go2** (wide photo, text in two columns) · **AI Sketch Bot** |
| 5 | **T-OLED Navigator** · **Scrubber 75** |
| 6 | **Scrubber 50** photo strip · Scrubber 50 and **Scrubber 50 Pro** texts side by side (the Pro has no photo of its own, flagged) |
| 7 | **Phantas** · **Vacuum 40** (two columns) |
| 8 | **Sweeper 111** · contact panel: logo, شركة التكامل للروبوتات / ALTKAMUL ROBOTICS, telephone, email, web, address |

**Completeness:** all 56 text paragraphs of the Word file are placed and none are missing (checked by the build script). The opening sentence is set as the page-1 headline; all other paragraphs are verbatim.

## 3. Correction report (NOT applied: the text is printed exactly as supplied. Please approve each one)
| # | Where | Source text | Issue | Suggested correction |
|---|---|---|---|---|
| 1 | Opening line | شركة “ التكامل للروبوتات “... | Spaces inside the quotation marks; both marks are opening marks “ “; the ellipsis is attached | شركة «التكامل للروبوتات»… |
| 2 | Intro paragraph | و روبوتات الفعاليات...للفنادق | Space after «و» (should be joined); no space around «...» | وروبوتات الفعاليات… للفنادق |
| 3 | Ketty Bot | «روبوتًا متطورًا شبيهًا بالبشر» | **Technical:** KettyBot is a delivery & reception robot with an advertising screen (Pudu), not humanoid | e.g. «روبوت توصيل واستقبال مزوّد بشاشة إعلانية» (client to decide) |
| 4 | Lucki Pro | «التعرف على الأطباق وتوصيلها تلقائياً» | Not stated by OrionStar (15 kg per tray **is** confirmed) | Keep or soften; client to confirm |
| 5 | Pepper | «والإجابة على الاستفسارات» | Grammar: الإجابة **عن** | والإجابة عن الاستفسارات |
| 6 | Go2 | «روبوت صناعي فائق القدرة» | Unitree presents Go2 as a quadruped for research/consumer use; «صناعي» is questionable | client to confirm |
| 7 | Scrubber 75 | تقنية «تورنادو» (Tornado)، رأس فرشاة بإزاحة جانبية | Not found on Gausium's Scrubber 75 pages (20+ sensors, steering wheel **are** confirmed) | client to confirm with supplier |
| 8 | Scrubber 50 ×2 | Two entries share the heading «Scrubber 50», sub-heading and first paragraph; only the second's description names «Scrubber 50 Pro» | Duplicate or naming error | Shown as **Scrubber 50** (with the client photo) and **Scrubber 50 Pro** (text only, no photo duplicated). Client to confirm both models are offered, or remove one |
| 9 | Scrubber 50 Pro | Photo supplied shows the original white/blue Scrubber 50 | Gausium's 50 Pro has a new exterior | Provide a Scrubber 50 Pro photo |
| 10 | Vacuum 40 | «بأقل قدر من الضجيج» | Low noise not stated by Gausium | client to confirm |
| 11 | AI Sketch Bot | Described as a tool turning ideas, images **or texts** into drawings | The supplied photo shows a physical robot arm drawing with a pen; maker/name not identified | client to confirm the product |
| 12 | T-OLED | «عمر البطارية الطويل» | Battery figures in the supplier sheet are incomplete (TBD fields) | client to confirm |
| 13 | Missing product | — | The ZIP contains a photo of **Lucki** (standard), but the .docx has no Lucki text | Not added (no invented content). Send text if wanted |
| 14 | Email | info@rentrrobots.ae | Double «r». The website uses info@rentrobots.ae | **Confirm before print** (printed as supplied) |
| 15 | Website | www.rentrobots.ae | Showing another company's site with a security warning (as of 30 Nov) | Fix before print |
| 16 | Lucki Pro | «يتميز هذا الروبوت -المزود … المتطورة- بقدرته» | Hyphens used as dashes, attached to words | « — المزود … المتطورة — » |

## 4. Typography
**The 29LT Bukra and DIN Next LT Arabic files have still not been received.** Interim stand-ins: Readex Pro (display) and IBM Plex Sans Arabic (text), both open licence. Swapping is two lines in `design/ad.css` (`--f-display`, `--f-text`). After the swap every page will be re-rendered and its fit re-checked, because Bukra/DIN have different widths. Arabic is right-to-left with full shaping. Every English model name and number is direction-isolated and **cannot break across lines** (e.g. «Vacuum 40», «RK-O55-LTPA», «Sweeper 111»).

## 5. Colour palette (60–30–10)
| Role | Name | HEX | Use |
|---|---|---|---|
| 60 % | Warm Porcelain | **#F7F5F0** | every page background |
| 30 % | Soft Mist Grey | **#E8EDF0** | product image fields (with a soft gradient into porcelain), contents panel, Scrubber 50 Pro panel, back-cover contact panel, large background numerals |
| 10 % spot | Altkamul Orange | **#F97218** | cover keyword «بيع أو تأجير», product numbers and rules, section bars, active section in the running header, «15» figure, small navigation dots |
| Ink | Altkamul Charcoal | **#292C31** | all text; 74 % tint for secondary text; 16 % tint for hairlines |
Logo colours sampled from the supplied JPG: orange ≈ #F87115, charcoal ≈ #26292E, so the specified values match. No dark sections, gradients of other hues or extra accent colours are used. Product photos keep their genuine colours.

## 6. Photo resolution in this version
| Page | Image | Pixels | Effective ppi | Note |
|---|---|---|---|---|
| 1 | altkamul_logo_t | 1575x1274 | 800 | OK |
| 1 | g1_official | 546x1580 | 318 | OK |
| 1 | lucki_pro | 578x1408 | 303 | OK |
| 2 | altkamul_logo_t | 1575x1274 | 2908 | OK |
| 2 | kettybot_yellow | 380x976 | 129 (enlarged 2x) | ⚠ soft - original needed |
| 2 | mini_side | 356x910 | 138 (enlarged 2x) | ⚠ soft - original needed |
| 2 | mini_front | 388x1012 | 145 (enlarged 2x) | ⚠ soft - original needed |
| 3 | altkamul_logo_t | 1575x1274 | 2965 | OK |
| 3 | g1_official | 546x1580 | 300 | OK |
| 3 | pepper_2 | 278x668 | 115 (enlarged 2x) | ⚠ soft - original needed |
| 3 | pepper_1 | 284x668 | 114 (enlarged 2x) | ⚠ soft - original needed |
| 3 | pepper_3 | 318x694 | 115 (enlarged 2x) | ⚠ soft - original needed |
| 4 | altkamul_logo_t | 1575x1274 | 2908 | OK |
| 4 | go2_official | 1183x1130 | 326 | OK |
| 4 | ai_sketch_bot | 1632x1200 | 263 (enlarged 2x) | OK |
| 5 | altkamul_logo_t | 1575x1274 | 2965 | OK |
| 5 | toled_a | 318x938 | 141 (enlarged 2x) | ⚠ soft - original needed |
| 5 | toled_b | 424x946 | 146 (enlarged 2x) | ⚠ soft - original needed |
| 5 | scrubber_75 | 1325x1981 | 449 | OK |
| 6 | altkamul_logo_t | 1575x1274 | 2908 | OK |
| 6 | scrubber_50_front | 550x870 | 113 (enlarged 2x) | ⚠ soft - original needed |
| 6 | scrubber_50_side | 594x870 | 112 (enlarged 2x) | ⚠ soft - original needed |
| 7 | altkamul_logo_t | 1575x1274 | 2965 | OK |
| 7 | phantas | 1375x1638 | 415 | OK |
| 7 | vacuum_40 | 1079x1381 | 350 | OK |
| 8 | altkamul_logo_t | 1575x1274 | 911 | OK |
| 8 | sweeper_111 | 1876x2502 | 424 | OK |

The official manufacturer photos are **300–450 ppi** (G1, Lucki Pro, Go2, Scrubber 75, Phantas, Vacuum 40, Sweeper 111). The client's small photos are **~110–145 ppi** even after a 2× high-quality enlargement: Ketty Bot, Mini, Pepper, T-OLED and Scrubber 50. They will print visibly soft at these larger sizes. **Please obtain originals of at least 1500 px height**, or I can reduce those photos. No women or people appear anywhere; the portrait sketch was removed from the AI Sketch Bot photo.

## 7. Preflight
| Check | Result |
|---|---|
| Pages | 8 × A4 portrait (210×297 trim + 3 mm bleed), TrimBox/BleedBox set ✔ |
| No magazine structure | No cover, back cover, contents, dividers or page numbers ✔ |
| Text | Live vector, fonts embedded (interim fonts) ✔ |
| Fit | All pages fill the live area exactly, 0 mm overflow ✔ |
| Colour | CMYK FOGRA39 (Ghostscript) + RGB master ✔ |
| Standard | PDF 1.6, **not certified PDF/X-4**: printer to preflight or convert ⚠ |
| Print-ready? | **No.** Waiting for: your fonts, email confirmation, sharper client photos, and the magazine's ad specs |

## 8. Files
`FINAL_AD/ALTKAMUL_ROBOTICS_AD_FEATURE_CMYK.pdf` · `…_RGB.pdf` · `PAGES_PNG/PAGE_01–08.png` (200 ppi) · `SPREADS/SPREAD_01-02 … 07-08.png` · source: `design/build_ad.py`, `design/ad.css`, `scripts/`.
