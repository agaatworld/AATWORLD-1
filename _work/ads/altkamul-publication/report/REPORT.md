# Altkamul Robotics — Arabic company publication
Redesign of the client's Word file «ملف العدد.docx» · 14 A4 pages · 1 Dec 2026

## 1. Files (folder `FINAL/`)
| File | Content |
|---|---|
| `ALTKAMUL_ROBOTICS_PUBLICATION_CMYK.pdf` | 14 pages, A4 210×297 + 3 mm bleed, TrimBox/BleedBox set, CMYK FOGRA39 (ISO Coated v2), PDF 1.6, all text live and fonts embedded |
| `ALTKAMUL_ROBOTICS_PUBLICATION_RGB.pdf` | Same, RGB master (screen use / printer's own conversion) |
| `PAGES_PNG/PAGE_01…14.png` | Each page at 200 ppi, trim size |
| `SPREADS/SPREAD_01-02 … 13-14.png` | Facing pages in the requested order: odd page on the RIGHT, following page on the LEFT |

Editable source: `design/build.py` (reads the .docx directly; all Arabic copy comes from the file, nothing retyped), `design/pub.css` (design system), `design/publication.html` (generated), `scripts/` (cut-outs, render, export).

## 2. Page plan (what is on each page)
| Page | Side | Content |
|---|---|---|
| 01 | right | Cover: logo, «شركة التكامل للروبوتات», proposition «بيع أو تأجير روبوتات التوصيل وروبوتات الفعاليات», source line «الروبوتات المتقدمة تعيد تعريف الابتكار والكفاءة», hero G1 + Lucki Pro + Vacuum 40 (three categories), section index 01–04 |
| 02 | left | Introduction (source paragraphs 2–3) + contents |
| 03 | right | 01 روبوتات الخدمة والتفاعل · Lucki Pro |
| 04 | left | Ketty Bot |
| 05 | right | Mini · Pepper |
| 06 | left | 02 الروبوتات البشرية والمتقدمة · G1 |
| 07 | right | Go2 |
| 08 | left | 03 التقنيات التفاعلية والمتخصصة · AI Sketch Bot · T-OLED Navigator |
| 09 | right | 04 حلول التنظيف الذاتي · Scrubber 75 |
| 10 | left | Scrubber 50 · Scrubber 50 Pro (second source entry) |
| 11 | right | Phantas |
| 12 | left | Vacuum 40 |
| 13 | right | Sweeper 111 |
| 14 | left | Back cover: logo, «شركة التكامل للروبوتات», ALTKAMUL ROBOTICS, contact details |

Section names (01–04) and product numbers are navigation labels only, following your brief's architecture. No marketing text was written.

## 3. Content completeness — checked by machine against the .docx
The 56 text paragraphs of the Word file were compared character-for-character with the text of the finished pages: **55 appear verbatim, 0 missing**. The 56th is the opening sentence, set on the cover as two typographic lines: «شركة التكامل للروبوتات» and «بيع أو تأجير روبوتات التوصيل وروبوتات الفعاليات». The source's quotation marks and ellipsis are left out there as display punctuation (see correction 1). The embedded logo is used on pages 1 and 14, and all 14 product entries are present. Full table: `report/completeness_table.md`.

## 4. Correction report (NOT applied: the text is printed exactly as supplied. Please approve each one)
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

## 5. Typography report
**Your fonts (29LT Bukra, DIN Next LT Arabic) have NOT been received yet.** As you asked, nothing is substituted silently. The pages currently use clearly declared **interim stand-ins**, set in one place (`design/pub.css`, `--f-display` / `--f-text`):
| Role | Requested | Interim stand-in (open licence, OFL) | Weights used |
|---|---|---|---|
| Display: cover headline, section titles, product names, numbers, labels | **29LT Bukra** | Readex Pro (geometric Arabic/Latin, similar construction) | 300 Light (large numerals), 500, 600, 700 (cover) |
| Text: descriptions, introduction, lists | **DIN Next LT Arabic** | IBM Plex Sans Arabic | 400 body, 500/600 lead phrases |
When you upload the font files, I will check their family names, weights and Arabic coverage, swap the two variables, re-render and re-check every line break. Line lengths will change slightly. The fonts will not be committed to the public repository (licence).

Sizes: cover headline 40 pt · section titles 21 pt + section numbers 58 pt Light · product names 30–50 pt · Arabic product headlines 15.5 pt · body 11.5 pt, line height 1.9, right-aligned (not justified, because browser justification of Arabic leaves gaps without kashida) · labels 7–7.6 pt Latin caps tracked +0.18–0.2 em · page numbers 10 pt. RTL throughout; every Latin model name or number inside Arabic text is wrapped in its own direction-isolated span, so «Lucki Pro», «T-OLED Navigator», «RK-O55-LTPA», «Scrubber 75», «LiDAR» and «RGB» can never reverse.

## 6. Colour palette (60–30–10)
| Role | Name | HEX | Use |
|---|---|---|---|
| 60 % | Warm Porcelain | **#F7F5F0** | every page background |
| 30 % | Soft Mist Grey | **#E8EDF0** | product image fields (with a soft gradient into porcelain), contents panel, Scrubber 50 Pro panel, back-cover contact panel, large background numerals |
| 10 % spot | Altkamul Orange | **#F97218** | cover keyword «بيع أو تأجير», product numbers and rules, section bars, active section in the running header, «15» figure, small navigation dots |
| Ink | Altkamul Charcoal | **#292C31** | all text; 74 % tint for secondary text; 16 % tint for hairlines |
Logo colours sampled from the supplied JPG: orange ≈ #F87115, charcoal ≈ #26292E, so the specified values match. No dark sections, gradients of other hues or extra accent colours are used. Product photos keep their genuine colours.

## 7. Design system
Grid: margins from trim are top 18, bottom 22, outer 16 and binding side 20 mm. The binding is on the left of odd (right-hand) pages and the right of even pages; nothing important sits in the binding zone. Spacing unit 4 mm. Running header: section index 01–04 (current one in orange) + section name + hairline. Footer: page number + orange tick + ALTKAMUL ROBOTICS on the outer edge.
Graphic language (kept subtle): chamfered image fields echoing the hexagonal logo mark · fine crosshair registration marks at field corners · measurement-style dimension lines beside robots (no numbers, so no implied specs) · a faint sensor dot grid · an orange dotted «navigation path» under the cover robots · large light numerals and model marks («G1», «02») in Mist as background typography.
Layouts vary by content, mirrored across spreads. Image left/text right: Lucki Pro, Scrubber 75, Sweeper 111. Image right/text left: Ketty Bot. Two stacked products: Mini/Pepper, AI Sketch Bot/T-OLED, Scrubber 50/50 Pro. Image top/text below: Go2, Phantas. Text top/image below: Vacuum 40, mirroring Phantas. Giant model mark: G1.

## 8. Optional print finishes (proposals only, not simulated)
Soft-touch matte lamination on the cover · spot UV on the logo (cover and back) · selective gloss on the orange keyword and section numbers · light blind emboss of the hexagon mark · paper: 170 gsm silk/matte coated text, 300–350 gsm matte cover.

## 9. Image source & resolution record
| Page | Image | Source | Pixels | Effective ppi in print | Rights |
|---|---|---|---|---|---|
| 01 | altkamul_logo_t | Client ZIP "العلامة التجارية.jpg" (logo), white paper removed by un-multiplying; colours unchanged | 1575x1274 | 911 | Client-supplied - client to confirm rights |
| 01 | g1_official | Unitree official (unitree.com/g1) studio photo, background removed (AI mask) | 546x1580 | 288 | Manufacturer copyright - permission needed |
| 01 | lucki_pro | OrionStar official (us.orionstar.com/lucki-pro) cut-out; same shot as client ZIP, higher resolution | 578x1408 | 321 | Manufacturer copyright - permission needed (client also supplied it) |
| 01 | vacuum_40 | Gausium official V40 v1.6 product card (gausium.com) | 1079x1381 | 531 | Manufacturer copyright - permission needed |
| 03 | lucki_pro | OrionStar official (us.orionstar.com/lucki-pro) cut-out; same shot as client ZIP, higher resolution | 578x1408 | 259 | Manufacturer copyright - permission needed (client also supplied it) |
| 04 | kettybot_yellow | Client ZIP "Ketty Bot.webp" (yellow unit), AI mask, enlarged 2x | 380x976 | 140 (enlarged 2x → 281) ⚠ low | Client-supplied - client to confirm rights |
| 05 | mini_front | Client ZIP "Mini.webp", AI mask, enlarged 2x | 388x1012 | 139 (enlarged 2x → 278) ⚠ low | Client-supplied - client to confirm rights |
| 05 | mini_side | Client ZIP "Mini.webp", AI mask, enlarged 2x | 356x910 | 136 (enlarged 2x → 273) ⚠ low | Client-supplied - client to confirm rights |
| 05 | pepper_1 | Client ZIP "بيبر Pepper.webp", AI mask, enlarged 2x | 284x668 | 145 (enlarged 2x → 290) ⚠ low | Client-supplied - client to confirm rights |
| 05 | pepper_2 | Client ZIP "بيبر Pepper.webp", AI mask, enlarged 2x | 278x668 | 146 (enlarged 2x → 293) ⚠ low | Client-supplied - client to confirm rights |
| 05 | pepper_3 | Client ZIP "بيبر Pepper.webp", AI mask, enlarged 2x | 318x694 | 147 (enlarged 2x → 294) ⚠ low | Client-supplied - client to confirm rights |
| 06 | g1_official | Unitree official (unitree.com/g1) studio photo, background removed (AI mask) | 546x1580 | 238 | Manufacturer copyright - permission needed |
| 07 | go2_official | Unitree official (unitree.com/go2) photo, background removed (AI mask) | 1183x1130 | 244 | Manufacturer copyright - permission needed |
| 08 | ai_sketch_bot | Client ZIP "AI Sketch Bot.webp"; drawn portrait (a woman) removed from the paper; enlarged 2x | 1632x1200 | 247 (enlarged 2x → 494) | Client-supplied - client to confirm rights |
| 08 | toled_a | Client ZIP T-OLED image, AI mask, enlarged 2x | 318x938 | 145 (enlarged 2x → 291) ⚠ low | Client-supplied - client to confirm rights |
| 08 | toled_b | Client ZIP T-OLED image, AI mask, enlarged 2x | 424x946 | 149 (enlarged 2x → 299) ⚠ low | Client-supplied - client to confirm rights |
| 09 | scrubber_75 | Gausium official SC75 product card (gausium.com) | 1325x1981 | 405 | Manufacturer copyright - permission needed |
| 10 | scrubber_50_front | Client ZIP "Scrubber 50.webp", AI mask, enlarged 2x | 550x870 | 150 (enlarged 2x → 300) ⚠ low | Client-supplied - client to confirm rights |
| 10 | scrubber_50_side | Client ZIP "Scrubber 50.webp", AI mask, enlarged 2x | 594x870 | 149 (enlarged 2x → 299) ⚠ low | Client-supplied - client to confirm rights |
| 11 | phantas | Gausium official Phantas v1.3 card (gausium.com); same machine as client ZIP "Phantas.webp" | 1375x1638 | 371 | Manufacturer copyright - permission needed (client also supplied it) |
| 12 | vacuum_40 | Gausium official V40 v1.6 product card (gausium.com) | 1079x1381 | 297 | Manufacturer copyright - permission needed |
| 13 | sweeper_111 | Gausium official Sweeper 111 brochure (front view), background removed | 1876x2502 | 538 | Manufacturer brochure - permission needed |
| 13 | sweeper_111_side | Gausium official Sweeper 111 brochure (side view), background removed | 1576x1451 | 710 | Manufacturer brochure - permission needed |
| 14 | altkamul_logo_t | Client ZIP "العلامة التجارية.jpg" (logo), white paper removed by un-multiplying; colours unchanged | 1575x1274 | 646 | Client-supplied - client to confirm rights |
**Resolution warning.** Eleven placements come from your small ZIP photos: Ketty Bot, Mini ×2, Pepper ×3, T-OLED ×2 and Scrubber 50 ×2 (about 140–150 ppi native). The AI Sketch Bot is at 247 ppi. They were enlarged 2× with high-quality resampling, which gives smooth edges but adds **no real detail**, and are placed at modest sizes. They will look slightly soft in print. Please ask the client or suppliers for originals of at least 1500 px height. No official photo of the **first-generation KettyBot** exists on Pudu's site (only the newer KettyBot Pro), so the client's photo was kept rather than mixing generations. The official T-OLED photos were rejected because their screens show women, and the Wikimedia Pepper photos because they show third-party branding.

Rejected: client «Scrubber 75.webp» (byte-identical to Phantas, so it is the wrong product) · white KettyBot unit (could not be cleanly separated from its white background) · Rent Robots website Pepper (mirrored) · lifestyle photos containing people.

## 10. Print preflight
| Check | Result |
|---|---|
| Page size | 14 pages, 216×303 mm media = 210×297 trim + 3 mm bleed ✔ |
| Boxes | TrimBox / BleedBox on every page ✔ |
| Text | Live vector text, fonts embedded as subsets ✔ (interim fonts, see §5) |
| Safe area | Automated check: no text outside margins or near footer ✔ |
| Colour | CMYK FOGRA39 via Ghostscript; RGB master supplied ✔ |
| Images | Official/hi-res 238–538 ppi ✔ · client photos ~140–150 ppi native ⚠ (see §9) |
| Arabic | RTL, shaping and ligatures by the browser text engine (HarfBuzz) ✔; Latin runs isolated ✔ |
| Standard | PDF 1.6 with transparency. **Not a certified PDF/X-4.** The printer must preflight it or convert it to X-4 in Acrobat/InDesign |
| Specs | The magazine/printer's own specs were not supplied, so **not yet print-ready** until confirmed |

## 11. Needed from you
1. **Font files**: 29LT Bukra and DIN Next LT Arabic (all weights you hold).
2. Answers to the correction table (§4), especially the **email spelling**, KettyBot «humanoid», Scrubber 50 / 50 Pro and the AI Sketch Bot.
3. Higher-resolution photos of Ketty Bot, Mini, Pepper, T-OLED, Scrubber 50 (and Scrubber 50 Pro).
4. Vector logo (AI/EPS/PDF/SVG) if available. The supplied logo is a 2000 px JPG (fine at the sizes used).
5. Permission for the manufacturer photos (Unitree, OrionStar, Gausium).
6. Printer/magazine specs (bleed, profile, binding).
