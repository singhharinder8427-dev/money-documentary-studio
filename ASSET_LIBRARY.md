# Dirty Dollar - ASSET LIBRARY (named, reusable across videos)

Every approved character, set (office / street / room), prop, animation and widget lives here with ONE name, so any later
video can reuse it by name. Rule (CLAUDE.md 3c): when the owner approves an asset, lock it in code AND add/update its row
here in the same step, then ask "save now or later?". New videos start by showing this list (reuse vs new is the owner's choice).
Status: **LOCKED** = owner approved, never change without asking. **PENDING** = built, waiting for the owner's OK.
Code lives in `.claude/skills/documentary-animator/engine/` (`cast.py`, `sets.py`, `sets_src/`, `props.py`, `anim.py`, `widgets.py`).

## Characters  (`engine/cast.py`, key = what you pass to Actor / person)
| Name (on screen) | Key | Look (signature traits) | From video | Status |
|---|---|---|---|---|
| The CEO | `ceo` | navy suit, gold tie, silver hair, white moustache, glasses | Ponzi | LOCKED |
| The Analyst | `analyst` | grey suit, navy tie, slick black hair, glasses | Ponzi | LOCKED |
| The Worker | `worker` | brown suit, flat hat, slick brown hair | Ponzi | LOCKED |
| The Banker | `banker` | dark suit, gold bow tie, moustache, hanky | Ponzi | LOCKED |
| The Investor | `investor` | gold suit, navy tie, black bob | Ponzi | LOCKED |
| The Saver | `saver` | navy sweater, long brown hair | Ponzi | LOCKED |
| The Grad | `grad` | grey hoodie, curly black hair | Ponzi | LOCKED |
| The Scammer | `scammer` | black open jacket, slick hair, glasses | Ponzi | LOCKED |
| The Agent | `agent` | dark suit, buzz cut | Ponzi | LOCKED |
| The Reporter | `reporter` | grey jacket, glasses (has a bun - owner does not want buns; not used in new videos) | Ponzi | LOCKED |
| The Retiree | `retiree` | brown sweater, bald, glasses | Ponzi | LOCKED |
| Charles Ponzi | `ponzi` | straw boater, pencil moustache, wing collar, cane (REAL) | Ponzi | LOCKED |
| Jensen Huang | `jensen` | black leather jacket (shiny lapels), dark rectangular glasses, thick swept GREY hair, lighter grey temples (REAL) | Nvidia Files | LOCKED (22 Nov) |
| Jensen Huang, 1993 | `jensen93` | same jacket + glasses, same grey hair (REAL) | Nvidia Files | LOCKED (22 Nov) |
| Alice Huang (alleged) | `alice` | dark bob, charcoal blazer, white shirt, gold ID lanyard, silent (REAL, always tagged "alleged") | Nvidia Files | LOCKED |
| The Inspector | `inspector` | gold hi-vis vest, lanyard, buzz cut | Nvidia Files | LOCKED |
| The Colleague | `inspector2` | gold hi-vis vest, lanyard, glasses, long brown hair | Nvidia Files | LOCKED (22 Nov) |
| The Professor | `professor` | tweed suit, bow-tie look, grey slicked hair, glasses, moustache | Nvidia Files | LOCKED (22 Nov) |
| Donald Trump | `trump` | tall light-blond swept-up hair with a front lock, light thick brows, narrow eyes, navy suit, white shirt, long blue tie, flag lapel pin (REAL, from owner's reference) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Marco Rubio | `rubio` | short dark-brown side-combed hair, high forehead, darker brows, navy suit, white shirt, red patterned tie (REAL, from owner's reference) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Howard Lutnick | `lutnick` | bald top, short grey sides, close-trimmed grey beard + moustache, wide ruddy face, wide grin, dark suit, white shirt, navy patterned tie (REAL, from owner's reference) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| The Officer (intel) | `intel` | dark grey-navy suit, white shirt, dark tie, gold-badge lanyard, short dark hair (generic; NOT the hi-vis Inspector) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| The Reporter (no bun) | `reporter2` | short brown bob, glasses, soft blue jacket, press lanyard (generic) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| **The Money Detective** (brand character) | `detective` | matte black belted trench coat (no shine), brown fedora with a brand-gold band, black square glasses, navy tie, slick dark-brown hair; props kit `magnifier()` + `notebook()`; no name tag; narrator's voice (CLAUDE.md 4f) | brand (8 Dec 2026), first use: video after GTA 6 | LOCKED (8 Dec) |

## Sets / places  (`engine/sets.py`, key = `get_set(name)`)
Places from 22 Nov to 2 Dec 2026 were made in the real-colour night look (CLAUDE.md 3d): flat 2D real colours -> `looks.real_night`.
NEW places from 3 Dec 2026 are made in the flat-vector illustration look (CLAUDE.md 3d, official video style); the 25 flat places of
"Who's Still Lending America $40 Trillion?" are listed in the FLAT-VECTOR section below and reachable via `engine/flatlib.py`.
| Name | Key | What it is | From video | Status |
|---|---|---|---|---|
| CEO Office (night) | `night/office` | corner office, skyline window | Ponzi | LOCKED |
| Trading Floor (night) | `night/trading` | busy trading floor | Ponzi | LOCKED |
| Desk top-down (night) | `night/desk` | hands + documents on a desk | Ponzi | LOCKED |
| Modern Street (night) | `night/street` | bank + pawn shop street | Ponzi | LOCKED |
| 1920 Street (night) | `night/street1920` | queue-at-the-door street | Ponzi | LOCKED |
| Kitchen (night) | `night/kitchen` | kitchen table, bills | Ponzi | LOCKED |
| Living Room / Kitchen / Bank / Street / Lesson (day) | `day/living` `day/kitchen` `day/bank` `day/street` `day/lesson` | lesson-part sets, day print | Ponzi | LOCKED |
| Singapore Shophouse Street (night) | `night/sg_street` | shophouse row, bay towers, blank sign frame | Nvidia Files | LOCKED (real-colour night look, 22 Nov) |
| Megaspeed Office (night) | `night/megaspeed` | open office, glass server room, blank wall panel | Nvidia Files | LOCKED (real-colour night look, 22 Nov) |
| 1993 Roadside Diner (night) | `night/diner93` | booth, counter, neon DINER, calendar frame | Nvidia Files | LOCKED (real-colour night look, 22 Nov) |
| Singapore Italian Restaurant (night) | `night/restaurant` | candle table, arched windows, wine shelf | Nvidia Files | LOCKED (real-colour night look, 22 Nov) |
| Data-Center Aisle (night) | `night/datacenter` | one-point-perspective racks + sealed crates | Nvidia Files | LOCKED (real-colour night look, 22 Nov) |
| Nvidia HQ - Endeavor entrance (real-colour night) | `night/nvidia_hq` | glass HQ, lit lobby, lamps, stairs, sign wall with rough eye logo; spots walkway/stairs/sign. FIRST asset in the new real-colour night look (CLAUDE.md 3d) | Nvidia Files | LOCKED |
| White House - north front (real-colour night) | `night/white_house` | white portico + wings, lit door, lawn, drive, flag, railing, lamps; spots lawn_left / lawn_right / podium | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Oval Office (real-colour night) | `night/oval_office` | cream walls, gold drapes, 3 windows, flags, blue oval rug, desk in front (`desk` spot) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Air Force One cabin (real-colour night) | `night/af1_cabin` | cream cabin, blue seats + carpet, oval windows, wood table in front | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Commerce Dept - Hoover Building (real-colour night) | `night/commerce_hq` | limestone colonnade, lit entrance, gold seal, flags, steps | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Commerce conference room (real-colour night) | `night/commerce_room` | wall screen, window, flags, chairs, long table in front (one empty chair) | Nvidia Files Part 2 | LOCKED (23 Nov) |

## Props  (`engine/props.py` = Nvidia Files; `engine/anim.py` + `engine/widgets.py` = earlier)
| Name | Function | Notes | From video | Status |
|---|---|---|---|---|
| Megaspeed Sign | `props.sign_megaspeed` | typographic wordmark + speed lines (real colours still to verify) | Nvidia Files | LOCKED |
| Old Arcade Sign ("GAME PALACE", invented) | `props.sign_old_arcade` | dull tilted sign | Nvidia Files | LOCKED |
| AI Chip | `props.chip` | navy package, `accent` colour (gold default, `BRAND['nvidia']` green) | Nvidia Files | LOCKED |
| Certificate | `props.certificate` | "NVIDIA CLOUD PARTNER", green chip mark | Nvidia Files | LOCKED |
| Server Rack | `props.server_rack` | blinking gold lights | Nvidia Files | LOCKED |
| Sealed Crate | `props.crate` | stenciled, tape cross, glow option | Nvidia Files | LOCKED |
| Velvet Chip Display | `props.velvet_display` | pedestal, gold rope, reaching hand | Nvidia Files | LOCKED |
| Flashlight Cone | `props.flashlight` | additive light cone | Nvidia Files | LOCKED |
| Name-Tag Pair | `props.tag_pair` | two HUANG tags, crossed-out equals | Nvidia Files | LOCKED |
| Air Force One plane | `props_dc.af1_plane` | side view, white + light-blue livery, blue tail, blinking lights; for night-sky shots | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Classified Memo Folder | `props_dc.memo_folder` | manila folder, navy TOP SECRET band, pages, lift-open animation (stamp on it via `props_dc.prop_stamp`: gold + thick navy stroke) | Nvidia Files Part 2 | LOCKED (23 Nov) |
| Prop stamp (TOP SECRET / REPORTED / ONE SOURCE / NOT CONFIRMED on a prop) | `props_dc.prop_stamp` | gold stamp slam with thick navy stroke on border + letters + soft shadow; use on props/paper. `widgets.stamp` stays for full-screen stamps | Nvidia Files Part 2 | LOCKED (23 Nov, owner rule) |
| Hand Slam, Pyramid, Calendar, Flag, Map Route, Handcuffs, Newspaper, Phone Ring, Ledger, Envelope, Prison Bars, Police Car (+spotlight), Phone Screen, Coin Rain, Queue, Held item, End Screen, Outro | `anim.*` | story animations | Ponzi | LOCKED |
| Cards, counters, stamps, charts, sticky note, document, polaroid, lower third, place tag, money props | `widgets.*` | see `widgets.py` | Ponzi | LOCKED |

## Living backgrounds (`engine/ambience.py`, LOCKED by the owner 24 Nov 2026 - opt-in: a video calls `ambience.enable()`)
Small moving details drawn every frame over the set and behind the actors, on the absolute video clock (motion continues across
cuts). Per shot: `shots.wide(..., amb=[(name, {params})])` / `shots.closeup(..., amb=...)` (blurred to match); `within=(l,t,r,b)`
keeps an effect inside a window. Example placements for `night/nvidia_office` + `night/sg_street`: `videos/trillion-morning/ambience_preview.py`.
**Sounds for these effects: NOT YET MADE** (owner: after all assets are built).
| Name | Key | What it does | Status |
|---|---|---|---|
| Walking silhouettes | `silhouettes` | people behind frosted glass (`clip`, `glass`) or along a street; briefcase / glowing phone / swinging arm | LOCKED |
| Birds / Clouds / Stars / Plane / Rain | `birds` `clouds` `stars` `plane` `rain` | sky life: flapping flock, drifting clouds, twinkle, blinking plane, rain streaks | LOCKED |
| Cars | `cars` | dark car bodies with headlights + road light pool, both directions (no taillights: orange = losses only) | LOCKED |
| Window lights / Moths / Flag | `window_lights` `moths` `flag` | windows switching on and off, moths at lamps, waving cloth | LOCKED |
| Live screen / Ticker | `screen` (`chart` `code` `mail`, `bg`) `ticker` | live monitors and wall screens; scrolling stock ticker (orange + down arrow for losses only) | LOCKED |
| Clock / Steam / Blinds / Phone blink / Papers | `clock` `steam` `blinds` `phone_blink` `papers` | office and room life | LOCKED |
| Server LEDs / Fan | `leds` `fan` | data-centre life | LOCKED |
| Dust / Flashes / Gold dust / Loss flicker | `dust` `flashes` `gold_dust` `loss_flicker` | mood: tension, press, big money, losses | LOCKED |

## Added for "The $1.7 Trillion Morning" (24 Nov 2026) - LOCKED by the owner 24 Nov 2026 (preview: `videos/trillion-morning/assets_preview.py`)
| Name | Code key | Notes | Status |
|---|---|---|---|
| Dario Amodei | cast `dario` | curly dark-brown hair, glasses, dark blazer, open collar, Anthropic chest badge (REAL) | LOCKED |
| Daniela Amodei | cast `daniela` | long brown hair, dark blazer, Anthropic chest badge (REAL; no public reference photo yet - refresh when the owner sends one) | LOCKED |
| Sam Altman | cast `altman` | short brown side-swept hair, dark crewneck sweater, OpenAI chest badge (REAL) | LOCKED |
| The Second Trader | cast `trader2` | trader variant: curly black hair, navy jacket, gold lanyard | LOCKED |
| Company chest badge | kit spec `chest='anthropic' / 'openai' / 'nasdaq'` | rough company mark on the left chest (owner: main characters carry their company logo) | LOCKED |
| Rough company marks | `logos.anthropic / openai / nasdaq`, `logos.badge` | drawn fresh in real brand colours (rule 3b) | LOCKED |
| Nasdaq MarketSite, Times Square (real-colour night) | set `night/nasdaq_tower` | curved blue screen tower, billboards, pavement, crosswalk, lamps | LOCKED |
| Nasdaq studio + bell podium (real-colour night) | set `night/nasdaq_studio` | blue video wall, ticker band, podium in FRONT of actors (`podium` spot) | LOCKED |
| OpenAI HQ, San Francisco (real-colour night) | set `night/openai_hq` | glass-and-concrete office (shape approximate), black OpenAI sign high on the top of the building (owner, 25 Nov), lit entrance, palms, lamps | LOCKED |
| Price tag | `props_ipo.price_tag` | gold tag, old price crossed in orange, new price slides in | LOCKED |
| The List | `props_ipo.investor_list` | gold-edged allocation list, blurred names, rolls shut | LOCKED |
| Share certificate | `props_ipo.share_certificate` | ivory + gold border, Anthropic mark, self-writing signature | LOCKED |
| App icon (Sora) | `props_ipo.app_icon` | black icon with the rough OpenAI mark, greys out | LOCKED |
| Opening bell | `props_ipo.bell` | gold bell swinging with ring lines | LOCKED |
| Index-fund box + conveyor | `props_ipo.fund_box`, `props_ipo.conveyor` | arm pops out and grabs an ANT share | LOCKED |
| Subscribe button (end of video) | `props_ipo.subscribe_button` | navy pill + gold bell, cursor click -> SUBSCRIBED (replaces the old logo outro) | LOCKED |
| Fade chapter card | `widgets.chapter_fade(c, n, title, u)` | scene dims, chapter fades in/out over moving picture (old `chapter_card` stays LOCKED) | LOCKED |

## Brand colours of real companies (CLAUDE.md 3b)
| Company | Colours | Verified from |
|---|---|---|
| Nvidia | green `#76B900`, dark grey `#1E1E1E`, white | Nvidia logo & brand usage page |
| Anthropic | dark `#141413`, ivory `#FAF9F5`, orange `#D97757` | Anthropic brand-guidelines file (anthropics/skills, via mirrors) |
| OpenAI | black / white only | openai.com/brand ("don't add any colors to the Blossom") |
| Nasdaq | Nasdaq Blue `#0092BC` (PMS 313 C) | brand-guideline summary (official PDF not public) |
| Megaspeed | NOT YET VERIFIED | - |


---
# IMPORTED from the codex repo (22 Nov 2026) - USE ONLY WHEN THE STORY NEEDS THEM
Owner rule: these are in the library so they can be reused by name, but a video uses ONLY the ones its story needs, never
many at once. They arrive in the codex look (dark screen frames, `illustrative` labels); each one is RESTYLED to our print look
the first time a video uses it (preview shown to the owner first). Real documents carry their real source line, not "fictional sample".
Code: `engine/story_assets/*`, `engine/explainers.py`, `engine/paper_trail.py`, `engine/sets_src/{boardroom,courtroom,documentary_locations,sales_floor}.py`.
Reference notes: `graphics/codex-library/*.md`. Status for all rows: **IMPORTED** (not yet restyled / not yet used).

## Sets (key = `get_set(name)`)
| Name | Key | Good for |
|---|---|---|
| TV Interview Studio (night) | `night/tv_interview_studio` | interviews (e.g. Jensen's "completely normal" clip) |
| Press Conference Stage (day) | `day/press_conference` | statements, announcements |
| Boardroom (day) | `day/boardroom` | board meetings, directors |
| Charity Gala / Luxury Apartment / Mansion Exterior | `night/charity_gala` `night/luxury_apartment` `day/mansion_exterior` | wealth and public image |
| Private Banker's Office / Bank Vault | `night/private_banker` `night/bank_vault` | private banking, vaults |
| Ordinary Office Floor / Startup Workspace / Stock Exchange Exterior / Warehouse | `day/ordinary_office` `day/startup_workspace` `day/stock_exchange` `day/warehouse` | business scenes |
| Courtroom / Courthouse Exterior / Deposition Room / Regulator Hearing Room | `day/courtroom` `day/courthouse_exterior` `day/deposition_room` `day/regulator_hearing_room` | legal and regulator scenes |
| Jail Visiting Room (+call version) / Jail Intake Desk / Cell Corridor | `day/visiting_room` `day/visiting_room_call` `day/jail_intake_desk` `night/cell_corridor` | consequences |
| Investigation Room (night) | `night/investigation_room` | investigators, evidence wall |
| Sales Floor (night) | `night/sales_floor` | call-centre / sales scenes |
| Suburban Home / Hotel Ballroom (seminar) | `day/suburban_home` `day/hotel_ballroom` | victims at home, seminars |
| Public Park / Cafe Booth / Apartment Hallway / Shop Counter / Train Station | `day/public_park` `day/cafe_booth` `night/apartment_hallway` `day/shop_counter` `day/train_station` | everyday life |

## Props and graphics (draw functions on a 960x540 design canvas)
| Name | Code | Good for |
|---|---|---|
| Audit Memo, Corporate Filing, Signed Contract, Prospectus, Pitch Deck | `story_assets.paper_trail_props` | company records, filings (e.g. Megaspeed filings) |
| Court Exhibit Sticker, Evidence Bag, Archive Box | `story_assets.paper_trail_props` | investigations |
| General Ledger, Transfer Record, Vendor Invoice, Case Folder | `engine.paper_trail` | money trail |
| Email Window, Message Thread, Call Log | `story_assets.digital` | briefings, messages |
| Investment Dashboard, Transaction History, Fake Profit Screen, Withdrawal Error | `story_assets.digital` | scam-style screens |
| Check, Wire Receipt, Deposit Slip, Credit Card, Payment Terminal, Bank Statement, Cash Drawer | `story_assets.money` | money movement |
| Desk, Cubicle Walls, Conference Chair, Filing Cabinet, Podium, Queue Posts, Street Sign, Park Bench, Period Phone, Period Lamp | `story_assets.furniture` | set dressing |
| Document Callout, Evidence Inset, Border Highlight, Masked Place Label | `engine.explainers` | highlight a line in a real document or a place on a map |
| Route Map, Port Pulses, Goods-to-Routes (hub with routes) | `engine.explainers` | chip routes Singapore/Malaysia (Part 4), zoom-in locator maps |
| Portrait Reveal / Emphasis Portrait Card | `engine.explainers` | introducing a person on screen |

## Supporting characters (`story_assets.people.draw_person(canvas, slug, x, y, scale)`)
| Name | Slug | Good for |
|---|---|---|
| The Attorney | `attorney` | e.g. Nvidia's lawyer (Part 3/4) |
| The Compliance Officer | `compliance-officer` | export-control and compliance scenes |
| The Auditor | `auditor` | financial review |
| The Judge / The Court Clerk | `judge` `court-clerk` | court scenes |
| The Call-Center Operator | `call-center-operator` | scam-call scenes |
| The Small-Business Owner | `small-business-owner` | shop scenes |

## Nvidia Files Part 1, chapters 2-5 (owner approved 22 Nov 2026)
| Name | Code key | Notes | Status |
|---|---|---|---|
| The Officer | cast `officer` | police uniform, peaked cap (new kit hat_style 'peaked'), badge | LOCKED |
| The Clerk | cast `clerk` | | LOCKED |
| The Manager | cast `manager` | | LOCKED |
| The Lawyer | cast `lawyer` | | LOCKED |
| The Director / The Second Director | cast `director`, `director2` | | LOCKED |
| The Trader | cast `trader` | blue trading jacket + lanyard | LOCKED |
| The Supervisor | cast `supervisor` | | LOCKED |
| The Customer / The Seller | cast `customer`, `seller` | seller wears an apron (new kit spec 'apron') | LOCKED |
| Subscribe-for-next-part card | anim `subscribe_next` | replaces the end screen when the owner skips it | LOCKED |
| Reaching hand (sleeve + fingers) | props `velvet_display(hand_k)` | redrawn from the stick arm | LOCKED |
| Codex sets, first use | `night/investigation_room`, `day/shop_counter`, `day/press_conference`, `night/apartment_hallway`, `day/boardroom` | approved as they are (no restyle) for this video | LOCKED |
| Kit add-ons | kit `hat_style='peaked'`, `badge`, `apron` | usable on any character | LOCKED |

## Nvidia Files Part 1 QA fixes (LOCKED by the owner 24 Nov 2026)
| Name | Code key | Notes | Status |
|---|---|---|---|
| Nvidia logo (rough 2D) | props `nvidia_logo` | green square + white eye swirl + NVIDIA name, drawn fresh (rule 3b) | LOCKED |
| Phone lying flat | props `phone_flat` | on tables, lights up / buzzes | LOCKED |
| Hair dryer in hand | props `hair_dryer` | with sleeve + hand, hot-air lines | LOCKED |
| Handcuffs | props `handcuffs` | two cuffs + 3-link chain, snap shut | LOCKED |
| Delivery scooter with rider | props `scooter_rider` | helmet, jacket, pizza box | LOCKED |
| Paper / phone held in hand | props `paper_in_hand`, `phone_in_hand` | placed at kit.hand_pos | LOCKED |
| Phone pose always holds a phone | kit `_draw_arm` | engine-wide fix | LOCKED |
| Emotion-matched talking mouth | actor `draw` | wide grin only on happy lines | LOCKED |
| Office workstation | ng_scenes `workstation` | desk on legs, drawer, monitor on stand, chair, keyboard, mug | REMOVED (ng_scenes.py deleted 22 Nov 2026) |
| Megaspeed office (repaired desks) | set `night/megaspeed` | LOCKED set changed at owner's request (desks were on the floor) | LOCKED (real-colour night look, 22 Nov) |
| Nvidia office | set `night/nvidia_office` | wall screen, glass meeting room, plants, workstations | LOCKED (real-colour night look, 22 Nov) |
| Newsroom | set `night/newsroom` | TV wall, world clocks, desks | LOCKED (real-colour night look, 22 Nov) |
| Clean top-down desk | set `night/desk_clean` | dark wood, mug ring, pen, laptop corner, empty centre for documents | LOCKED (real-colour night look, 22 Nov) |
| Sounds | audio `page_flips`, `phone_ring`, `pickup`, `footsteps`, `room_tone` | flips, buzz+ring, pickup, steps, hum/murmur/rumble/static | LOCKED |
| Flags | anim `flag` china / singapore / malaysia | simplified national flags | LOCKED |

### Added in The Nvidia Files Part 2 (LOCKED by the owner 24 Nov 2026)
| Name | Code key | Source video | Status |
|---|---|---|---|
| Reporter hand microphone | `props_dc.hand_mic(c, x, y, s, rot, arm)` | nvidia-files-part2 | LOCKED |
| Passport (opens, tag text) | `props_dc.passport(c, x, y, s, rot, open_k, tag)` | nvidia-files-part2 | LOCKED |
| Analyst's study (night) | set `night/study` (`real_places_study.py`) | nvidia-files-part2 ch5 | LOCKED |
| Fund screen (waffle 10x10) | `props_dc.fund_screen(c, x, y, s, t, title, share, grid)` | nvidia-files-part2 ch5 | LOCKED |
| Chip box (H200) | `props_dc.chip_box(c, x, y, s, rot, label_text)` | nvidia-files-part2 ch5 | LOCKED |
| Question card | `props_dc.question_card(c, x, y, s, rot, n, line1, line2, u)` | nvidia-files-part2 ch5 | LOCKED |

## The $15 Billion Bitcoin Seizure (29 Nov 2026)
| Name | Code key | Notes | Status |
|---|---|---|---|
| Chen Zhi | cast `chen` | short black swept-back hair (quiff), high forehead, narrow face, thin chin goatee + faint pencil moustache, charcoal suit, white shirt, navy tie, Prince crown chest badge (REAL; ref: VnExpress press photo; always tagged, "charged, not convicted") | LOCKED (29 Nov) |
| Chin goatee | kit spec `goatee=True` | small chin goatee in hair colour, follows the head turn | LOCKED (29 Nov) |
| Prince Group crown (rough) | `logos.prince_crown(c, x, y, h)`, `logos.prince` badge | maroon `#700E10` / gold `#B79561` / navy `#202F50` segments (sampled from the logo file; company site offline) | LOCKED (29 Nov) |
| Bitcoin mining farm (real-colour night) | set `night/mining_farm` | one-point aisle between racks of silver miners with fans + blue LEDs, exhaust fans, roof strip lights, concrete floor (generic, like LuBian) | LOCKED (29 Nov) |
| Prince Holding Group HQ, Phnom Penh (real-colour night) | set `night/prince_hq` | blue-glass cube, silver diagonal frame with planted terraces, finned left wing, dark base + lit lobby, rooftop PRINCE sign with the crown, rain trees, lamps (ref: NBC News photo Jan 2026) | LOCKED (29 Nov) |
| Scam compound, outside (real-colour night) | set `night/compound` | dormitory blocks with barred windows, high wall + razor wire, steel gate, guard tower with searchlight, gate lamp, dirt road | LOCKED (29 Nov) |
| Scam floor (real-colour night) | set `night/scam_floor` | rows of desks with glowing monitors + phones in holders, strip lights, barred windows, wordless tally chart | LOCKED (29 Nov) |
| Phone farm (real-colour night) | set `night/phone_farm` | wall of racks with hundreds of lit phones, cables | LOCKED (29 Nov) |
| Brooklyn federal courthouse (real-colour night) | set `night/brooklyn_court` | pale granite tower, grid windows, glass entrance pavilion + lit doors, UNITED STATES COURTHOUSE sign, US flag, trees, lamps (shape approximate) | LOCKED (29 Nov) |
| The Judge | cast `judge` + kit `outfit='robe'` | black robe (no lapels, soft pleats), white collar, dark tie, silver hair, glasses; use with `night/courtroom_bench` + `props_btc.gavel` | LOCKED (29 Nov) |
| Federal courtroom (real-colour night) | set `night/courtroom` | wood panels, raised bench, gold seal, US flag, bar rail, claimant tables in FRONT of actors (`real_fg`) | LOCKED (29 Nov) |
| Courtroom, judge's view (real-colour night) | set `night/courtroom_bench` | same room, bench in FRONT so the judge sits behind it (spot `judge`) | LOCKED (29 Nov) |
| New York auction room (real-colour night) | set `night/auction` | deep red walls, painting on an easel under a spotlight, rostrum, phone-bidding desk, rows of chairs (generic, no real house) | LOCKED (29 Nov) |
| Bitcoin wallet widget | `props_btc.wallet(c, x, y, s, t, drain, lock, addr)` | vault card + address strip; coins pour out (drain), gold padlock swings shut (lock) | LOCKED (29 Nov) |
| Address match | `props_btc.address_match(c, x, y, s, u, a, b, tag)` | two address strips slide together, turn gold, "SAME COINS" | LOCKED (29 Nov) |
| Bitcoin coin | `props_btc.btc_coin(c, x, y, r, rot)` | GOLD coin with a rough B mark (owner: our gold, not bitcoin orange); rot spins it | LOCKED (29 Nov) |
| Golden key (motif) | `props_btc.golden_key(c, x, y, s, rot, glint)` | big gold key, glint shine | LOCKED (29 Nov) |
| Luxury watch / yacht / private jet | `props_btc.watch`, `props_btc.yacht`, `props_btc.jet` | gold watch with moving second hand; white yacht with lit portholes, bobbing; white jet with gold cheat line | LOCKED (29 Nov) |
| Painting (invented cubist style) | `props_btc.painting(c, x, y, s, rot)` | gold frame, angular planes, one eye, guitar curve - NOT a copy of any real artwork | LOCKED (29 Nov) |
| Gavel | `props_btc.gavel(c, x, y, s, slam)` | wooden gavel + block, swings down, gold impact lines | LOCKED (29 Nov) |
| Flags: Cambodia, UK | `anim.flag(c, 'cambodia' / 'uk', ...)` | simplified, waving (national flags = colour exception) | LOCKED (29 Nov) |
| Gala ballroom, Phnom Penh (real-colour night) | set `night/gala` | cream walls, gold chandeliers, red GALA DINNER backdrop, round tables with white cloths + candles, red carpet (replaces the codex charity gala, owner 29 Nov) | LOCKED (owner, 30 Nov 2026) |

## Text / graphic stages (`engine/stages.py`, LOCKED by the owner 30 Nov 2026 - owner: "same graphic backgrounds for text looks very repeating")
Use with `shots.card('text', ..., stage=)` or `shots.plain(overlay, stage=)`; graphics go inside `stages.AREA[name]['box']`.
Never the same stage within ~60 s (`make_video.py qa` prints repeats to `out/qa_stages.txt`).
| Name | Code key | Notes | Status |
|---|---|---|---|
| Night desk paper | stage `desk` | top-down walnut desk, gold lamp pool, lined paper sheet + paperclip, mug, pen; typed navy text | LOCKED (owner, 30 Nov 2026) |
| Corkboard index card | stage `cork` | cork in a wood frame, gold pushpins + gold string, photos + gold sticky notes, ruled index card | LOCKED (owner, 30 Nov 2026) |
| Chalkboard | stage `board` | dark slate (no green), wood frame + tray, chalk smudges; hand-chalk text, gold chalk for key words | LOCKED (owner, 30 Nov 2026) |
| Computer monitor | stage `monitor` | dark office, glowing monitor with a window bar; counters (`panel=False`) or typed text on screen | LOCKED (owner, 30 Nov 2026) |
| Phone in hand | stage `phone` | phone held in ball hands over night bokeh; message typed into a chat bubble | LOCKED (owner, 30 Nov 2026) |
| Blurred story set + card | stage `blur` + `set_name=` | the scene's own set blurred behind a frosted navy card with a gold border | LOCKED (owner, 30 Nov 2026) |

## Beat tools (built 30 Nov 2026, owner decision after the "$40 Trillion" competitor study)
| Name | Code key | Notes | Status |
|---|---|---|---|
| Prop label tag | `widgets.tag(c, s, x, y, u, rot, hang)` | paper luggage tag, Barlow navy, string to the prop, pops in with a swing | LOCKED (owner decision, 30 Nov 2026) |
| Date tag | `widgets.date_tag(c, s, u)` | white paper strip + gold tape, top-right (place_tag owns top-left), on every time jump | LOCKED (owner decision, 30 Nov 2026) |
| Sepia flashback | `shots.sepia(draw)` | whole picture in sepia, HUD stays in brand colours | LOCKED (owner decision, 30 Nov 2026) |
| Beats planner | `make_video.py beats` -> `beats.md`; QA `out/qa_beats.txt` | beats per line, key words, library matches, metaphor callbacks | LOCKED (owner decision, 30 Nov 2026) |

## The Race for the Ocean Floor (30 Nov 2026) - batch 1, LOCKED by the owner 30 Nov 2026 (preview: `videos/ocean-floor/assets_preview.py`)
| Name | Code key | Notes | Status |
|---|---|---|---|
| Deep seabed - nodule field (lamp-lit) | set `night/seabed` (`real_places_ocean.py`) | CCZ abyssal plain: black-navy water (specks = marine snow), pale sediment, knobbly nodules, glass sponges, sea cucumbers, anemone; light only from a lamp pool | LOCKED (30 Nov) |
| Deep seabed, low angle | set `night/seabed_low` | high horizon, big nodules close to the lens | LOCKED (30 Nov) |
| Nodule (the rock) | `props_ocean.nodule(c, x, y, r, seed, crack, glow)` | potato-sized knobbly black rock; crack splits it to show the battery | LOCKED (30 Nov) |
| Rock in a hand (metaphor 1) | `props_ocean.hand_rock(c, x, y, s, crack, glow, t)` | navy sleeve, cuff, palm, curled fingers, thumb | LOCKED (30 Nov) |
| Battery cell | `props_ocean.battery(c, x, y, s, glow)` | navy cell, gold cap + bolt, glow | LOCKED (30 Nov) |
| Four metals | `props_ocean.metal_chips(c, x, y, s, u)` | nickel / cobalt / manganese / copper chips in real metal colours, labels pop in | LOCKED (30 Nov) |
| Depth gauge (metaphor 2) | `props_ocean.depth_gauge(c, x, y, s, depth)` | 0-20,000 ft, water darkens, gold arrow, orange counter readout (box sized to the digits) | LOCKED (30 Nov) |
| Seabed chessboard (metaphor 3) | `props_ocean.chessboard(c, x, y, s, red, blue, nauru, door)` | China red pawns / US blue rooks drop in, small Nauru piece holds a door | LOCKED (30 Nov) |
| Dark-oxygen bubbles (metaphor 4) | `props_ocean.bubbles(c, x, y, s, t, spark)` | bubbles rise from a rock, gold spark at the source | LOCKED (30 Nov) |
| Kunpeng collector | `props_ocean.collector(c, x, y, s, t, livery, intake, plume)` | tracked collector, lamp mast + beam, intake sucking nodules, sediment plume; livery 'kunpeng' (yellow, KUNPENG, China flag; Minmetals logo NOT drawn - colours unverified) or 'generic' | LOCKED (30 Nov) |

### Batch 2 - LOCKED by the owner 30 Nov 2026 (preview: `videos/ocean-floor/assets_preview2.py`)
| Name | Code key | Notes | Status |
|---|---|---|---|
| Research / mining ship at sea (real-colour night) | set `night/ship_sea` | generic vessel side-on: white superstructure, dark-blue hull, red antifouling band, yellow A-frame + winch at the stern, floodlights, light streaks on the water; national flag added per shot (`anim.flag`) | LOCKED (30 Nov) |
| Ship deck, stern (real-colour night) | set `night/ship_deck` | steel deck, rail, A-frame with sheave + cable over the open sea, winch drum, floodlights, sample box; spots left / right / rail | LOCKED (30 Nov) |
| Ship control room (real-colour night) | set `night/control_room` | window band on the night sea (moon + moon path), console with sonar / positioning / camera / data screens; spots left / center / right | LOCKED (30 Nov) |
| Deep-sea winch | `props_ocean.winch(c, x, y, s, t, pay, cable)` | horizontal drum with cable wraps, turning flange spokes, cable over a sheave and down (Haiwei GD11000 type, generic) | LOCKED (30 Nov) |
| Science lander | `props_ocean.lander(c, x, y, s, t, lamp, sensor)` | tripod frame, yellow floats, sensor chambers in the mud, lamp beam, O2 readout climbing | LOCKED (30 Nov) |

### Batch 3 characters - LOCKED by the owner 30 Nov 2026 (preview: `videos/ocean-floor/character_preview.py`)
| Name (on screen) | Key | Look (signature traits) | Status |
|---|---|---|---|
| Andrew Sweetman (REAL) | cast `sweetman` | tousled light-brown hair swept up, light-brown stubble beard, fair skin, wide smile, navy crew-neck tee (ref: official SAMS staff photo); tag 'Andrew Sweetman', 'Marine scientist' | LOCKED (30 Nov) |
| The Geologist | cast `geologist` (Actor `hat=True`) | gold hard hat, navy work jacket over khaki shirt, glasses, buzz cut | LOCKED (30 Nov) |
| The Engineer | cast `engineer` | navy coveralls, headset with boom mic, China flag crew patch | LOCKED (30 Nov) |
| The Second Engineer | cast `engineer2` | navy coveralls, glasses, buzz cut, China flag crew patch | LOCKED (30 Nov) |
| The Delegate | cast `delegate` | dark suit, Nauru-blue tie, Nauru flag lapel pin, delegate badge, curly hair | LOCKED (30 Nov) |
| The Scientist | cast `scientist` | white lab coat, light-blue shirt, long brown hair, glasses (female voice) | LOCKED (30 Nov) |
| The Second Scientist | cast `scientist2` | white lab coat, grey shirt, curly hair | LOCKED (30 Nov) |
| Kit add-ons | kit `hat_style='hard'`, `headset=True`, `pin='nauru'`; logos `cn_flag` badge | usable on any character | LOCKED (30 Nov) |

### Batches 4-5 - LOCKED by the owner 30 Nov 2026 (preview + QA: `videos/ocean-floor/assets_preview45.py`; all assets: `previews/ALL_ASSETS_sheet.jpg`)
| Name | Code key | Notes | Status |
|---|---|---|---|
| ISA assembly hall, Kingston (real-colour night) | set `night/isa_hall` (+ podium `real_fg`) | wood wall, ceiling lights, ISA emblem panel on ISA dark blue, dais, podium in front of the speaker (spot `podium`), curved delegate desks with mics + name plates | LOCKED (30 Nov) |
| Nauru from the air (real-colour night) | set `night/nauru_air` | round island, reef ring, beach, ring road with street lights, coastal homes, grey mined phosphate plateau, airstrip | LOCKED (30 Nov) |
| Metal refinery (real-colour night) | set `night/refinery` | stacks with red aviation lights + steam, tanks, pipe rack, conveyor, sodium lamps | LOCKED (30 Nov) |
| Marine lab (real-colour night) | set `night/marine_lab` (+ bench `real_fg`) | jar shelves, window + moon, O2 graph monitor, microscope, nodule jars; actors behind the bench | LOCKED (30 Nov) |
| EV showroom (day look) | set `day/showroom` | windows on the street, EV on a platform, ELECTRIC price stand | LOCKED (30 Nov) |
| Rainforest nickel mine (day look) | set `day/nickel_mine` | irregular terraced pit, muddy pond, haul trucks on a ramp, leafy forest crowns ("TMC's view") | LOCKED (30 Nov) |
| ISA emblem (rough) | `real_places_ocean.isa_emblem(c, x, y, r)`, logos badge `isa` | scale + waves + olive branches, ISA dark blue `#1F3F7A` (emblem per ISBA/8/A/12, FOTW) | LOCKED (30 Nov) |
| NOAA mark (rough) | logos badge `noaa` | official colours from noaa.gov: `#003087`, `#0085CA`, white; white gull swoosh (NOAA licenses its marks - rough editorial version only) | LOCKED (30 Nov) |
| TMC badge + wordmark (rough) | logos badge `tmc`, `logos.tmc_wordmark(c, x, y, h, col)` | black lowercase wordmark with the drop line from the 'l' (metals.co, sampled 30 Nov 2026) | LOCKED (30 Nov) |
| China crew patch | logos badge `cn_flag` | red disc + gold star (national flag exception) | LOCKED (30 Nov) |
| Flags: Nauru, Germany | `anim.flag(c, 'nauru' / 'germany', ...)` | Nauru blue + gold stripe + 12-point star; black-red-gold | LOCKED (30 Nov) |
| Kunpeng legend scroll | `props_ocean.legend_ink(c, x, y, s, u)` | brush-ink fish -> giant bird (use with `shots.sepia`) | LOCKED (30 Nov) |
| Two-year timer / emergency lever | `props_ocean.timer(c, x, y, s, u, text)`, `props_ocean.lever(c, x, y, s, pull)` | gold ring empties, turns orange when missed; red-knob lever swings | LOCKED (30 Nov) |
| Rule books / draft tower | `props_ocean.rule_book(...)`, `props_ocean.book_tower(...)` | closed / open / blank pages; wobbly DRAFT stack | LOCKED (30 Nov) |
| Story documents | `props_ocean.document(c, x, y, s, kind)` | treaty (common heritage), executive order, TMC USA application folder, TMC funding letter, oxygen report | LOCKED (30 Nov) |
| Specimen jar | `props_ocean.specimen_jar(c, x, y, s, t)` | see-through invented creature, blank NAME card | LOCKED (30 Nov) |
| Growth ruler | `props_ocean.growth_ruler(c, x, y, s, u)` | 1 MM = 1 MILLION YEARS tag | LOCKED (30 Nov) |
| CCZ map | `props_ocean.ccz_map(c, x, y, s, u, overlay)` | Hawaii, US / Mexico coast, zone fills in, lower-48 outline slides over for scale | LOCKED (30 Nov) |
| The Diplomat / The Executive | cast `diplomat` (director + UN lanyard), `executive` (CEO + TMC badge) | new keys; locked originals untouched | LOCKED (30 Nov) |
| China Minmetals logo | - | NOT BUILT: colours unverified (official site blocks automated access); owner can send a picture | BLOCKED |

### Batch 6 (anti-repetition) - LOCKED by the owner 30 Nov 2026 (preview + QA: `videos/ocean-floor/assets_preview6.py`)
| Name | Code key | Notes | Status |
|---|---|---|---|
| Water column (real-colour night) | set `night/midwater` | deep navy water + marine-snow specks, pale far jellies, winch cable; robot + depth gauge added per shot | LOCKED (30 Nov) |
| Seabed from above | set `night/seabed_top` | sediment fills the frame, nodules from the top, sea cucumber, brittle star, round lamp pool | LOCKED (30 Nov) |
| Seabed close-up (life on the rocks) | set `night/seabed_close` | big nodules carrying a sponge, an anemone, a pink worm | LOCKED (30 Nov) |
| ISA headquarters, Kingston (real-colour night) | set `night/isa_hq` | generic waterfront office block (shape approximate), blue-glass bands, lit entrance, ISA flag, palms, lamps, harbour | LOCKED (30 Nov) |
| Collector noise rings | `props_ocean.collector(..., noise=)` | rings spread from the body ("it's loud") | LOCKED (30 Nov) |
| Products (phone, EV, wind turbine) | `props_ocean.products(c, x, y, s, t, u, streams, src)` | pop in one by one, turbine blades turn, metal-coloured dots flow in from a nodule | LOCKED (30 Nov) |
| Foam-cup pressure test + thermometer | `props_ocean.pressure_cup(...)`, `props_ocean.thermometer(...)` | cup shrinks AFTER THE DIVE; thermometer tagged NEAR FREEZING | LOCKED (30 Nov) |
| Age bar | `props_ocean.age_bar(c, x, y, s, u)` | HUMANS sliver vs THIS ROCK - millions of years | LOCKED (30 Nov) |
| Sponsor chain | `props_ocean.sponsor_chain(c, x, y, s, u)` | COMPANY (TMC) -> SPONSOR COUNTRY (Nauru flag) -> UN SEABED AUTHORITY (ISA) with gold arrows | LOCKED (30 Nov) |
| Door | `props_ocean.door(c, x, y, s, open_k, behind, t)` | swings open on a lit space with a US / Nauru flag | LOCKED (30 Nov) |
| Hourglass | `props_ocean.hourglass(c, x, y, s, u, t)` | sand runs down | LOCKED (30 Nov) |
| No sun / no plants | `props_ocean.no_icons(c, x, y, s, u)` | orange slashes strike a sun and a plant | LOCKED (30 Nov) |
| "Next year" letter | `props_ocean.document(..., kind='letter')` | to the ISA, RE: COLLECTOR TEST (no Minmetals logo) | LOCKED (30 Nov) |
| Rock hand to hand | `props_ocean.hands_pass(c, x, y, s, u, t)`; `hand_rock(..., sleeve, skin, rock)` | three different hands pass the rock | LOCKED (30 Nov) |
| Foreground drift (engine option) | `shots.wide(..., drift=1/-1, near=)` | set 4.8 / characters 10.4 / near plane 16.8 px per s, capped at 6 s, overscan; overlay + HUD never move; OFF by default | LOCKED (30 Nov) |

## FLAT-VECTOR: "Who's Still Lending America $40 Trillion?" (1 Dec 2026) - LOCKED by the owner; OFFICIAL video style from 3 Dec 2026 (on main, reuse via `engine/flatlib.py`)
Look: flat vector + soft shading (`experiments/style-looks/STYLE_FLAT_VECTOR.md`). Not on `main` until the owner approves the finished test video.
Previews + code: `videos/national-debt/assets_preview1.py` (b1), `assets_preview2.py` (b2), `assets_preview3.py` (b3) -> `videos/national-debt/previews/`.

### Accessories (new optional keys in `kit.draw_char`, default off - every LOCKED look unchanged)
| Accessory | Key | Status |
|---|---|---|
| Wrist watch (gold / steel / leather, one wrist) | `watch`, `watch_side` | LOCKED |
| Gold neck chain (+ pendant) | `chain=True / 'pendant'` | LOCKED |
| Tie clip / tie bar | `tie_clip` | LOCKED |
| Puffed pocket square (existing `hanky`) | `hanky_style='puff'` | LOCKED |
| Cufflinks | `cufflinks` | LOCKED |
| Ring | `ring` | LOCKED |
| Pearl necklace / earrings | `pearls`, `earrings` | LOCKED |
| Shoulder epaulettes with gold rank stars (police / guard) | `rank_stars=n`, `epaulette` | LOCKED |

### Characters
| Name (on screen) | Key | Look | Status |
|---|---|---|---|
| Scott Bessent (REAL, from public descriptions) | `bessent` | silver side-swept hair, navy suit, light-blue tie, flag pin, tie clip, steel watch, pocket square | LOCKED (branch) |
| Kevin Warsh (REAL) | `warsh` | dark-brown side part, lean face, charcoal suit, navy tie, cufflinks, watch | LOCKED (branch) |
| Liz Truss (REAL) | `truss` | blonde bob, royal-blue jacket, pearls, earrings | LOCKED (branch) |
| The Guard | `guard` (draw with `hat=True`) | navy uniform, peaked cap, 2 gold stars per shoulder, gold badge, watch | LOCKED (branch) |
| Role variants with accessories (Trader, Analyst, Clerk, Accountant, Official, Buyer, Seller, Diplomat, Retiree, Saver, Economist, Realtor) | `assets_preview1.ROLES` | see b1_1 sheet | LOCKED (branch) |
| President rule | Trump always with a US flag on a pole (+ seal podium) | `assets_preview1.us_flag`, `podium` | LOCKED (branch) |

### Places (flat-vector, mixed time + weather - owner: day / rain / sunny / spring, not only night)
| Place | Preview function | Mood | Status |
|---|---|---|---|
| Treasury at night + debt water tower + revolving door (hero) | `assets_preview1.b4` | night | LOCKED (branch) |
| Capitol + DEBT LIMIT bar | `assets_preview2.b1` | rainy day | LOCKED (branch) |
| Federal Reserve (Eccles) + cherry blossoms | `assets_preview2.b2` | spring morning | LOCKED (branch) |
| Silicon Valley Bank tower, palms, queue, CLOSED door, guard | `assets_preview2.b3` | sunny California | LOCKED (branch) |
| Tokyo street, neon, umbrellas, yen screen | `assets_preview2.b4` | rainy neon night | LOCKED (branch) |
| London terraced street, red bus, phone box, clock tower | `assets_preview2.b5` | grey drizzle evening | LOCKED (branch) |
| Airport tarmac, jet, podium, flag, reporters | `assets_preview2.b6` | golden sunset | LOCKED (branch) |
| Treasury cash room (vault + checkbook) | `assets_preview3.b1` | morning light | LOCKED (branch) |
| Treasury auction room | `assets_preview3.b2` | sunny day | LOCKED (branch) |
| Fed vault (envelope cages) | `assets_preview3.b3` | cool light | LOCKED (branch) |
| Fed boardroom | `assets_preview3.b4` | overcast day | LOCKED (branch) |
| Beijing meeting room (gold bars) | `assets_preview3.b5` | night | LOCKED (branch) |
| Social Security office (trust-fund jar) | `assets_preview3.b6` | rainy afternoon | LOCKED (branch) |
| AI data center | `assets_preview3.b7` | night | LOCKED (branch) |
| Economist's desk, Paris | `assets_preview3.b8` | snowy night | LOCKED (branch) |
| Bessent's office + two levers | `assets_preview3.b9` | golden hour | LOCKED (branch) |
| Oval Office (flat-vector) | `assets_preview3.b10` | morning sun | LOCKED (branch) |
| Open house (suburban) | `assets_preview3.b11` | sunny spring | LOCKED (branch) |
| 1946 victory parade | `assets_preview3.b12` | sepia | LOCKED (branch) |
| Supermarket checkout | `assets_preview3.b13` | bright day | LOCKED (branch) |
| Also reusable: CEO office, bank + pawn street, kitchen, downtown day street, sunset rooftop, trading floor, living room, airport terminal | `experiments/style-looks/flat_*.png` | various | LOCKED (branch) |

### Props + helpers
| Prop | Function | Status |
|---|---|---|
| Debt water tower (fill level, label, sepia) | `assets_preview1.water_tower` | LOCKED (branch) |
| Revolving door (angle, lit) | `assets_preview1.revolving_door` | LOCKED (branch) |
| IOU envelopes BILLS / NOTES / BONDS | `assets_preview1.envelope` | LOCKED (branch) |
| Grocery receipt (length grows) | `assets_preview1.receipt` | LOCKED (branch) |
| Tug-of-war rope | `assets_preview1.tug_rope` | LOCKED (branch) |
| US flag on pole, seal podium | `assets_preview1.us_flag`, `podium` | LOCKED (branch) |
| Weather: rain, splashes, puddles, umbrellas, clouds, birds, cherry blossom tree + petals, palm, snow | `assets_preview2.*`, `assets_preview3.b8` | LOCKED (branch) |
| Jet (side view) | `assets_preview2.jet` | LOCKED (branch) |
| PENDING: rough logos for Silicon Valley Bank, Alphabet, BNP Paribas (official colours still to check, CLAUDE.md 3b) | - | PENDING |

### Background life, flat-vector (batch 4) - LOCKED by the owner 1 Dec 2026 (branch only). Code: `videos/national-debt/bglife.py`, preview `assets_preview4.py`
Every function draws one element at time t, so it moves when called each frame: `f(r, x, y, s, t, ...)`.
| Group | Functions | Status |
|---|---|---|
| Street | `lamp_post` (modern / classic, lit), `utility_pole` + `wires` + `bird_on_wire`, `traffic_light` (cycles), `bus_stop`, `bench`, `hydrant`, `mailbox`, `news_box`, `trash_can`, `food_cart` (+`steam`), `barber_pole` (spins) | LOCKED (branch) |
| People + vehicles | `walker` (cast walk cycle, wraps, both ways; jogger = fast), `dog`, `cyclist`, `balloons`, `vehicle` (car / taxi / bus / truck / scooter, wheels spin) | LOCKED (branch) |
| Rooftops + sky | `chimney` (smoke), `roof_tank`, `antenna` (blink), `dish`, `pigeon` (peck), `hot_air_balloon`, `kite`, `banner_plane`, `helicopter`, `blimp` | LOCKED (branch) |
| Nature + seasons | `sway_tree` (spring / summer / autumn / winter), `falling_leaves`, `snowfall`, `butterfly`, `fireflies`, `pond`, `duck`, `fountain` | LOCKED (branch) |
| Indoor | `ceiling_fan`, `wall_clock` (live hands), `tv` (flicker), `fish_tank`, `cat` (tail + blink), `plant` (sway), `window_drops`, `phone_blink`, `steam` | LOCKED (branch) |
Sounds for these: not made yet (add with the shot sound pass).

### Company marks (flat-vector test, 2 Dec 2026) - LOCKED by the owner (branch only). `videos/national-debt/nd_props.py`, preview `previews/logos.png`
| Company | Function | Colours (most-cited; none officially published) | Status |
|---|---|---|---|
| Silicon Valley Bank | `svb_logo` (white chevron in a two-blue square + SVB) | #00A1E4 + #005B7F | LOCKED (branch) |
| Alphabet | `alphabet_logo` (red rounded A + Alphabet) | #ED1C24 | LOCKED (branch) |
| BNP Paribas | `bnp_logo` (green square, 4 rising white stars + BNP PARIBAS) | #008859 | LOCKED (branch) |

### Channel end screen - LOCKED by the owner 2 Dec 2026
| Name | Function | Notes | Status |
|---|---|---|---|
| End screen A "The Coin" | `branding/end_screens.py draw_a(c, t)` | 10 s; one video left + subscribe right; spinning brand coin, drifting coins. B (Vault) and C (Case File) kept as unused options | LOCKED (all videos) |

## Infographic kit (`engine/infographics.py`, engine upgrade 5) - LOCKED by the owner 2 Dec 2026 ("brilliant")
Drawn fully in code (no outside graphics). Each is f(c, t, ...), t = seconds since the graphic started; dark=True for dark stages,
dark=False for paper stages. Numbers always from the video's sources.md. Test: scratch demo of all 8 (illustrative numbers).
| Name | Key | What it does | Status |
|---|---|---|---|
| Timeline | `infographics.timeline` | line draws, dates pop in alternating above / below, gold marker glides to each | LOCKED |
| U.S. map | `infographics.us_map` | rough flat U.S. outline draws itself, pins drop (16 cities in `CITIES` or lon/lat; label side right / left / below), arcs carry coins | LOCKED |
| Money flow | `infographics.money_flow` | boxes pop in, arrows draw with amounts (two-way pairs sit side by side), coins keep flowing; '-' label = orange loss | LOCKED |
| Donut | `infographics.donut` | segments sweep in, main share counts up in the middle, labels pop | LOCKED |
| Icon count | `infographics.icon_count` | rows of people, `hi` of them light up gold (orange for losses): "3 IN 10 AMERICANS" | LOCKED |
| Size comparison | `infographics.size_compare` | cash stacks grow to true scale side by side, values count, biggest glows | LOCKED |
| Ranking | `infographics.ranking` | countdown list, rows slide in from last place, bars fill, #1 glows and shines | LOCKED |
| Connection board | `infographics.connection_board` | cards pin onto cork, red string pulls tight between them with labels | LOCKED (QA: string labels must not touch cards) |
World map: not built yet (needs real country outline data) - add the first time a story needs it.

## Motion pack (`engine/mograph.py` + `engine/transitions.py`, engine upgrade 6) - LOCKED by the owner 3 Dec 2026
Movement techniques studied from a motion-template reference (owner, 2 Dec 2026) and rebuilt from scratch in OUR look - no design,
logo, colour scheme or picture of the reference copied. Each is f(c, t, ...) with t = seconds since it started; most take out= for
a matching exit. Test: scratch demo clips on flat sets with generic characters.
| Name | Key | What it does |
|---|---|---|
| Redaction bar | `mograph.redact` | black bar over a face / line, faint REDACTED, tilts into a gold title |
| Scramble | `mograph.scramble` | two bars of scattered letters collapse into one word ("CLASSIFIED") |
| Strike-through swap | `mograph.strike_swap` | orange line strikes the claim, the truth drops in gold |
| Dot pill | `mograph.dot_pill` | dot pops up, stretches into a label, shrinks back on exit |
| Focus brackets | `mograph.focus_brackets` | four gold corners fly in to frame something (+ label) |
| Arrow burst | `mograph.arrow_burst` | arrow draws itself and bursts at the tip |
| Circle text | `mograph.circle_text` | circle draws around a phrase, letters tumble into place |
| Slash title | `mograph.slash_title` | line shoots out, thickens into a slanted gold bar, title appears |
| Box title | `mograph.box_title` | border draws around stacked words rising into place |
| Pill tags | `mograph.pill_tags` | pills grow from dots, gold highlight slides between them |
| Bottom fact bar | `mograph.bottom_bar` | full-width bar rises from the bottom (icon, title, source line) |
| Picture card | `mograph.pip_card` | framed card pops into a corner, swaps pictures with a flash |
| Titles (11) | `lines_title` `spaced_title` `word_reveal` `letter_block` `hashtag` `swing_title` `bar_title` (+outline) `drop_letters` `cursor_type` `outline_pill` `swoosh_tag` | kinetic title styles |
| Logo morph | `mograph.logo_morph` | dot -> ring -> rounded square -> logo (company marks, CLAUDE.md 3b) |
| Corner badge | `mograph.corner_badge` | small badge pops into a corner with a bob |
| Intro badge | `mograph.dot_badge` + `char_face(who)` | dot drops, grows into a round portrait, name slides out |
| Motion bits | `spin_ring` `star_burst` `speed_dashes` `chevrons` | accents that point at or punctuate a moment |
| Transitions (9) | `'circle' 'shutter' 'split' 'slash2' 'box' 'blob' 'tiles' 'iris' 'edges'` | new shot joins (shot['trans']) |

## Brand vignette (LOCKED by the owner 3 Dec 2026) - `engine/brandvig.py`
Automatic in `shots.wide` / `shots.closeup` on every `flat/*` set: background-only navy edges + gold touch around the subject.
`subject=(x, y)` on `shots.wide` moves the centre (default: the characters' upper bodies); `brandvig.ON = False` turns it off for a video.

## Paper props (LOCKED by the owner 3 Dec 2026) - `engine/paper.py`, `from engine import paper`; draw `paper.<key>(c, x, y, rot=...)` centred at (x, y)
Style is fixed (see BRAND.md "Paper props"); words and numbers change per story. Catalogue `experiments/asset-showcase/props_1..4.png`,
scene tests in the flat-vector sets with the cast `still6_1..5.png` (`showcase6.py`). New paper props are built only from `card / sheet / T / bars / stamp / squiggle`.

| Key | What it is |
|---|---|
| `bank_check` | pale-blue bank check: bank, payee, amount, words line, signature |
| `invoice` | invoice with line items, coral DUE total, UNPAID stamp |
| `bank_statement` | blue-header statement, dated rows, coral negative balance |
| `final_notice` | cream envelope with FINAL NOTICE stamp |
| `sticky_note` | yellow sticky note, taped, handwritten (`text=` 3 lines) |
| `newspaper_clip` | torn newspaper clipping (`head=`), auto-fit headline |
| `pie_card` | graph-paper pie chart with legend (`parts=`) |
| `price_tag` | string price tag, old price struck, new price coral (`old=`, `new=`) |
| `calendar_page` | tear-off calendar page (`mon=`, `day=`, `dow=`) |
| `contract` | agreement with signature and gold seal |
| `iou_note` | handwritten I.O.U. on ruled paper |
| `ticker_tape` | stock ticker strip, coral falls / blue gains (`items=`) |
| `tax_form` | tax return form with boxes and checkboxes |
| `coupon` | dashed-border coupon with fine print |
| `eviction_notice` | coral-header notice to vacate, "30 DAYS" |
| `debt_meter` | gauge blue-gold-coral, needle (`level=`, `label=`) |
| `bond_certificate` | cream treasury bond with gold borders and seal |
| `loan_letter` | loan decision letter with DENIED stamp |
| `budget_list` | handwritten budget, zero lines struck in coral |
| `compare_card` | two-line chart, PRICES (coral) vs PAY (blue) |
| `chart_card` | pinned graph-paper card: big number + line, rising blue / falling coral (`big, sub, up=`) |
| `bar_card` | dotted-paper bar chart (`title, bars=[(label, frac, colour)]`) |
| `receipt` | torn typed receipt, items, coral total, stamp (`title, items, total, stamp_txt`) |

## Icons (imported 3 Dec 2026 - LOCKED by the owner 3 Dec 2026) - `assets/icons/<pack>/<name>.png`, drawn with `widgets.icon(c, name, x, y, u, size=160, rot=0)`
Owner's icon packs, copied in and shrunk to 512 px PNG with a see-through background. They're glossy 3D renders, so use them small: on screens,
phones, desks, next to tags or in counters, never as big scene props. More packs are coming; each one gets its own folder under `assets/icons/`.

| Pack | Folder / key | What it is | Status |
|---|---|---|---|
| 3D Premium (black + gold) | `3d-premium` (default) | 122 icons, matches our navy/gold palette | LOCKED |

**3d-premium names (122):** `3d-coin`, `3d`, `at`, `axe`, `back`, `backward`, `bag`, `battery`, `bell`, `blender`, `bookmark-fav`, `bookmark`, `boy`, `brush`, `bucket`, `bulb`, `calculator`, `calender`, `call-end`, `call-in`, `call-missed`, `call-only`, `call-out`, `call-ringing`, `camera`, `can`, `chart`, `chat-bubble`, `chat-text`, `chat`, `chess`, `circle`, `clock`, `colour-palette`, `computer`, `copy`, `credit-card`, `crown`, `cube`, `cup`, `dollar`, `eth`, `euro`, `explorer`, `eyedropper`, `figma`, `file-fav`, `file-new`, `file-text`, `file`, `fire`, `flag`, `flash`, `folder-fav`, `folder-new`, `folder`, `forward`, `gift`, `girl`, `glass`, `gym`, `hash`, `headphone`, `heart`, `key`, `lab`, `link`, `location`, `lock`, `locker`, `magic-trick`, `mail`, `map-pin`, `medal`, `megaphone`, `mic`, `minecraft`, `mobile`, `money-bag`, `money`, `moon`, `music`, `next`, `notebook`, `notify-heart`, `painting-brush`, `painting-kit`, `pause`, `pencil`, `picture`, `pin`, `play`, `plus`, `pound`, `puzzle`, `rocket`, `roll-brush`, `rupee`, `scissor`, `setting`, `shield`, `sphere`, `star`, `sun`, `takeway-cup`, `target`, `tea-cup`, `text`, `thumb-down`, `thumb-up`, `tick`, `toggle`, `tools`, `trash-can`, `travel`, `trophy`, `umbrella`, `video-cam`, `wallet`, `wifi`, `yuan`, `zoom`

## Sound effects (imported 3 Dec 2026 - LOCKED by the owner 3 Dec 2026) - `assets/sfx/<category>/<name>.flac`, used in shots as `(t, 'lib:<name>')`
The owner's 71-file SFX pack, with the duplicate copies removed, converted to mono 48 kHz FLAC (lossless, about half the size of WAV).
In a shot's `sfx`: `(t, 'lib:whoosh-deep')`, or `(t, 'lib:typing-mac', dur, gain)` to cut a long loop to `dur` seconds with a fade.
The code-made SFX (`audio.SFX`: stamp, coin, cash, whoosh...) still work as before. Every new pack gets its own category folder.
Left out on purpose: the Mario coin sound (Nintendo) and the Windows XP error sound (Microsoft); both are copyrighted and get Content ID claims.
`bass-drop` came from a YouTube rip with no known source, so treat it as "check before use".

| Category | Names | Status |
|---|---|---|
| camera | `camera-shutter`, `camera`, `shutter-2`, `shutter` | LOCKED |
| clock | `clock-ticking-fast`, `clock-ticking` | LOCKED |
| counter | `digital-counting-short`, `digital-counting`, `display-digits-1`, `display-digits-2`, `display-digits-3`, `display-digits-4` | LOCKED |
| impact | `bass-drop`, `boom-cinematic`, `boxing-bell`, `braaam-easy`, `braaam-swell`, `piano-hit-muffled`, `punch`, `thud-heavy` | LOCKED |
| money | `cash-register-kaching`, `cash-register-purchase`, `cash-register`, `chaching`, `money` | LOCKED |
| music | `podcast-talk-bed` | LOCKED |
| paper | `highlighter`, `paper-crumple`, `paper-flip`, `paper-pack`, `paper-slide`, `pencil`, `writing-1`, `writing-2` | LOCKED |
| reaction | `awww`, `crowd-shocked`, `fart`, `hmmm`, `kids-yay`, `party-horn` | LOCKED |
| riser | `ascending`, `riser-reverse`, `riser-suction`, `riser-suspense` | LOCKED |
| typing | `key-press`, `typing-digital`, `typing-keyboard-1min`, `typing-keyboard`, `typing-mac`, `typing-phone` | LOCKED |
| ui | `bell-ding`, `censor-beep`, `click-mouse-2`, `click-mouse`, `click-pop-hard`, `click-transition`, `click`, `correct-2`, `correct`, `data-loading`, `glitch`, `good-idea`, `hacking`, `menu-select`, `message`, `notification-idea`, `ping`, `pop-2`, `pop-bubble`, `pop-suction`, `pop-up`, `pop`, `scifi-pack`, `scifi-ui`, `walkie-beep`, `wrong-2`, `wrong` | LOCKED |
| whoosh | `lens-flare`, `swipes`, `swish-cutscene`, `swish-jump`, `whoosh-building`, `whoosh-clean`, `whoosh-deep`, `whoosh-echo`, `whoosh-fast-2`, `whoosh-fast`, `whoosh-long`, `whoosh-memory`, `whoosh-pack`, `whoosh-plain`, `whoosh-short`, `whoosh-simple`, `whoosh-wind-transition`, `whoosh-wind` | LOCKED |

## "The $4.5 Billion Heist That Paid for The Wolf of Wall Street" (Jho Low, 3 Dec 2026) - LOCKED by the owner 3 Dec 2026
Code: `videos/jho-low/` (`jl_sets.py`, `jl_props.py`) + `engine/cast.py`. Previews: `character_preview.py`, `jl_sets.py`, `jl_props.py` (stills, local `previews/`).
### Characters
| Name (on screen) | Key | Look | Status |
|---|---|---|---|
| Jho Low (REAL, charged, denies wrongdoing) | `jholow` | round full face, thin rect glasses, side-parted black hair, dark suit, open collar, gold watch | LOCKED |
| Najib Razak (REAL, convicted) | `najib` (`hat=True` = songkok) | grey-black combed hair, pencil moustache, dark suit, dark-red tie | LOCKED |
| Tim Leissner (REAL, pleaded guilty) | `leissner` | swept-back sandy-grey hair, navy suit, light-blue tie, cufflinks | LOCKED |
| Roger Ng (REAL, convicted) | `rogerng` | buzz cut, glasses, grey suit, navy tie | LOCKED |
| Pras Michel (REAL, convicted) | `pras` | short beard, close-cropped hair, black suit open collar, gold chain | LOCKED |
| The Pit Boss / Dealer / Bartender / Officer (Malaysia police, `hat=True`) / Spokesman | `pitboss` `dealer` `bartender` `mypolice` `spokesman` | see `pv_roles.png` | LOCKED |
Kit options: `hat_style='songkok'`, `vest_stripes=False` (opt-in).
### Places (flat-vector, brand vignette automatic) - `ES` names `flat/jl_*`
`premiere` `kl` `fund` (vault) `penang` (day) `lounge` `strip` `casino` (+baccarat fg) `ballroom` `goldman` `sea` (yacht) `bali` (day) `fbi` (+desk fg) `doj` `polling` (day) `raid` `klcourt` (day) `studio` (day) `desert` (day) `court` (+dock fg) `cell` - all LOCKED.
### Props + logos (`videos/jho-low/jl_props.py`) - LOCKED
film reel + frame border, movie ticket, blueprint (plan to loot), big IOU, 1MDB bond + stack, chip stack/tower, cake (burst), party invite, PetroSaudi sign, oil rig, GOOD STAR mailbox, name plate (flip), bank tray, money pipe, gift box, gold statuette, jewelry case, handbags, evidence cart + SEIZED tag, WANTED poster, pardon form, asset list, ballot box, shredder, 1MDB sign, flags (MY UAE SA ID US CN), world map, logos (Goldman, 1MDB, Red Granite; colours to verify before render, sources.md).
### Props batch 2 (`videos/jho-low/jl_props2.py`) - LOCKED by the owner 3 Dec 2026
passport (London / Philadelphia stamps), org chart, family tree, prison calendar, cell door (timer + name plate), stadium, silhouette (lit / X / ID badge / holding bill), mansion photo, results board (election flip), 401(k) statement, banner, police tape, gavel, money bag, whale shadow, reel last frame, wire check (`wire_check`: wire-transfer slip with empty amount field for a counter), PM statement (`pm_statement`), IOU card (`iou_card`).
Preview: `python videos/jho-low/jl_props2.py` -> `previews/props2_1.jpg` (local).

## Full fix pass assets (Jho Low, 4 Dec 2026) - PENDING the owner's look approval (preview stills need the owner's OK)
| Name | Key / code | What | Status |
|---|---|---|---|
| Parchment stage | `stages.py` `'parchment'` | Aged, torn paper sheet on navy, calm and low contrast; for maps, diagrams, number examples (n009, n047, n067, n109) | PENDING |
| Calm room | `shots.wide(..., calm=True)` | The scene's own set, blurred + light navy wash, behind information shots | PENDING |
| Contact shadow | `actor.contact_shadow`, `actor.SHADOW` | Soft navy oval directly under every character's feet (engine-wide) | PENDING |
| Seamless transitions | `transitions.py` `through`, `whip`, `objwipe`, `flash` + budgeted `auto()` + `TR.SFX` | Push-through a point, whip pan, object (head-and-shoulders) wipe, camera-flash white-out | PENDING |
| SFX families | `engine/sfxmix.py` | Swaps repeats for same-job sounds, pitch/level jitter on repeats | PENDING |
| Premiere press pen | `jl_sets.L_premiere` `PRESS` | Six photographers behind the rope posts, each flashing their own camera | PENDING |
| Walking silhouettes + fund ID card | `shots.py` `walker()`, `id_card()` (n011-n012) | Figures walk in / out; ID card JOB TITLE: NONE slides up | PENDING |
| Quiet street (day) | `flat/jl_street_close` (`jl_sets._quiet_road`) | The locked `flat/street_day` picture with its two painted-in cars taken out; far-sidewalk walkers only. For close shots where big characters stand on the crossing (n028) | PENDING |

## engine3d places + pieces (Jho Low hook test, 4 Dec 2026) - CREATED (Claude), owner liked the test ("mind blowing"); reusable (CLAUDE.md 3f)
3D, flat-vector look (soft gradients, no outlines, warm lights on navy nights). Code: `engine3d/src/places.tsx`, `engine3d/src/kit3d.tsx`,
scenes in `engine3d/src/scenes/JhoLowHook.tsx`. Python side (cast frames, papers, tags, sound): `videos/jho-low/scenes3d/hook.py`.
| Name | Code key | What it is | Status |
|---|---|---|---|
| Premiere red carpet (NY) | `JhoLowHook.tsx` `Carpet` | Theatre facade, marquee with chasing bulbs, glass doors that open, rope posts, faceless photographers with flashes, W 54 ST sign, a yellow cab passing the lens, lit NY skyline | CREATED (Claude) |
| Cinema auditorium | `Cinema` | Rows of red seats with silhouette heads, wall sconces, projector beam with dust, screen with a live 2D movie (generic broker grabbing cash) | CREATED (Claude) |
| Projection booth | `Booth` | Projector with spinning reels, desk lamp, film can, DOJ case file + film budget (paper.py), gold STOLEN FUNDS - ALLEGED stamp drop, rear window to the city | CREATED (Claude) |
| Wall Street at night | `Manhattan` | Street canyon of lit towers, columned exchange facade (no logo), WALL ST / BROAD ST signs, street lamps; the camera cranes up into the sky | CREATED (Claude) |
| Globe | `Globe` | Navy 3D Earth with our 2D map's continents (`hook.py` `globe_tex`), turns from America to Malaysia, gold Malaysia highlight + MALAYSIA label | CREATED (Claude) |
| Kuala Lumpur skyline | `KL` | Petronas twin towers (tiers + spires + skybridge) over a lit city, night | CREATED (Claude) |
| FBI case board | `Board` | Cork board with three photos (movie, KL, 1MDB vault), red strings drawn live, blinds, US flag, filing cabinet, clock; Agent + Analyst (locked cast) | CREATED (Claude) |
| 1MDB vault (HERO OBJECT) | `Vault` | Round steel door that swings open, 1MDB plate + Malaysian flag, empty shelves, flickering lamps, orange counter on the vault's own display | CREATED (Claude) |
| Through-object hand-over | `JhoLowHook` segment list `into: 'push' / 'dissolve'` | The camera pushes into an object (door, window, photo) and the next place opens from it | CREATED (Claude) |
| Reusable 3D pieces | `places.tsx`: `Tower`, `Skyline`, `Sign`, `Bulbs`, `Silhouette`, `Wall`; `kit3d.tsx`: `Glow`, `Beam`, `Pic`, `BrandVig`, `Captions`, `LowerThird` | Building blocks for every engine3d place | CREATED (Claude) |

## "How Elon Musk Became the First Trillionaire" (5 Dec 2026) - characters LOCKED by the owner 5 Dec 2026
| Name | Code key | What it is | Status |
|---|---|---|---|
| Elon Musk (adult) | `cast.py` REAL `musk` | thick dark hair swept back, longer jaw, black crew-neck T-shirt with a Tesla chest logo, dark jeans; tag 'Elon Musk' | LOCKED |
| Elon Musk, 17 | `musk_teen` | skinny, messy brown hair, grey hoodie, navy jeans (1989, Canada) | LOCKED |
| Elon Musk, 12 | `musk_kid` | small, messy light-brown hair, navy school blazer, gold tie (Pretoria) | LOCKED |
| Elon Musk, 1995 (Zip2) | `cast.py` CAST `musk_1995` | the locked adult Musk with NO chest logo (Tesla did not exist yet) | LOCKED (owner approved the finished video, 6 Dec 2026) |
| The NASA official | ARCHETYPES `nasa` | navy suit, NASA-blue tie + lanyard badge, glasses | LOCKED |
| Tesla chest logo | `logos.tesla` (`chest='tesla'`) | Tesla-red roundel with a rough white T, drawn fresh (rule 3b) | LOCKED |
Reused for this video: `banker` (the banker), `clerk` (the teller), `saver` (the shareholder).
| First City Bank lobby (engine3d) | `engine3d/src/scenes/ElonPlaces.tsx` `BankLobby` + `BankFront` | navy walls, walnut + brass teller counter with 4 glass windows (tellers waist-up behind, `hideBelowM`), queue rope + faceless customers, gold bank name, wall TV "WORLD'S RICHEST" (hero object, `boardTex`), open vault, NEW ACCOUNTS / LOANS · MORTGAGES desks, HOME / STUDENT / AUTO LOANS + SAVINGS & CDs / CHECKING / CREDIT CARDS posters, ATM, brochure rack, standee, guard | LOCKED (owner, 5 Dec 2026) |

## "How Elon Musk Became the First Trillionaire" - props + places built 5 Dec 2026 (QA'd, 3 rounds) - LOCKED (owner approved the finished video, 6 Dec 2026)
Paper props (`videos/elon-trillionaire/props_elon.py`, paper.py look, LOCKED style): Blastar check ($500), $22M check, X.com business card, one-way boarding pass,
student ID (Day 2), loan application + DENIED stamp (gold), payroll stub ($0 / STOCK ONLY), CEO pay contract (open / CANCELED orange / RESTORED gold), NASA folder (12 FLIGHTS $1.6B),
generic tax return, stock certificate, FAX "FUNDING CLOSED".
3D props (`engine3d/src/scenes/ElonPlaces2.tsx`): `CashCart`, `Rocket` (Falcon-style), `Roadster` (+ chassis), `Plate` ($234), TWITTER sign, `Sign3` (any sign), `boardTex` (richest-list TV).
Round 3 (5 Dec 2026), LOCKED: paper props `check_ebay` ($1.5B PayPal sale), `check_twitter` ($44B), `check_allin` (Dec 2008, no amount), `loan_form_blank` (stamp lands live); sawmill shot (S20b), PENN dorm sign, optional launch tally; acting idle variants in `videos/elon-trillionaire/scenes3d/full.py` CAST.
3D places: `Farm` (Saskatchewan: barn, grain bin, tractor, fence, farmhouse), `Sawmill`, `Dorm`, `Zip2Office` (couch + CRT desks), `LaunchPad` (atoll, rocket, 0 FOR 3 board, optional fire),
`TeslaShop` (2008, Christmas lights), `NasaOffice`, `ShareholderHall` (FOR / AGAINST screen, voting cards), `NasdaqTower` (SPCX); earlier: `BankLobby` + `BankFront` (LOCKED), `PretoriaStreet`,
`SchoolStairs`, `HospitalRoom`, `KidBedroom` (`ElonChildhood.tsx`). QA log: `qa/elon-issue-log.md`.

## Elon video - small items + full composition (6 Dec 2026) - LOCKED (owner approved the finished video, 6 Dec 2026)
`engine3d/src/scenes/ElonItems.tsx`: `Corridor3` (SPACEX / TESLA / SOLARCITY doors), `VaultRoom` (full / empty, round door, cash carts), `Nursery`, `ShopOffice` (desk, phone, payroll window), `DeskPhone`, `FaxMachine`, `classPhotoTex` + `Frame`, `Kitchen`, `CourtDesk`, `Airplane`, `CampusGate`, `SchoolHall`, `TwitterTower` (crane + hoisted sign), `RocketLaunch` (lift / wobble / explode), `Confetti`, `ClapSilhouette`, `MarkSign` (rough company plates). Preview: composition `ElonItemsPreview`.
`ElonKit.tsx` (overlays: paper props with counters ON them, date tags, typed cards, stamps, chapter cards, hero-TV states) + `ElonFull.tsx` (70-shot composition `ElonFull`); Python side `videos/elon-trillionaire/scenes3d/full.py`, `export_endscreen.py`.

## Elon video - flat 2.5D "fake 3D" style (5 Dec 2026) - LOCKED (owner: "mindblowing ... everything on point", on `previews/flat_trial_bank30_v4.mp4`)
Replaces engine3d for this video (no Chrome / GPU; ~2 min per 30 s on the PC). Code: `videos/elon-trillionaire/flat_trial_bank30.py` (opening 0-32.5 s).
| Name | Code key | What it is | Status |
|---|---|---|---|
| First City Bank lobby (flat 2.5D, night) | `far()` `near()` `fore()` + `build()` | navy walls, brass cornice, pendant lamps, gold FIRST CITY BANK, open vault with gold bars, wall TV, loan posters, walnut + brass counter with 4 glass windows, marble floor, red velvet rope; drawn once at 2x, brand vignette baked | LOCKED |
| One continuous camera | `cam_scene()` `cam_path()` `mono()` + `SHOTS` | layers move at different speeds (far .75, actors 1.0, near 1.12, fore 1.6); dives INTO the TV / terminal and back out, never a cut | LOCKED |
| Dark monitor screens | `dark()` `topbar()` `ticker()` `screen_body()` `terminal()` | navy grid that drifts, white text, gold money; calendar flip, rocket, bell, price line, clock, net-worth counter, rewind, zero counter | LOCKED |
| Translucent black silhouettes | `sil()` `people()` | faceless, all the same, arms + legs, contact shadow; phones + flashes | LOCKED |
| Cinematic title / chapter card | `cards()` `flat25.cine_bg()` `cine_text()` `letterbox()` | the next place out of focus under a deep navy grade + soft gold light (no stars / dust, owner 5 Dec 2026), pulls focus into the place; letterbox bars, light sweep; just the chapter title, no "Chapter N" | LOCKED (background changed by the owner 5 Dec 2026) |
| Real-voice timing | `flat_words_0_33.json` + `wt()` `_real_caps()` | Whisper word times from the real mix; every picture and caption sits on its spoken word | LOCKED |

### Chapter 1 places + props in the flat 2.5D look (5 Dec 2026) - LOCKED (owner approved the finished video, 6 Dec 2026), code `videos/elon-trillionaire/flat_ch1.py`, shared kit `flat25.py`
| Name | Code key | What it is | Status |
|---|---|---|---|
| Pretoria street at night | `STREET` (`st_sky` `st_main` `st_fore`), `house()` `garden_wall()` `jacaranda()` `street_lamp()` | red face-brick houses with corrugated red roofs, white burglar bars, stoeps, garden walls with iron gates + brick pillars, purple jacaranda trees + fallen petals, street lamps, the Union Buildings floodlit on the far hill, city lights; live nursery window (crib + mobile) and brass gate plate | LOCKED |
| His 1980s bedroom (night) | `BEDROOM` (`bd_main` `bd_near`), `shelf()` `desk_back()` `desk_front()` | window + curtains + jacaranda, SPACE rocket poster, bed + patterned bedspread, nightstand lamp, shelf with sci-fi paperbacks + maroon/gold encyclopedia A-X + comics, open door, desk with beige home computer, small TV monitor (live screen), joystick, cassette deck, lamp, world map (live pin) | LOCKED |
| Family hall (night) | `HALL`, `crayon_family()` `headlights()` | front door, window, hall table + lamp + vase, two suitcases, coat rack; a child's stick-figure drawing that tears in two; car lights sweeping the wall | LOCKED |
| Father's door (night) | `FATHER`, `quote_card()` | heavy panelled door, moonlit window, sconce, framed landscape; typed quote card pinned to it + yellow sticky note | LOCKED |
| School corridor + concrete stairs (day) | `SCHOOL`, `boys()` `falling_bag()` `wall_shadows()` `bell_ring()` | cream walls, green dado, high windows + light shafts, classroom doors, notice board, crest, red wall bell, pillar, 12 concrete steps with railing, bright landing window; faceless older boys, tumbling school bag, growing shadows | LOCKED |
| Hospital room (night) | `HOSP`, `ecg()` `bandage()` | blinds + moon, heart monitor (live ECG, flat line hand-over), IV pole, bed with rails + blanket (front layer), visitor chair with his bag, cabinet + flowers, GET WELL card | LOCKED |
| Screens | `basic_screen()` `blastar_screen()` | generic 80s BASIC listing (typed live); the Blastar game (stars, ship, alien saucers, laser, explosion) | LOCKED |
| Blastar magazine + his first check | `magazine()` `check()` `desk_check()` | magazine cover (BLASTAR, ship art, no real masthead) landing on the desk; paper-prop check "Elon Musk" with the amount counting to $500 ON it, held in both hands -> raised -> at his side | LOCKED |
| Camera kept inside the picture | `cam()` | clamps every camera path so no frame shows past a place's edge | LOCKED |
| Elon video, Ch2-5 places (flat 2.5D) | `flat_ch2.py` `flat_ch3.py` `flat_ch4.py` | plane + oval window, farm/sawmill, dorm, Stanford quad, Zip2 office, bank counter close-up, vault (carts), nursery, vault corridor (SPACEX / TESLA / SOLARCITY doors), Omelek launch pad, Tesla shop (day + night), bank loan desk, NASA office, kitchen, boardroom, Twitter tower (night, crane + sign), courtroom, shareholder hall, Nasdaq tower + LED screen, dinner table, school stairs callback | LOCKED |
| Hero TV "richest people" ranking | `flat_ch4.rank_tv()` | bank-lobby wall TV: sorted bars (Musk gold), #1 badge, 42% pie, $1T counter, orange loss label, gap bracket, rows go dark except MUSK, final flicker | LOCKED |
| Elon video props | `props_elon.py`, `flat_ch4.tesla_cert()` `bird()` `tesla_mark()` | payroll stub, pay contract (blank / round red CANCELED / gold RESTORED stamps), Tesla share certificate, NASA folder, tax form, fax, Twitter sign (rough bird), cash vs stock pile | LOCKED |
| Whole-video renderer | `videos/elon-trillionaire/flat_full.py` | opening + flat_ch1..4 + end screen; `still T..`, `seg A B`, or full render | LOCKED |

## "How GTA 6 Sold $3.79 Billion in One Day" (7 Dec 2026) - flat 2.5D, Vice City neon palette (THIS VIDEO ONLY: brand colours off, no characters)
Code: `videos/gta6-one-day/flat_gta.py` (kit), `places_hook.py` + `places_all.py` + `places_extra.py` (places), `render_library.py` (library stills), `gta_base.py` (generic flat 2.5D helpers copied from `flat25.py`). Plan: `visual_plan.md`.
| Name | Code key | What it is | Status |
|---|---|---|---|
| Vice City palette | `flat_gta` PINK / YEL / LOSS / CYAN / VIOLET / MINT / PANEL, `SUNSET` `NIGHT` `DAY` | neon pink accent, sun-yellow money, red-orange losses, cyan tags, deep purple panels; sunset / night / day skies | CREATED (Claude) |
| Skies | `sky(kind, sun)` | multi-stop sunset with low sun + flat clouds, purple night with moon, Miami-blue day | CREATED (Claude) |
| Neon tubes | `neon_text()` `neon_path()` `neon_rect()` | glow + tinted tube + white core; `on` dims for flicker / switching on | CREATED (Claude) |
| Palm tree | `palm(mode=day/night/sil)` | curved ringed trunk, 9 drooping fronds with leaflet cuts, coconuts; uplit at night, silhouette at sunset | CREATED (Claude) |
| Ocean Drive art-deco hotel | `deco_hotel()` | pastel block, stepped centre fin, eyebrow ledges, portholes, lit windows, neon roof trim, vertical neon sign, awning entrance | CREATED (Claude) |
| Jointless crowd silhouette | `crowd_sil()` `crowd()` | ONE smooth outline (head into shoulders, arms in the body, legs one shape), cap / ponytail / backpack variants, contact shadow (FIXES 72) | CREATED (Claude) |
| Sports car (side) | `car()` | low wedge body, dark glass, rims, head / tail lights, neon underglow at night | CREATED (Claude) |
| Logos (rough 2D, rule 3b) | `gta6_logo()` `rockstar_logo()` `taketwo_logo()` | GTA VI gradient 'VI' (colours to sample from official art), Rockstar yellow R*, Take-Two wordmark | CREATED (Claude) |
| GTA VI box (hero 2) | `gta_box(state=closed/open)` `cover_art()` | our own sunset cover + rough logo, CODE IN BOX band; open = code card + EMPTY disc tray | CREATED (Claude) |
| Code card | `code_card(state=code/blank/redeemed)` | download-code card, blank code, round ALREADY REDEEMED stamp | CREATED (Claude) |
| $79.99 receipt (HERO) | `receipt(shown, slices, cut)` | thermal paper prints down, MIDNIGHT GAMES 11/19/2026, TOTAL $79.99 in pink, barcode; slice bands for chapter 4 | CREATED (Claude) |
| Neon display | `display()` | dark purple screen in a neon frame, value auto-fits with padding (counters on their object) | CREATED (Claude) |
| Tag / date tag / chapter card | `tag()` `date_tag()` `chapter_card()` `cine_bg()` | neon-edged purple pills; chapter page = next place blurred + white title + pink neon rule + cyan sub-line | CREATED (Claude) |
| Midnight game store (inside, night) | `places_hook.STORE` | shelves of boxes on brackets, MIDNIGHT LAUNCH neon on chains, countdown TV (`st_tv`), register with $79.99 display, receipt printer (`PRINT_SLOT`), card reader; window to the street + the waiting line; counter front + box pyramid table in `fore` | CREATED (Claude) |
| Midnight game store (outside, night) | `places_hook.STORE_FRONT` | deco block with glass shop front, MIDNIGHT GAMES neon, line of silhouettes behind a rope, palms in planters, parked car, shiny street | CREATED (Claude) |
| Neon Miami / Ocean Drive | `places_hook.MIAMI_SUNSET` `MIAMI_NIGHT` | sunset (sun path on the bay) or night (lit towers); downtown across the bay, causeway lights, 9 deco hotels with neon signs, palms, sports cars, crowd, framing fronds | CREATED (Claude) |
| Living room with console (night) | `places_all.LIVING` (`TV_RECT`) | couch, coffee table + controller, TV on a stand with console, window to the night city; screens: countdown / ENTER CODE / DOWNLOADING / PLAY | CREATED (Claude) |
| Pre-order warehouse | `places_all.WAREHOUSE` (`wh_display`) | two racks of GTA VI box pallets + middle aisle, parked forklift, neon shipping display with the counter | CREATED (Claude) |
| Cinema front + box-office board | `places_all.CINEMA` (`boxoffice_board`) | NOW SHOWING marquee with bulbs, ticket window, poster frame, silhouette line, ENDGAME $2.80B vs GTA VI $3.79B board | CREATED (Claude) |
| 2013 game store (flashback) | `places_all.STORE2013` (`CRT_SALES`) | GTA V pyramid, $59.99 stickers, CRT sales screen, LAUNCH TONIGHT banner; sunset flashback tint, live screens untinted on top | CREATED (Claude) |
| Console generations shelf | `places_all.CONSOLES` (`console(gen)`) | three shelves, three generic console generations, the same old GTA box on each; `console(gen=3)` white-fin console (black core, two white fins), `console(gen=4)` black tower (vented top, green glow) - generic shapes, no product art (QA 7 Dec) | CREATED (Claude) |
| Release row of boxes | `places_all.RELEASE_ROW` (`old_box(ed)`) | GTA III / IV / V boxes on a lit shelf with sales bars, empty slot for VI | CREATED (Claude) |
| Budget office | `places_all.BUDGET` (`ledger()`) | locked BUDGET filing cabinet, desk + chair, binder shelf, lamp, night window; $265M ledger on a clipboard | CREATED (Claude) |
| Arena + jumbotron | `places_all.ARENA` (`jumbotron`, `SCORE_ROWS`) | empty seat rows, hanging jumbotron with best-seller rows | CREATED (Claude) |
| Dundee office 1997 (flashback) | `places_all.DUNDEE` | small office, beige PC + CRT with a top-down city, tenement window | CREATED (Claude) |
| New York loft 1998 (flashback) | `places_all.LOFT` | brick walls, moving boxes, rough R* on the door | CREATED (Claude) |
| Billboard square + phone | `places_all.BILLBOARDS` (`BIG_SCREEN`) | framed giant screens on towers, trailer view counter, RECORD ribbon | CREATED (Claude) |
| Studio at night / after firings | `places_all.STUDIO` `STUDIO_FIRED` (`server_alert`) | rows of desks + monitors, server room with red BREACH alert; fired version: cardboard boxes + badges on desks | CREATED (Claude) |
| Courtroom (empty) | `places_all.COURTROOM` (`court_paper`) | judge's bench, generic shield crest, dock, clerk's desk with the cost paper on a clipboard | CREATED (Claude) |
| Release calendar wall | `places_all.CALENDAR` (`calendar_pages(state)`) | FALL 2025 -> MAY 26 2026 -> NOV 19 2026 pages, crossed out in turn | CREATED (Claude) |
| Kitchen table + 401(k) | `places_all.KITCHEN` (`k401`) | table, phone on a stand with the stock screen, statement lying flat | CREATED (Claude) |
| Investor meeting room | `places_all.INVESTOR` (`INVESTOR_SCREEN`) | big screen with bars and Take-Two logo, long table + chairs | CREATED (Claude) |
| Hacker room (no person) | `places_all.HACKER` (`HACK_SCREENS`) | dark desk, three monitors (handle / ransom / download), phone with crypto chart | CREATED (Claude) |
| Live screens (UI kit) | `places_all.scr_*` | countdown, code entry, store checkout with 30% cut, online shop, trailer views, stock, handle, ransom, crypto crash, download / CANNOT RUN / malware, sales bars, editions, top-down city | CREATED (Claude) |
| Used-games bin | `places_all.used_bin()` | wire bin with PRE-OWNED sign, box drop animation | CREATED (Claude) |
| Box mountain (sunset) | `places_extra.BOX_MOUNTAIN` (`MOUNT_SIGN`, `rival_boxes`) | heap of GTA V boxes on an open lot, counter sign on posts on the summit, tiny rival boxes at the foot | CREATED (Claude) |
| City model room | `places_extra.CITY_MODEL` + `city_model(stage)` | model table with a block city that grows 2001 -> 2013 -> 2018 (beach + palms), tiny cranes, clamp lamps | CREATED (Claude) |
| 2008 store (flashback) | `places_extra.STORE2008` (`store2013(ed=...)`) | the 2013 store dressed for GTA IV: IV boxes, APRIL 29 2008, MIDNIGHT LAUNCH | CREATED (Claude) |
| Take-Two tower | `places_extra.TOWER` | NYC night street, office tower with rough Take-Two crown standing on a building-size GTA VI box (scale gag) | CREATED (Claude) |
| Paper props (GTA set) | `press_release` `certificate` `newspaper` `research_report` `pie_handout` `support_ticket` | paper.py look; our own seal / masthead / report header (no real logos except rough Take-Two) | CREATED (Claude) |
| Shelf props | `price_strip` `price_sticker` `coming_soon_shelf` `payroll_pile` | $69.99 / $79.99 shelf strip, red sticker, empty COMING SOON shelf, payroll envelope pile; `gta_shots_c.shelf_close()` = close-up of one shelf (strip + older games + $80 games) on the blurred store, for price beats (QA 7 Dec) | CREATED (Claude) |
| US map + cash slot | `us_map(fill)` `scr_cash_slot(jam)` | rough lower-48 shape filling with box icons; TV screen: real bills in, game cash out (`jam=True`: a rush of bills, taller gold stacks; no label) | CREATED (Claude) |

## The money detective kit add-ons (8 Dec 2026) - preview `characters/detective_preview.py` (sheets in `characters/detective_*.png`)
New optional keys in `kit.draw_char`, default off - every existing look re-drawn pixel-identical.
| Name | Key | What it is | Status |
|---|---|---|---|
| Trench coat | kit `outfit='trench'` (+ spec `belt`, `lapel`) | one garment to the knees: wide notched lapels, turned-up collar, epaulettes, double-breasted buttons, belt + brand-gold buckle, slant pockets | LOCKED (8 Dec, on `detective`) |
| Fedora | kit `hat_style='fedora'` | tapered crown with a centre dent + front pinches, band in `hat_band`, wide snap brim | LOCKED (8 Dec, on `detective`) |
| Magnifying glass | `kit.magnifier(c, x, y, s, arms, side, angle=, skin=)` | dark wood handle, brand-gold rim, glass with a shine, held in the hand | LOCKED (8 Dec) |
| Pocket notebook | `kit.notebook(c, x, y, s, arms, side, skin=)` | cream ruled pad, navy binding, gold elastic, held in the hand | LOCKED (8 Dec) |
| Detective emotions | `characters/detective_emotions.py` `EMOTIONS` | 12 ready face+pose sets for `draw_char` | CREATED (Claude) - owner review |
| New faces (any character) | kit eyes `'happy'`, mouths `'frown'` `'wavy'`, `draw_char(brow_lift=, tear=)` | happy squint, sad frown, nervous mouth, one raised brow, tear | CREATED (Claude) |
| Deerstalker | kit `hat_style='deerstalker'` | Sherlock cap: check tweed dome, front peak, ear flaps tied up with a gold bow | CREATED (Claude) - tried, not picked |
| Inverness cape coat | kit `outfit='inverness'` (+ spec `check`, `check2`) | Sherlock check-tweed coat with a shoulder cape | CREATED (Claude) - tried, not picked |
| Channel profile + banner (detective) | `branding/make_detective_branding.py` -> `profile_detective_800.png`, `banner_detective_2560x1440.png` | profile: detective + gold magnifier, rays, no text; banner: detective pointing, DIRTY DOLLAR, tagline EVERY FORTUNE LEAVES A TRAIL, CASE FILE No. 001 folder + CASE OPEN stamp, evidence board | LOCKED (8 Dec, official channel branding) |
| The detective's office (2.5D) | `videos/gta6-hacker/office25d.py` `frame(c, t, cam, actors)`, `pin_board()` | his home set for THE DIRTY DOLLAR FILES: wooden desk (hides legs, front layer) with green banker's lamp + light pool + dust, typewriter, rotary phone, mug steam, case files; cork evidence board with photos, notes, red string; night city window behind blinds + moonlight stripes; clock, licence, filing cabinet, case boxes; 4 depth layers, camera x/y/zoom gives parallax; brand vignette | CREATED (Claude) |
| Arion Kurtaj | cast `kurtaj` (REAL), `hat=True` | GTA 6 hacker: young, slim, black baseball cap, black face mask (only the eyes + brows show), charcoal hoodie (owner, 8 Dec: the hood looked like a helmet); tag ARION KURTAJ / GTA 6 hacker, 21 | CREATED (Claude) |
| Baseball cap + face mask (any character) | kit `hat_style='cap'` (+ `hat_brim`), spec `mask=True` or a colour | front-view cap with seams, button, curved brim; black mask over nose + mouth with folds + ear loops; off by default | CREATED (Claude) |
| Woolwich Crown Court (day) | `videos/gta6-hacker/hk_places.py` `COURT` + `court_doors()`, `press()` | 1993 modernist light-grey block, glazing bands, entrance block with glass doors (open live), Royal Coat of Arms, name monolith, steps, hedges, trees, railings, lamp post, press photographers with flashes | CREATED (Claude) |
| Budget hotel room (night, reverse angle from the TV) | `hk_places.py` `HOTEL` + `stick()` | TV back in the left foreground with the streaming stick (LED), navy headboard bed, bedside lamp, window + night town, art print, kettle tray; bed base in front hides the sitter's legs | CREATED (Claude) |
| Forum thread on a screen | `hk_places.py` `forum(c, rect, t, t0)` | generic dark forum page; 90 video tiles fill in, count typed on the page | CREATED (Claude) |
| Case file (series opener) | `hk_props.py` `case_folder()` | manila folder, THE DIRTY DOLLAR FILES label, round rubber stamp FOLLOW THE MONEY / CASE 002 (`paper.round_stamp`, slams in), opens to show its contents | CREATED (Claude) |
| Court sentence paper, judge's hand, cost sheet, keyboard, instant photo | `hk_props.py` `court_paper()` `judge_hand()` `cost_sheet()` `keyboard()` `game_photo()` | paper-look props (paper.py); stamps 7 YEARS (red) / RELEASED (gold) via `slam_stamp()` = paper stamp with ONE border, paper backing, slam-in (owner, 9 Dec 2026: the double-border `widgets.stamp` looked messy; vary stamp styles across a video); Rockstar estimate with orange total | CREATED (Claude) |
| Top-down desk | `hk_video.py` `desk_top()` | the detective's desk from above: wood grain, lamp light pool, coffee ring, pen | CREATED (Claude) |
| Hood up (any character) | kit spec `hood=True` (+ `hood_col`, `hood_shadow` 0-1) | hood back framing the head, rim over the forehead, shadow over the upper face; off by default (all other looks pixel-identical) | CREATED (Claude) - tried on the hacker, not picked (looked like a helmet) |
| UK police officer | cast `ukpolice` (`hat=True`) | black peaked cap with the black-and-white check band + silver badge, black stab vest with POLICE patch, white shirt | CREATED (Claude) |
| Crown Court judge (UK) | cast `ukjudge` (`hat=True`) | short horsehair wig (kit `hat_style='wig'`), purple robe, white bands, glasses; no gavel (English judges don't use one) | CREATED (Claude) |
| UK prison / dock officer | cast `ukguard` (`hat=False`) | black sweater uniform, white shirt, black tie, epaulettes, lanyard | CREATED (Claude) |
| Doctor | cast `doctor` (`hat=False`) | open white coat over a blue shirt, glasses, blue lanyard | CREATED (Claude) |
| Kit options: check cap band, wig, vest label | kit spec `hat_check`, `hat_badge`, `hat_style='wig'`, `vest_label` | off by default; all older looks pixel-identical (81-spec regression check) | CREATED (Claude) |
| Seated character helper | `hk_places2.sit_char(c, x, seat_y, s, spec, ...)` | draws any cast member SEATED: head 88 cm above the seat, legs clipped under the seat (measured) | CREATED (Claude) |
| Oxfordshire street (night) | `videos/gta6-hacker/hk_places2.py` `STREET` + `street_life()`, `police()` | red-brick semis, slate roofs + chimney pots, aerials, white doors + fanlights, lit bay windows, one window glowing monitor-blue, hedges, wheelie bins, lamp post, double yellow lines, parked hatchback, church spire on the skyline; police version: blue lights + UK police car (blue/yellow checks) | CREATED (Claude) |
| Teen bedroom (night) | `hk_places2.py` `BEDROOM` + `screens()`, `door_open()` | three monitors (live chat/code), red RGB strip, gaming chair (backrest behind, seat in front), bed, curtains, posters, door to the lit hall; door opens with a faceless parent silhouette | CREATED (Claude) |
| Secure hospital corridor | `hk_places2.py` `HOSPITAL` | one-point corridor, strip lights + floor reflections, dado + handrail, steel WARD 3 door with wired-glass window, hatch, red keypad, CCTV dome, fire-exit sign, bench, barred airlock gate in front | CREATED (Claude) |
| UK Crown Court room | `hk_places2.py` `CROWN` | oak panelling, rough Royal Coat of Arms, raised judge's bench + red chair, clerk's desk, 12-seat jury box, glass dock, counsel's bench with papers, clock | CREATED (Claude) |
| UK phone shop (EE) | `videos/gta6-hacker/hk_places3.py` `SHOP` (+ `ee_mark()`) | brick terrace above, teal EE fascia (rough mark), glass front, SIM ONLY / 5G posters, phone display tables, glass door; cafe next door (awning, tables, lamps, OPEN sign), closed shutter, bus stop, bin | CREATED (Claude) |
| Server room | `hk_places3.py` `SERVER` + `rack_alert()` | rack rows converging, blue/green LEDs, raised-floor tile grid, hung yellow cable trays, strip lights, exit door; one rack floods red | CREATED (Claude) |
| Uber office, San Francisco (night) | `hk_places3.py` `UBER` + `uber_screens()`, `uber_mark()` | SF skyline window (Transamerica pyramid, Salesforce Tower, Bay Bridge lights), black wall with the rough white Uber wordmark, white bench desks, plants; screens go dark one by one | CREATED (Claude) |
| Game studio (Rockstar, night) | `hk_places3.py` `STUDIO` + `studio_screens()` | desks with dual monitors (level views / code; the hacker's message pops on every screen), generic concept-art frames, whiteboard, glass door with the locked rough Rockstar mark, desk lamps, headphones | CREATED (Claude) |
| Rough company marks | `hk_props2.py` `samsung_mark` `ms_mark` `bt_mark` `revolut_mark` `logo_strip()`; `hk_places3.py` `ee_mark` `uber_mark` | colours + sources in `videos/gta6-hacker/sources.md` (BT, Samsung, Uber official; others third-party, EE unofficial) | CREATED (Claude) |
| Hacker-story props | `hk_props2.py` `ransom_note` `gpu` `phones_row` `btc_chest` `badge`/`badge_roll` `bill_card` `scales` (+ `bills_pile`, `birth_card`) `mini_buildings` `stopwatch` `trophy` `clip_thumb` `time_cards` `tally_sheet` `licence_diagram` `diary_page` `trailer_cart` | paper props in the paper.py look, objects flat-vector; real sizes in the docstring (e.g. chest 60 cm, TV 122 cm on a 90 cm cart) | CREATED (Claude) |
| Tech-company staff (Uber / Rockstar) | cast `developer` (headset, slate sweater, lanyard), `developer2` (curly hair, glasses, maroon sweater, lanyard) | generic office developers with NO badge (the reused `engineer` carries a Chinese-flag chest badge - wrong for US / UK companies) | CREATED (Claude) |
| Prison cell (UK, night) | `videos/gta6-hacker/hk_ch4.py` `prison_cell(c, t, lift, phone)` | bunk with thin mattress, steel door with hatch + keypad glow, barred high window, toilet, small desk, scuffed floor; mattress lifts to hide the phone | CREATED (Claude) |
| Midnight launch store | `hk_ch4.py` `store(c, t, boxes, lifted, cheer, queue)` | game-shop front at night, queue behind a rope, stacked boxes that lift off one by one, cheering fans | CREATED (Claude) |
| Living-room TV grid | `hk_ch4.py` `tv_room(c, x, y, w, on, seed)` | a wall of living-room screens, each with its own player and glow | CREATED (Claude) |
| Billboard (street, day) | `hk_ch4.py` `billboard(k, tt, on)` | roadside billboard on a steel frame, lights on cue, used for "free" | CREATED (Claude) |
| Filing cabinet drawer "ON FILE" | `hk_ch4.py` `e4_file` | cabinet drawer slides open, folder tab ON FILE | CREATED (Claude) |
| Charge sheet | `hk_ch4.py` `charge_sheet(c, x, y, w, t, ticks, labels, rot)` | paper-look form, ticks land line by line | CREATED (Claude) |
| Sentence sum card | `hk_ch4.py` `sentence_sum(c, t, t9, t2, t7)` | 9 - 2 = 7 years as a typed sum on paper | CREATED (Claude) |
| Big evidence board (cork wall) | `hk_ch3.py` `big_board` `board_items` `bcam` `board_cam` + `SPOT` slots; `photo`, `pinned`, `string`; `chest_q` state | wall-size cork board for the whole case: photos, cost sheet, clip tiles, bills, red string; one camera pass per chapter; used again in the verdict | CREATED (Claude) |
| Court / money props, chapter 2-3 | `hk_ch2.py` `cell_door` `envelope` `big_screen` `crown` `gauge`; `hk_ch3.py` `price_tag` `clip_tile` `sedan` `judge_sheet` | cell door, ransom envelope, big trailer screen, Crown Court shot helper, risk gauge, price tag, clip tile, sedan, judge's sentence sheet | CREATED (Claude) |
| Diary page + calendar flip | `hk_props2.py` `diary_page`, `hk_ch4.py` `e4_flip` / `e4_cal` | NOV 9 to 16 diary pages; calendar flip to the release date | CREATED (Claude) |
| GTA 6 Hacker video tools | `videos/gta6-hacker/hk_qa.py`, `hk_audio.py`, `owner_voice.py`, `hk_core.py` | QA checker A1-A10 without a render (`qa/gta6-hacker-qa-report.md`); full sound mix with 74 scanned sound cues; narration tightening + word timing; `finish()` fixes repeated transitions | CREATED (Claude) |
