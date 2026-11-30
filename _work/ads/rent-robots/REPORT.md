# RENT ROBOTS — Two-page A4 magazine advertisement
Project report · 30 Nov 2026

## 1. Deliverables (folder `FINAL/`)
| File | What it is |
|---|---|
| `PAGE_1/RENT_ROBOTS_A4_PAGE_01.pdf` | Page 1, CMYK (FOGRA39 coated), PDF 1.6, 216×303 mm (A4 + 3 mm bleed), TrimBox 210×297, live vector text, fonts embedded |
| `PAGE_1/RENT_ROBOTS_A4_PAGE_01_RGB_master.pdf` | Same page, RGB master (for digital use / printer's own conversion) |
| `PAGE_1/RENT_ROBOTS_A4_PAGE_01.png` | 2480×3509 px, 300 ppi, trim size |
| `PAGE_2/…` | Same set for page 2 |
| `COMBINED/RENT_ROBOTS_TWO_PAGE_MAGAZINE.pdf` | Two separate A4 portrait pages, reading order page 1 → page 2 |
| `PREVIEW/RENT_ROBOTS_TWO_PAGE_SPREAD_PREVIEW.png` | Visual reference only: Arabic order (page 1 on the right) |

Editable source: `design/` (`build.py` holds all text and product data → `page1.html`, `page2.html`, `ad.css`; `render.js` renders; `scripts/export.sh` makes the print files). All text is live type, nothing is a text picture.

## 2. Critical findings (please read first)
1. **The website is broken right now.** `www.rentrobots.ae` resolves to a server that shows a different site ("ameera" / aicharity) with a security certificate for `a.khayr.ae`. Visitors get a browser security warning. The domain's DNS record changed on 29 Nov 2026. The ad prints this website, so fix it before the magazine goes out.
2. **Email address:** you supplied `info@rentrrobots.ae` (double "r"). The company website and search listings use `info@rentrobots.ae`. As instructed, the artwork uses your version exactly. **Please confirm. It is very likely a typo.**
3. **Brand identity:** your zip's logo is **Altkamul Robotics** (orange/charcoal). The website's logo is **RENT ROBOTS** (green wordmark). Evidence: the Rent Robots site lists Altkamul branches and emails, and the logo file's frame is named "Altkamul Altiqani logo", so Rent Robots is an Altkamul brand. As your brief instructs, the ad uses the **Rent Robots identity**. An Altkamul version can be produced quickly if you prefer.
4. **Logo file:** the website's SVG tagline "Redefine Possibilities With Robotics" is live text that does not fit inside its own frame. The ad uses the **wordmark only**, which is authentic vector and untouched. Please send the official vector logo (AI/EPS/PDF) if the tagline is wanted.
5. **No people:** per your instruction, no women (and no people at all) appear in the ad. The drawn portrait (a woman's face) was removed from the AI Sketch Bot photo. Official lifestyle photos showing people, and the official T-OLED photos (their screens show female avatars), were rejected.

## 3. Brand system used
- Colours (sampled from the archived rentrobots.ae CSS and logo): green `#0CA94B` (logo), deep green `#00852C`, ink `#121417`, graphite `#353B43`, warm paper `#F6F5F1`. The orange/cyan palette proposed in the brief is **not** the Rent Robots brand, so it was not used.
- Type: **IBM Plex Sans Arabic** (Arabic, 300–700) + **Poppins** (Latin; the website's own font). Both are open licence (OFL), so embedding is allowed.
- Sizes (large-print rule): page 1 headline 47 pt, subhead 15 pt, band title 27 pt; page 2 headline 29 pt, section heads 12.5 pt, product names 10.2 pt, product lines 9.6 pt, services 10.5 pt, phone/web 14 pt, address 9.6 pt.
- Grid: safe area 12 mm from trim (outer/top/bottom), 15 mm on the binding side. Spacing in 4 mm steps: section gap 5 mm, label → tiles 3 mm, tile → name 2 mm, header blocks 2/4/4/6 mm.

## 4. Product-to-image matching matrix
Rights for all external images: manufacturer copyright, **no licence stated → written permission from the manufacturer or distributor still required**. The client-ZIP images are assumed to be supplied by the advertiser (please confirm they hold the rights).

| Product | Candidates checked | Visual evidence for the match | Selected image | Px / effective ppi in ad | Confidence | Decision |
|---|---|---|---|---|---|---|
| **Lucki Pro** (OrionStar LuckiBot Pro) | ZIP `Lucki Pro.webp`; OrionStar US page (6 images); site cut-outs | 14″ "Hello!" screen, vertical ORIONSTAR branding, 3–4 trays, white side shells. ZIP photo is the same shot as the official 2560×1600 file, downscaled | Official OrionStar `ow001_20230525_ef82b8…png` (large robot only) | 590×1420 → 241 ppi (page 1 hero), 1666 ppi (tile) | High | Selected |
| **Lucki** (OrionStar LuckiBot) | ZIP `Lucki Intelligent.webp`; OrionStar Lucki page | Face screen on a stalk, open frame, grey chassis. Different from Lucki Pro (no side shells, smaller screen) | Official OrionStar `ow001_20220728_5ec6b0…png` | 1038×1569 → 1812 ppi | High | Selected |
| **KettyBot** (Pudu) | ZIP `Ketty Bot.webp`; Pudu KettyBot Pro page | Tall vertical ad screen, round camera ring on head, rear trays = KettyBot **1st generation**. Current Pudu photos show **KettyBot Pro** (eyes on head display), a different generation, so they were not used | ZIP, white unit | 179×444 → 521 ppi | High (model), medium (which generation is offered) | Selected – confirm generation |
| **GreetingBot Mini** (OrionStar) | ZIP `Mini.webp`; OrionStar Mini page | Screen on slim neck, white rounded base. Official cut-out is cropped (top only) | ZIP, right-hand unit | 438×612 → 713 ppi | High | Selected |
| **Pepper** (SoftBank) | ZIP `بيبر Pepper.webp`; site cut-out; SoftBank page | White humanoid, chest tablet reads "pepper" correctly. **Site cut-out is mirrored** (rejected). SoftBank photos all include people (rejected) | ZIP, front view | 152×347 → 405 ppi (small tile) | High | Selected |
| **Unitree G1** | ZIP G1 image; Unitree G1 page (2740 px studio shots) | "UNITREE" chest plate, G1 head and limbs | ZIP, left figure | 464×588 → 685 ppi | High | Selected (official hi-res available for future use) |
| **Unitree Go2** | ZIP `روبوت Go2.webp`; Unitree page | "GO2" and Unitree marks, front LiDAR head; not Go1/B2 | ZIP, view 2 | 351×320 → 370 ppi | High | Selected |
| **AI Sketch Bot** | ZIP only | **Physical** desktop robotic arm with a pen drawing on a card (not software only). Maker/brand **not identified** | ZIP, portrait removed | 816×600 | Medium | Selected – **confirm maker/name** |
| **T-OLED Navigator RK-O55-LTPA** | ZIP; Viperatech page (4 images) | Transparent OLED panel on a pole with wheeled mobile base. Viperatech photos show female avatars → rejected | ZIP, flower screen | 225×488 → 568 ppi | Medium-high | Selected |
| **Scrubber 75** (Gausium) | ZIP `Scrubber 75.webp`; Gausium S75 page | **ZIP file is byte-identical to `Phantas.webp`, so it is mislabelled.** Official S75: steering wheel and operator platform, matching the Arabic copy | Official Gausium `SC75-V4.2-card-1.png` | 1337×1993 → 486 ppi (hero) | High | Selected (ZIP file rejected) |
| **Scrubber 50 / 50 Pro** | ZIP `Scrubber 50.webp`; Gausium spec + "Scrubber 50 Pro" release note | White body with blue trim = original Scrubber 50. Gausium says the 50 Pro has a new exterior/colours, so the photo is **not** the Pro | ZIP, front view | 291×448 → 527 ppi | Medium-high | One card "Scrubber 50" – **confirm which model is offered** |
| **Phantas** (Gausium) | ZIP `Phantas.webp`; Gausium Phantas page | Black compact body, top sensor; matches official card | Official `phantas-v1.3-card.png` | 1387×1650 → 1930 ppi | High | Selected |
| **Vacuum 40** (Gausium) | ZIP `Vacuum 40.webp`; Gausium V40 page | Side brushes, dark top. ZIP shows older trim (blue), official is current v1.6 | Official `40-v1.6-card-1.png` | 1091×1393 → 492 ppi | High (model) | Selected – confirm generation |
| **Sweeper 111** (Gausium) | ZIP `Sweeper 111.webp`; Gausium spec/brochure | "SWEEPER 111" printed on body, side brushes, wheel; heavy-duty indoor/outdoor | ZIP, side view | 383×394 → 460 ppi | High | Selected |

Contact sheets: `ASSET_RESEARCH/PRODUCT_CONTACT_SHEETS/` (01 client ZIP, 02 Rent Robots site, 03–05 official manufacturers). Comparisons: `ASSET_RESEARCH/PRODUCT_COMPARISONS/`. Inventories: `ASSET_RESEARCH/SOURCE_AND_PERMISSION_RECORDS/ASSET_INVENTORY.csv`, `OFFICIAL_IMAGES_INVENTORY.csv`, `OFFICIAL_IMAGE_SOURCES.csv` (453 official images with source URL, size, access date, permission status).

## 5. Claims verification (what is printed)
| Product | Arabic source claim | Check (official source) | In the ad |
|---|---|---|---|
| Lucki Pro | حمل حتى 15 كجم في كل طبقة | **Verified**: OrionStar "single-layer loading capacity of up to 15 Kg" | "حتى 15 كغ لكل صينية" |
| Lucki Pro | يتعرّف على الأطباق ويوصلها تلقائياً | Not stated by OrionStar | Not printed |
| KettyBot | روبوت … شبيه بالبشر | **Contradicted**: Pudu calls it a delivery & reception robot with an 18.5″ ad display | "توصيل واستقبال مع شاشة إعلانية" |
| GreetingBot Mini | شاشة تفاعلية كبيرة | **Verified**: 14-inch FHD | "استقبال وإرشاد بشاشة 14 بوصة" |
| Mini | ترحيب حتى في البيئات الصاخبة | Partly: OrionStar gives 97 % speech recognition at 75 dB, not greeting in noise | Not printed |
| G1 | مرونة تفوق القدرات البشرية | Unitree marketing wording ("flexibility beyond ordinary people") | Not printed; "روبوت بشري للتعليم والبحث" (verified use case) |
| Go2 | تقنيات صناعية / مراقبة (website) | Surveillance claim not verified | Neutral: "روبوت رباعي الأرجل للبيئات المعقدة" |
| T-OLED | شاشة OLED شفافة بمسارات قابلة للتخصيص | Verified 55″ transparent OLED, customisable routes | "شاشة OLED شفافة متنقلة للمعارض" |
| Scrubber 75 | أكثر من 20 مستشعراً | **Verified** (Gausium) | Not printed (space) |
| Scrubber 75 | تقنية "تورنادو"، فرشاة بإزاحة جانبية | **Not found** on Gausium pages | Not printed |
| Scrubber 50 | شحن وتعبئة تلقائية | Workstation accessory exists; check configuration | Not printed; "غسيل ذاتي للأرضيات بالذكاء الاصطناعي" |
| Phantas | أربعة أنماط تنظيف | **Verified**: vacuum, sweep, scrub, dust-mop | "تنظيف مدمج بأربعة أوضاع" |
| Vacuum 40 | للسجاد والأرضيات الصلبة | **Verified** | "شفط ذاتي للسجاد والأرضيات" |
| Sweeper 111 | تفريغ ذاتي، ليدار بعيد المدى | Verified: auto-dumping, 3D/2D LiDAR, indoor & outdoor | "كنس ذاتي داخلي وخارجي" |
| Services | Rent daily/weekly, purchase, free demo, setup, delivery anywhere in UAE, support & training, site engineer, AMC | From rentrobots.ae (archive Jan–Mar 2025) and altkamul.ae (rent & lease) | 8 services listed. **"Free demo" must be confirmed as still active** |

Prices (AED 8,750/week, AED 250 transport, AED 350/day engineer, AMC AED 5,000+VAT, "Save 15%") were found on the archived site but **not printed** (they may be outdated).

## 6. Rejected images (kept in `ASSET_RESEARCH/REJECTED_IMAGES/`)
- `Scrubber 75.webp` (ZIP): identical file to Phantas, wrong product.
- Site `Pepper.webp`: mirrored (tablet text reversed).
- Site "Rent or Purchase" scene images (Lucki Pro, Lucki, Mini, Pepper, 1012×740): low-quality composites.
- Official Mini cut-out `ow001_20220714_756ea…`: cropped (top half only).
- Viperatech T-OLED photos: screens show women.
- All official lifestyle/case photos with people (SoftBank Pepper, Gausium cases, OrionStar showroom): people / women.

## 7. Print specification & preflight
| Check | Result |
|---|---|
| Trim size | 210×297 mm each page, 2 separate pages (no A3) ✔ |
| Bleed | 3 mm all sides (artboard 216×303 mm); BleedBox/TrimBox set ✔ |
| Safe area | All text ≥ 12 mm inside trim (15 mm on the binding side) ✔ |
| Fonts | Embedded subsets, IBM Plex Sans Arabic + Poppins ✔ |
| Text | Live vector, Arabic shaped RTL, Latin names isolated (no reversal) ✔ |
| Colour | CMYK converted with FOGRA39 (ISO Coated v2) via Ghostscript ✔ · RGB master also supplied |
| Images | Lowest effective resolution 241 ppi (Lucki Pro hero, 150 mm tall); all others ≥ 370 ppi ✔ (241 is acceptable for magazine offset; 300 would need a larger original from OrionStar) |
| PDF standard | PDF 1.6 with transparency. **Not certified PDF/X-4**: please have the printer preflight, or convert to PDF/X-4 in Acrobat/InDesign. A Ghostscript PDF/X-3 attempt flattened the text into a picture, so it was rejected |
| Size note | Page size is 215.9×303.0 mm (0.1 mm rounding by the renderer); within normal tolerance |
| Not yet done | The magazine's own ad specs (bleed, colour profile, page order) were not supplied. **Do not call it print-ready until the printer confirms** |

## 8. Questions to confirm
1. Email: `info@rentrrobots.ae` (as supplied) or `info@rentrobots.ae` (website)?
2. Fix the website (currently showing another site with a security warning).
3. Brand: Rent Robots (used) or Altkamul Robotics? Official vector logo with tagline?
4. Is the free demonstration still offered?
5. KettyBot: 1st generation (photo) or the current KettyBot Pro?
6. Scrubber 50 or Scrubber 50 Pro (the supplied copy names both; one card shown)?
7. Vacuum 40: older (blue trim) or current v1.6 model?
8. AI Sketch Bot: manufacturer and official name?
9. Image rights: written permission for the manufacturer photos (OrionStar, Gausium), or the advertiser's confirmation that they may use them.
10. Magazine's technical ad specs and page placement (right/left page).
