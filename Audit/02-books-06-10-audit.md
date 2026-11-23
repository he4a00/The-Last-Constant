# Editorial & Continuity Audit: Books 6–10 (Chapters 135–274)

> **Scope:** 140 chapters (`d:\The-Last-Constant\Main Chapters\Book 6` through `Book 10`, 28 chapters per book).  
> **Baselines Checked:** `Continuity\continuity-checklist.md`, `Power-System\power-system-overview.md`, `Power-System\mechanics-and-rules.md`, and `Continuity\unresolved-contradictions.md`.

---

## 1. Executive Summary & Mechanical Baseline

### Mechanical Verification (All 140 Files)
- **Total Chapters Audited:** 140 (`0135`–`0274`).
- **Word Count Threshold (`>= 1,150` words):** **PASS** (0 chapters under 1,150 words).
- **Zero Asterisks (`*` / `**`) Policy:** **PASS** (0 occurrences across all 140 files).
- **Canonical Rename (`Ithar` vs. `Magneto`):** **PASS** (0 occurrences of `Magneto`).
- **Forbidden Lowercase `god` / `gods`:** **FAIL (15 files, 17 occurrences)**
  - **Book 6:** `0146_Chapter 146 Smoke on the Horizon.txt` (`gods`), `0152_Chapter 152 The Bridge of the Mortal.txt` (`gods`). *(Note: capitalized `"Gods above"` also appears in `0147`, `0151`.)*
  - **Book 7:** `0168_Chapter 168 Meeting in the Subterranean Vault.txt` (`gods`), `0183_Chapter 183 Light Disguised as Water.txt` (`gods`), `0185_Chapter 185 The Silent Flick.txt` (`gods`), `0187_Chapter 187 The Secret Delegation.txt` (`gods`). *(Also `"Gods above"` in `0167`, `"God"` in `0188`.)*
  - **Book 8:** `0194_Chapter 194 The Frozen Caravan.txt` (`gods`), `0199_Chapter 199 The Anchor in the Quicksilver.txt` (`gods`), `0201_Chapter 201 The Secret Suture.txt` (`gods`), `0216_Chapter 216 Rest in Umbergate's Gardens.txt` (`gods` ×3).
  - **Book 9:** `0234_Chapter 234 The Inoculation of the Mortals.txt` (`god`), `0246_Chapter 246 The Sovereign Concord.txt` (`god`).
  - **Book 10:** `0250_Chapter 250 The Man in the Brown Coat.txt` (`gods`), `0255_Chapter 255 Wren and Selwyn in the Library.txt` (`gods`), `0258_Chapter 258 The Human's Toast.txt` (`gods`).

### Highest-Severity Cross-Arc Findings
1. **Hobbs Teacher / Age Lock Violations (Books 6–8):** `continuity-checklist.md` strictly locks Hobbs as a fellow 20-year-old student brother—**never** a teacher, TA, or older paternal figure. Violated repeatedly in Book 6 (`0138`, `0141`, `0159`), Book 7 (`0168`, `0170`, `0185`, `0190`), and Book 8 (`0197`, `0202`, `0207`, `0209`, `0218`).
2. **Seven Runes / Sigils Cosmology Rewrite (Book 9, Ch. 244):** `0244_Chapter 244 The Council of the Five Sigils.txt` erases Cassian Thorne's **Void Rune** and Corvo Ashwake's **Form Rune**, turning them into the non-canonical **"Iron Rune"** and **"Shadow Ward"** while omitting Ryo, Ilyria, and Amyas.
3. **Critical Geography & Scale Breaks (Books 7–10):**
   - **Nova Inside a 32-Mile Sphere (Book 8):** `0192` & `0218` claim planet Nova is suspended inside a sphere "thirty-two miles across."
   - **Planet-to-Province "Mirror World" Retcon (Book 9):** `0219`–`0220` treat Ilmere as a separate celestial world reached by void-cutter *Zephyr*; `0244`–`0246` retcon it into a province on one contiguous "Mirror World" planet.
   - **Shanli Bilocation & Telemetry Array Drift (Book 7):** Shanli is simultaneously in Aurence Grand Square and 180 ft up in the Clock Tower at 8:00 AM (`0182`–`0185`), and the array moves from under the Grand Library (`0176`) to the university garden / Clock Tower (`0184`).
   - **Kesi Lindqvist Identity Swap (Book 7):** Brian's father Kesi (`0163`, `0166`, `0177`) becomes Brian's 5-year-old little brother replacing Sean (`0188`).
4. **Dax Ferro Profession & Age Drift (Book 9):** Dax shifts from an Aurence canal docker/timber hauler with "forty years of honest mortal existence" (`0221`–`0228`) to a 20-year-veteran "blacksmith" (`0233`–`0246`, and both in `0238`).
5. **Pacing, Motif Fatigue, & Mid-Action Lectures:** Across Books 6–10, Harrow Street callbacks (burnt porridge, Farrow's C-plus midterm, caraway bread, silver bookmark, red-quartz ring) are recited near-verbatim in dozens of chapters, and crises/clashes freeze for multi-paragraph philosophical debates.

---

## 2. Book 6 Audit (Chapters 135–162 | 28 Files)

### 2.1 Power System Errors, Loopholes, & Scaling Drift
- **The Human's Power Contradiction (`0137`, `0145` vs. `0154`):** `0137_Chapter 137 The Scriptorium Council.txt` and `0145_Chapter 145 The Weeping Province.txt` establish that The Human has "no command authority" and only causes passive randomness. Yet in `0154_Chapter 154 Hands on the Stone.txt` (L77–97), he aims his staff at a 400-ton boulder and deliberately turns it into harmless pea-gravel.
- **Shanli's Power Drift (`0155`):** In `0155_Chapter 155 The Scriptorium's Needle.txt` (L23–35), Shanli states she has no electrical Jokin and is mortal, yet fires a silver-blue thread from Ilyria's bookmark across a 3-mile chasm to bridge a severed telegraph line and ring 40 village bells.
- **Hobbs's Bystander Passivity (`0153`–`0156`):** Tier 0 Hobbs stands on the dam delegating while Dax nearly crushes his ribs holding 300M tons of water (`0154`) and 210,000 mortals nearly drown (`0155`–`0156`).
- **Ring Continuity (`0137` vs. `0161`):** `0137` (L7) shows Dax's Sovereign Quartz ring already repaired, whereas Brian's letter in `0161_Chapter 161 The Letters on Harrow Street.txt` (L71) tells his parents Dax broke it "last week" and had an old smith solder it.

### 2.2 Worldbuilding, Geography, & Timeline Contradictions
- **Lowercase `gods` & Polytheism:** `0146_Chapter 146 Smoke on the Horizon.txt` (L23: `"lost gods"`), `0152_Chapter 152 The Bridge of the Mortal.txt` (L59: `"argued with gods"`), plus `"Gods above"` in `0147` (L39) and `0151` (L87).
- **Earth-isms on Nova/Kethys:** `"Latin"` in `0147` (L43) and `0158` (L17); `"Arkansas oilstone"` (L13), `"English ash"` (L19), and `"Welsh anthracite"` (L63) in `0161_Chapter 161 The Letters on Harrow Street.txt`.
- **Name Collision (`Vance`):** `0154` (L13) has Dax recall studying under `"Professor Vance"` at Calderis—colliding with antagonist Director Vance (`0143`, `0159`). `0151` (L25) also reuses `"Old Man Vance, who was a cooper"`.

### 2.3 Character Voice, Motivation, Knowledge Leaks, & Dropped Threads
- **Hobbs Framing Drift (Teacher / Older Man):** `0138_Chapter 138 The Shadow of the Cottage.txt` (L69) has Hobbs shed a tear, and `0138` (L73) & `0141` (L7) call him `"the older man"`. `0159_Chapter 159 The Seals of Three.txt` (L51, L59) has Shanli call him `"Master Hobbs"` and compares him to a tutor marking an essay.
- **Ilyria's Sudden Flip (`0135`–`0139`, `0149` vs. `0157`–`0158`):** After defending total Scriptorium control, Ilyria renounces authorship over 7 world-clusters in `0157`–`0158` after one night of flood relief, without consulting the other Sigils.
- **Nova Subplot Stall (`0143` vs. `0161`):** Director Vance threatens campus-wide lockdown/gendarmerie in `0143_Chapter 143 The Cold War in Calderis.txt`, yet in `0161` Wren and Idris are still sitting behind potato bins 48+ hours later with zero escalation. Also, Adaeze thinks Brian is in the north with Prof. Farrow (`0161` L29), though Farrow is at Calderis (`0136`, `0143`).
- **Nine Companions Absent:** Ryo, Cassian, Selwyn, Amyas, and Corvo are sidelined despite a cosmic treaty affecting 7 worlds.

### 2.4 Scenes to REMOVE, MODIFY/MERGE, or ADD
- **REMOVE / TRIM:** Redundant philosophical repetition across `0138`, `0139`, `0149`, `0152` (e.g., `"clockwork music-box"` metaphor repeats in `0139` L77 and `0149` L21). Tighten the 6-chapter campfire debate (`0147`–`0152`).
- **MODIFY / MERGE:**
  - Merge `0140_Chapter 140 Beyond the Silver Border.txt` and `0141_Chapter 141 The Desert of Unspun Days.txt` (slow desert walk before Hal's farm).
  - Merge `0158_Chapter 158 The Draft on the Campfire Sand.txt` and `0159_Chapter 159 The Seals of Three.txt` (two full chapters for drafting/stamping 3 treaty clauses).
  - Fix `"Professor Vance"` (`0154`), Earth-isms (`0147`, `0158`, `0161`), Hobbs's age/tutor framing (`0138`, `0141`, `0159`), and lowercase `gods`.
- **ADD:** Transition in the Nova subplot (`0143` → `0161`) showing how Wren/Idris evaded Vance's lockdown; Scriptorium/Sigil reaction in `0162_Chapter 162 The Whisper of the Deep Void.txt` to Ilyria dissolving 7 clusters' scripts.

### 2.5 Fight Scenes & Fight Monologues
- No conventional fights in Book 6. During the dam crisis (`0153`–`0156`), multi-sentence exposition and banter slow urgency (`0153` L25–50; `0154` L105–109). In `0156` (L59), `"interlocking iron atoms"` is overly clinical/modern for Brian's Rune. The Human's effortless gravel-snap (`0154`) undercuts tension.

---

## 3. Book 7 Audit (Chapters 163–190 | 28 Files)

### 3.1 Power System Errors, Loopholes, & Scaling Drift
- **Quarantine Loophole (`0165`, `0178` vs. `0180`, `0183`, `0184`):** `0165_Chapter 165 Footsteps in the Fog.txt` and `0178_Chapter 178 The Shadow Traced.txt` lock that any deific/cosmic signature will shatter the 32-mile quarantine from within. Yet Dax uses Bond-Anchor (`"Polarity: Inversion"`) to halt three 500-lb lyddite shells and crack bedrock (`0180_Chapter 180 The Anchor on the Border.txt`), Brian uses the White Rune to stop 2,000 grapeshot pellets and bathe 50,000 people in healing mist (`0183_Chapter 183 Light Disguised as Water.txt`), and Shanli projects a 4-mile starlight lens through the ceiling (`0184_Chapter 184 The Broadcast of the Stars.txt`) with zero destabilization.
- **Dax's Jokin Drift (`0173` vs. `0180`):** `0173_Chapter 173 Canal Ambush.txt` states Dax drilled a `"native, raw electrostatic Jokin"` for 4 years at Calderis; `0180` has a `"microscopic spark of blue static"` from his palm instantly shatter a cosmic void parasite from the Lord of Darkness.
- **Nova Terminology Drift (`0183`):** Brian's disguised Continuation curtain is described as a technique of `"master water-shapers of the eastern river basins"` and `"sorcery"`, drifting from Nova's Jokins system.
- **Niang Concept Drift (`0185`):** In `0185_Chapter 185 The Silent Flick.txt`, `Niang` is defined as `"the sovereign, uncreated principle of binding reality"` that knits the quarantine shut, drifting from its Destruction Rune / erasure basis in `Power-System\power-system-overview.md`.

### 3.2 Worldbuilding, Geography, & Timeline Contradictions
- **CRITICAL — Shanli's Bilocation at 8:00 AM (`0182`–`0185`):** In `0182_Chapter 182 The Shadow Unleashed.txt` (L61) and `0183` (L63), Shanli stands in Aurence Grand Square behind Brian when the 8:00 AM bells ring. In `0184` (L19–23), at the exact same 8:00 AM cue, she is 180 ft up in the Municipal Clock Tower belfry tuning the array. In `0185` (L67), she is back on the square steps.
- **CRITICAL — Telemetry Array Location (`0176` vs. `0184`):** `0176_Chapter 176 The Cosmic Telemetry Array.txt` builds the array 80 ft under the Grand Library wired to the library spire; `0184` calls it `"the great cosmic antenna they had anchored in the university garden three days earlier"` and operates it from the downtown Clock Tower.
- **Harrow Street House Geometry (`0166` vs. `0188`):** `0166_Chapter 166 The Kitchen on Harrow Street.txt` depicts #14 Harrow St. as a ground-floor house with a picket fence, cabbage beds, and a kitchen-floor cellar trapdoor. `0188_Chapter 188 Tea on the Harrow Street Porch.txt` turns it into a `"third-floor wooden porch"` of a `"brick tenement on the corner of Foundry Lane."`
- **Timeline & Season Drift:** `0163`–`0175` are set in November, but `0188` says `"late October"` and `0189_Chapter 189 The Union of the Boar's Tusk.txt` dates the Union Charter `"twenty-ninth day of October."` Ithar's breach is `"months ago"` (`0168`, `0174`) vs. `"weeks earlier"` (`0185`). `0174_Chapter 174 The Stitch in the North Sky.txt` says Hobbs forged the quarantine `"during the First Loop"` (40,000 years ago / 400 turnings), needing reconciliation with Nova's Seeding Night (41 years ago).
- **Geography Drift:** `0182`, `0183`, `0189`, `0190` place the `"Meridian River"` / `"Meridian canal network"` inside Aurence.
- **Forbidden Terminology:** Lowercase `"gods"` in `0168`, `0183`, `0185`, `0187`; `"Gods above"` in `0167`; `"God"` in `0188`.

### 3.3 Character Voice, Motivation, Knowledge Leaks, & Dropped Threads
- **CRITICAL — Hobbs Teacher/Age Lock Violation (`0168`, `0170`, `0185`, `0190`):** `0168` and `0170_Chapter 170 Coffee in the Faculty Lounge.txt` make Hobbs Prof. Farrow's former teaching assistant who graded Wren's thermodynamics midterm with a red pen; `0185` and `0190_Chapter 190 The Open Window.txt` age him up with `"gray-streaked hair"`, smoking a briarwood pipe, watching Brian `"like a father watching his son"` and calling him `"lad."`
- **CRITICAL — Kesi Lindqvist Identity Swap (`0163`, `0166`, `0177` vs. `0188`):** Kesi is Brian's father (`"Old Kesi Lindqvist"`, veteran woodworker) in `0163`, `0166`, `0177`, but becomes `"five-year-old Kesi"` (Brian's little brother, replacing Sean) in `0188`.
- **Shanli Eye/Coat Drift:** `"dark eyes"` and `"dark tweed coat"` (`0165`, `0168`, `0176`) drift to `"golden eyes"` and `"silk coat"` (`0182`–`0184`, `0190`).
- **Farrow's Subject Muddle:** Senior Lecturer in Natural Philosophy (`0163`, `0170`), called `"historian"` (`0164`, `0170`, `0175`), grading aqueduct essays (`0170`) while hiring Hobbs for constitutional history (`0170`) and teaching Wren thermodynamics (`0168`).
- **Rank & Dropped Threads:** `"Senior Inspector Morris"` (`0163`) becomes `"Captain Morris"` (`0182`–`0186`), while Superintendent Graves (`0163`) vanishes. `"Mirror World"` is dropped into `0190` (L67) without Book 7 setup.

### 3.4 Scenes to REMOVE, MODIFY/MERGE, or ADD
- **REMOVE / TRIM:** Trim redundant void-parasite exposition in `0178` (repeats `0168`'s exact explanation of Vance's possession).
- **MODIFY:** Fix Shanli's bilocation in `0182`–`0185`; align array location in `0184` with `0176`; restore Kesi → Sean and ground-floor house in `0188`; fix Oct → Nov dates in `0188`–`0189`; de-age Hobbs and remove his TA/grading history in `0168`, `0170`, `0185`, `0190`; fix lowercase `gods`.
- **ADD:** (a) Transition after `0172_Chapter 172 The Underground Press.txt` showing how Brian, Shanli, and Idris escaped the Weaver's Lane mill siege (`0173` only shows Dax); (b) Brief transition between `0180` and `0182` accounting for Dax's return from the 40-mile western border.

### 3.5 Fight Scenes & Fight Monologues
- `0167_Chapter 167 The Boar's Tusk Tavern.txt` & `0173`: Clean, grounded, tactical; Dax's `"basic third-year physics"` quip (`0173`) is slightly light.
- `0180`: Strong physical toll, but Dax calling out `"Bond-Anchor. Polarity: Inversion. Target: Mass-Velocity Vector."` and `"DISPERSE!"` reads like litRPG/anime ability-calling.
- `0182`–`0183`: Heavy ALL-CAPS villain monologuing from the shadow titan (`"LIVESTOCK!..."`, `"IMPOSSIBLE! NO MORTAL SHAPER..."`) plus Brian's mid-standoff speech (`"It is not sorcery. It is care..."`). Cut/tighten speeches to let action carry the scene.

---

## 4. Book 8 Audit (Chapters 191–218 | 28 Files)

### 4.1 Power System Errors, Loopholes, & Scaling Drift
- **Dax's Exponential Scaling Spike (`0194`, `0204`–`0205` vs. `0210`, `0216`, `0218`):** Dax strains holding a single wagon (`0194_Chapter 194 The Frozen Caravan.txt`) and bleeds anchoring one airship (`0204`–`0205`), then leaps to anchoring `"forty billion tons"` of Nadir-Thule (`0210_Chapter 210 The Breach at the Glacial Core.txt`, `0216`, `0218`) with no intermediate power-up.
- **Shanli Instant-Win Loophole (`0211`):** In `0211_Chapter 211 Cutting the Entropic Web.txt`, throwing one stylus tied to The Human's thread instantly collapses the entire 3-million-mile Eye of Dissolution.
- **Hobbs Intervention Contradiction (`0208` vs. `0209`):** In `0208_Chapter 208 The Answer of the Hearth.txt`, Hobbs paralyzes both Ancient avatars and vaporizes a 3-mile tablet with pipe smoke; in `0209_Chapter 209 The Mobilization of the Sigils.txt`, he refuses to join the Null Rift assault so the cosmos won't see `"an emperor with a bigger hammer"`, despite just flexing absolute supremacy in front of 5M refugees.
- **Vacuum Physics:** Characters hear wind/footsteps, smell tobacco/vinegar, and have hair/scarves blow in open vacuum (`0192`, `0204`, `0205`, `0207`–`0208`, `0211`).

### 4.2 Worldbuilding, Geography, & Timeline Contradictions
- **Nova 32-Mile Sphere Error (`0192`, `0218`):** `0192_Chapter 192 The Northern Gate.txt` states the canopy is 32 miles up (L17), then says Nova is suspended inside a sphere `"thirty-two miles across"` (L55; repeated `0218` L25). A planet cannot fit inside a 32-mile diameter.
- **Scale Flip-Flops:**
  - `0211`: Calls the entropic tsunami `"fifty leagues high"` (L7) then twice calls it `"seventy-foot"` (L29, L57), and has it travel 50 leagues at 0.5c yet take 90 seconds to arrive.
  - Umbergate's High Spire is `"three hundred granite steps"` (`0193`), `"three thousand feet"` (`0216`), and `"sixty leagues above the transit basins"` (`0218`).
  - *Sovereign Dawn* carries `"three thousand families"` (`0203`–`0204`), `"twelve thousand passengers"` (`0204`), and `"three thousand people"` (`0206`).
- **Copy-Pasted Planet Ecology:** Thessary's Southern Oros Plains (`0198`) and Sector Nine's Oakhaven (`0206`, `0214`) have identical `"singing amber wheat"` and `"nectar-pears."`
- **Teleporting Aurence Dockers & Proximity Error (`0214`):** In `0214_Chapter 214 The Great Thaw.txt`, Old Barnaby and Big Liam (Nova dockers from `0191`) appear on Umbergate's docks cheering Brian (L51), and Oakhaven is visible `"ten leagues away"` (L29) despite a 12-day voyage in `0194`.
- **Forbidden / Out-of-Era Terms:** Lowercase `"gods"` in `0194`, `0199` (L77), `0201` (L77), `0216` (×3); `"Four Sovereigns"` mentioned prematurely in `0206` (L17).

### 4.3 Character Voice, Motivation, Knowledge Leaks, & Dropped Threads
- **CRITICAL — Hobbs as Teacher (`0197`, `0202`, `0207`, `0209`, `0218`):** Violates `continuity-checklist.md` (fellow student brother, NEVER a teacher) in `0197` (`"playing schoolteacher"`), `0202` (`"To the teacher"`), `0207` (`"elderly schoolmaster"`), `0209` (`"sat in my history lectures"` / `"faithful teacher"`), and `0218` (`"eccentric history teacher"`).
- **Voice Flattening & Bare-Feet Motif:** All 4 leads repeat identical Harrow Street/carpenter/soup metaphors in nearly every chapter. Brian goes barefoot in vacuum and -80°C permafrost (`0204`, `0210`, `0212`–`0214`) despite lacing boots in `0191` and having permafrost dust on his boots in `0217`.
- **Dropped Threads:** The redeemed crystalline spirit of the Frostbound Sovereign (`0212`) vanishes without follow-up; Umbergate's 30 door-world scholars (`0193`) disappear; Hobbs promises to guard the border against other Ancients (`0209`), yet The Undivided attacks Ilmere unchecked in `0218`.

### 4.4 Scenes to REMOVE, MODIFY/MERGE, or ADD
- **REMOVE / MERGE:** Cut or merge `0215_Chapter 215 The Gathering of the Ships.txt` into `0214`/`0216`—it repeats the exact Maren/Toby/old-weaver/stag-horn-button gratitude beats from `0206` and `0214`. Tighten `0198`–`0201` (Thessary Suture) so it doesn't feel like a dress rehearsal of `0210`–`0213` (Null Rift Suture).
- **MODIFY:** Fix Hobbs's teacher references (`0197`, `0202`, `0207`, `0209`, `0218`); fix Nova's 32-mile sphere (`0192`, `0218`); remove Barnaby/Liam from Umbergate (`0214`); tone down Hobbs's `0208` flex so `0209` makes sense; fix `0211` scale/speed math; remove meta-markers (`"Act III was closed"`, `"Act IV was closed"`, `"Book 8 was closed"` in `0208`, `0214`, `0218`).
- **ADD:** Real tactical/physical cost to Brian/Dax/Shanli during Acts II–III (currently zero casualties, zero setbacks, zero hard choices) and a brief resolution for the `0212` crystalline spirit.

### 4.5 Fight Scenes & Fight Monologues
- **Mid-Fight Lecturing:** `0207`–`0208` is two chapters of parley monologues; `0211` has Shanli lecturing a tsunami before throwing her stylus; `0212_Chapter 212 The Duel in the Permafrost.txt` has Brian and the Frostbound Sovereign debating winter snowmelt mid-duel.
- **Telling vs. Showing / Rushed Choreography:** `0199` skips the 40 Dreadnoughts (`"took less than five minutes"`); `0205` summarizes 45 minutes of holding the Needle of Kael in two sentences; `0212`'s solo boss duel ends in 3 moves before the warlord breaks down crying.

---

## 5. Book 9 Audit (Chapters 219–246 | 28 Files)

### 5.1 Power System Errors, Loopholes, & Scaling Drift
- **CRITICAL — Seven Runes / Sigils Rewritten (`0244`):** Per `power-system-overview.md` and `0219_Chapter 219 Departure from the Northern Terrace.txt`, **Cassian Thorne** is **Void Rune** and **Corvo Ashwake** is **Form Rune**. In `0244_Chapter 244 The Council of the Five Sigils.txt`, Cassian is rewritten as `"The Lord of Iron"` / `"Lord of the Western Reach"` wearing plate armor with the `"Iron Rune"` (L9, L25), and Corvo as `"Master of the Shadow Ward"` in a twilight mantle (L11). Line 67 lists the five Sigils as `"Iron, Shadow, Mind, Continuation... and the Anchor"`—inventing non-canonical Iron/Shadow Runes and erasing Destruction (Ryo), Fate (Ilyria), and Bond (Amyas).
- **The Undivided Defeated Off-Screen (`0241`–`0242`):** In `0241_Chapter 241 The Shattering of the Chrysalis.txt`, a Tier 1 Ancient (The Undivided) is effectively neutralized when a hydraulic pipe organ plays dissonant chords and Selwyn throws his diamond prism (`"Why?"`) into the Chrysalis. The Undivided itself never appears, fights back, or is accounted for afterward.
- **Hobbs's `Niang` Pulse & Disappearance (`0236`–`0242`):** In `0236_Chapter 236 The Rebuke of the Imperfect.txt` (L39–43), Hobbs stomps his boot to sever the 432-kilocycle carrier wave for 300 yards, then vanishes from the tunnel/cathedral assault (`0237`–`0241`) without explanation, reappearing at the portico stairs in `0242_Chapter 242 The Great Awakening.txt`.
- **Brian's Unexplained Iron Sword & Spatial Shrink (`0230`, `0232`, `0237`–`0246`):** Brian has no sword in `0219`–`0231`, yet in `0232_Chapter 232 Tea in the Silent Alley.txt` (L11) reaches for `"his blade"` and in `0237_Chapter 237 The Assault on the Chrysalis.txt` (L53) draws a `"plain iron sword"` (used through `0246`). In `0230_Chapter 230 The Glass Fractures.txt` (L21), Continuation light shrinks a `"forty-pace"` (120-ft) crystal Core into a 4-foot codex—a spatial/Form-like feat.

### 5.2 Worldbuilding, Geography, & Timeline Contradictions
- **Planet/Realm vs. Single-World `"Mirror World"` Geography (`0219`–`0220` vs. `0239`, `0244`–`0246`):** `0219`–`0220` establish Ilmere as a distinct celestial sector/planet (**Aethel-Vael**) reached by sailing the 60-foot void-drift cutter *Zephyr* across the Eridian straits. `0244`–`0246` retcon Ilmere into a `"province"` on one contiguous planet called `"the Mirror World"`, with the **Neutral Spire** visible on the southern horizon (`0244` L57) and reached via a ground transit array, stranding the *Zephyr* unmentioned.
- **Ilmere / Selwyn Timeline Contradictions:** `"ten thousand cycles"` (`0219` L39, `0220` L73) → `"six thousand years / cycles"` (`0221` L3, `0225` L51) → `"seven hundred years / seven centuries"` (`0232` L21, `0235` L23, `0241` L21, `0243` L31, `0245` L9).
- **Population & Chrysalis Size Drift:** Population shifts 12M (`0220`) → 30M (`0227`, `0229`, `0230`) → 2M (`0231`, `0233`) → 12M (`0239`, `0241`, `0242`, `0244`, `0246`). Chrysalis shrinks from `"eighty-yard sphere"` (`0231` L13) to `"thirty-foot diamond sphere"` (`0241` L61).
- **Forbidden `god` & Anachronistic Jargon:** Lowercase `"god"` in `0234` (L33) and `0246` (L41). `0232`–`0243` inject clinical/tech jargon (`"blood sugar"`, `"432 kilocycles"`, `"autonomic nervous functions"`, `"endocrine balances"`, `"cerebral hemorrhage"`, `"phase inversion"`, `"algorithm"`) and `"spent brass shell casings"` on Shanli's map in `0233` (L3) despite no firearms in the arc.

### 5.3 Character Voice, Motivation, Knowledge Leaks, & Dropped Threads
- **Dax Ferro's Profession & Age Contradiction:** `0221`–`0228` portray Dax as an Aurence **canal docker / timber hauler** with `"forty years of honest mortal existence"` (`0225` L37—clashing with `continuity-checklist.md`'s ~24–25 age for Nova mortals). `0233`–`0246` rebrand him as `"the smith"` / `"blacksmith"` who spent `"twenty years breaking stubborn pig-iron in the furnaces of Aurence"` (`0237` L63); `0238` calls him both a dock worker (L19) and a blacksmith (L49, L57) in the same chapter.
- **Hobbs's Wardrobe & Cover Drift:** `0219`–`0225` give Hobbs a brown tweed coat, spectacles, no hat, and cherry tobacco; `0232`–`0246` switch him to a gray duster, wide-brimmed hat, hobnailed boots, and mountain leaf. In `0229` (L29), the Hive tells Brian that Hobbs bore `"the mask of the Absolute"` and watched `"six childhood friends die 412 times"` with zero reaction from Brian, yet in `0242`/`0246` Hobbs still speaks of `"The Absolute Himself"` in third person.
- **Shanli's Eye Color:** `"Golden eyes"` (`0219`, `0221`, `0224`, `0226`, `0228`) → `"dark eyes"` (`0242` L47).
- **Dropped Threads:**
  - **Primordial Memory Core (4-ft diamond codex):** Stolen with huge stakes in `0228`–`0231`, then vanishes from `0232`–`0246`.
  - **Archons Kaelen & Meris:** *The Voice of the Many* (`0235` L15) fuses four Archons (Linnea, Torv, Kaelen, Meris); `0242` (L27) recovers only Linnea and Torv. (`"Archon Kaelen of Form"` also collides with `0226`'s `"Master Kaelen"` and Warden Kaelen.)
  - **Brian's Gray Scarf:** Given to Shanli in `0228` (L61), never mentioned again.
- **Physical Continuity:** Brian wears boots in `0219`–`0221`, is inexplicably barefoot in damp tunnels/marble halls in `0226`–`0230`, then wears boots again in `0239` (L3).

### 5.4 Scenes to REMOVE, MODIFY/MERGE, or ADD
- **REMOVE / CONDENSE:** Brian faces nearly identical `"painless utopia vs. imperfect mortal life"` temptations three times (`0224`, `0229`, `0239`); cut or heavily condense `0224` or `0239` so `0229`'s burnt-soda-bread climax carries the weight. Trim Dax's repeated working-class anchor speeches (`0225`, `0232`, `0238`).
- **MODIFY:** Fix `0222` → `0223` transition (walking out into avenues vs. already barricaded inside Mind Spire); rewrite `0244`–`0246` to restore Cassian (Void Rune) and Corvo (Form Rune), the 7-Rune cosmology, and void-sector/Convergence transit framing; reconcile Dax's profession/age and Hobbs's wardrobe.
- **ADD:** Beats accounting for the Primordial Memory Core (`0232`–`0245`), resolution for Archons Kaelen & Meris (`0242`), where Hobbs goes between `0236` and `0242`, and origin of Brian's iron sword (or remove it).

### 5.5 Fight Scenes & Fight Monologues
- `0227`–`0228`: `0227` spends ~30 lines on a Selwyn-Linnea debate before action; `0228`'s causeway hold and compass traversal have solid choreography.
- `0235`–`0236`: Purely speech-heavy standoffs—The Voice of the Many and Hobbs trade multi-paragraph lectures while 2,000 citizens stand frozen until Hobbs's single boot-stomp ends it.
- `0238`: Strongest non-lethal choreography (hemp cargo nets, sediment flush sluice), interrupted mid-hold by Dax's internal coal/dumpling monologue (L57–61).
- `0239`–`0241`: `0239` stalls into a 40-line philosophical exchange; `0240`–`0241` have strong sensory action (5-pace sluice, 300-pipe Aerophone), undercut by Selwyn's mid-climax speech before throwing the prism (`0241` L25).
- **Minor Typos:** `0221` L61 (`"ragged, ragged gasps"`); `0243` L61 (`"A arrival"`).

---

## 6. Book 10 Audit (Chapters 247–274 | 28 Files)

### 6.1 Power System Errors, Loopholes, & Scaling Drift
- **Rune Dissolution = Total Cosmic Erasure Loophole (`0260`, `0265`, `0267`, `0272`):** `0260_Chapter 260 Darkness at the Podium.txt` establishes that 412 mortal loops existed *before* Hobbs forged the Seven Runes/Ancients. Yet in `0265`–`0272`, dissolving the Rune system is treated by everyone as erasing *all of reality, Nova, and mortal life* (`"T-MINUS ZERO: TOTAL COSMIC DISSOLUTION"`). Needs an explicit link explaining why removing the Runes destroys pre-existing mortal reality rather than reverting to the pre-Rune state.
- **The Absolute's Multi-Day Countdown (`0265`, `0267`, `0270`, `0272`, `0274`):** Per `power-system-overview.md`, Hobbs's reality bends to his quietest decision without stamina or casting. Yet after `"It is already decided. The countdown has begun"` (`0265`), Hobbs walks into a tear and runs a 48+ hour ticking clock (24s pulses in `0270`–`0271`; 12s in `0274`) so a fleet can physically sail to stop him.
- **Tier 3 Jokin Scaling Drift (`0255`, `0270`):** Nova's local Jokins are Tier 3, yet in `0255_Chapter 255 Wren and Selwyn in the Library.txt` Wren and a Meridian machinist (Garrett) casually solve Ilmere's centuries-old Spatial Cavitation Paradox with silver wire, quartz, and an acoustic offset; in `0270_Chapter 270 The Mobilization of the Hearth.txt`, Nova Jokin artillery/prisms hold a 3-league breach for 16 minutes against Darkness's twilight sentinels.
- **Non-Aggression Ward Inconsistency (`0247`, `0249`, `0256`):** `0247_Chapter 247 The Spire Between Worlds.txt` states Hobbs's table enforces instantaneous ontological dampening against malice within 30 leagues. Yet while Hobbs is present, Undethroned's vessel gouges flagstones (`0249`), scorches/crushes the Star Gardens (`0256`), and Ryo freezes waterfall spray and seizes the construct's gears with killing intent (`0256`).

### 6.2 Worldbuilding, Geography, & Timeline Contradictions
- **Aesthetic Clash on The Undethroned (`0249`, `0251`, `0256`, `0268`):** Its vessel is a steampunk mech (`"cast-iron axle"`, `"brass loudspeaker grille"`, `"hydraulic fluid"`, `"six-barreled rotary cannons"`, `"rancid axle grease"`), jarring against the primordial/metaphysical tone of the Ancients.
- **Sena's Location Contradiction (`0255`, `0257`, `0263`, `0271`, `0272`):** Sena is on the Neutral Spire (`0255`, `0257`, `0263`), then explicitly `"on the limestone steppes of Kethys where Sena tended the Scriptorium lanterns"` in `0271_Chapter 271 The Looming Dark.txt`, then suddenly in the Convergence Door-World's Grand Scriptorium in `0272_Chapter 272 The Clock of the Unwritten.txt` with no transit.
- **Forbidden Term `gods`:** Lowercase `"gods"` appears in `0250` (L3), `0255` (L57), and `0258` (L25).
- **Missing Transit & 48-Hour Armada (`0248`, `0269`, `0270`):** Nova arrived on one cutter (`0248`); between `0269` and `0270`, the cast jumps from the Spire to the Convergence Door-World with 2,000 ships (including 200 Jokin-retrofitted Nova cutters) already mobilized in 48 hours.

### 6.3 Character Voice, Motivation, Knowledge Leaks, & Dropped Threads
- **Hobbs's Reactive Reversal (`0250`–`0262`):** Hobbs presides over and celebrates the summit (`0250`–`0254`), then Darkness's speech in `0260`—merely stating the Cosmic Balance Law Hobbs *already knew* when forging the Runes (`0262`)—triggers Hobbs to run a billion-year simulation and erase existence (`0261`, `0265`). Makes the Absolute feel reactive to an antagonist's lecture.
- **Repetitive Bio/Gear Recaps:** Nearly every chapter recites the exact same phrases (`"412 loops"`, `"Broken Hill"`, `"Aoi and Yuna"`, `"C-plus on Farrow's midterm"`, `"burnt porridge"`, `"empty Umbergate slate sheath"`, `"magnetic red-quartz thumb ring"`, `"Ilyria's silver bookmark"`), flattening distinct character voices.
- **Dropped Threads:** The Amalgam and The Unmoved appear as scrying mirrors in `0249`, then vanish completely (unmentioned in the `0268` fracture). Inspector Mallow (`0253`) folds after one speech and disappears. Vit, Dawn, and Astoth are silent props throughout.

### 6.4 Scenes to REMOVE, MODIFY/MERGE, or ADD
- **REMOVE / MERGE Duplicate Ceremonies:** `0254_Chapter 254 The Nova Protocol Signed.txt` and `0263_Chapter 263 The Final Ratification.txt` are near-identical signature-by-signature ceremonies ending with Dax hugging/spinning Farrow. Merge or cut one.
- **MERGE `0265` & `0266`:** `0266_Chapter 266 The Cry of the Sigils.txt` repeats `0265`'s panic/pleas/Ryo drawing Formless Destruction; combine into one tighter pre-departure climax before `0267`.
- **MERGE `0257` & `0258`:** Same banquet table; `0258_Chapter 258 The Human's Toast.txt` is a single toast + reaction.
- **TRIM Rally Bloat (`0269`, `0270`, `0273`, `0274`):** Four separate `"we march to save Hobbs"` speeches before battle is joined.
- **ADD:** (a) Subtle foreshadowing of Hobbs's doubt in `0247`–`0254` before Darkness speaks; (b) Spire-to-Door-World transit beat between `0269`–`0270`; (c) Brief status on The Amalgam & The Unmoved during the `0268` fracture; (d) Fix Sena's location in `0271`–`0272` and lowercase `gods`.

### 6.5 Fight Scenes & Fight Monologues
- Only one physical exchange occurs: `0268_Chapter 268 The Three-Way Fracture.txt`, where The Human blurs 20 paces and shears The Undethroned's shoulder axle with his ash staff. The strike itself is crisp and decisive, but immediately stalls into a round-robin rally speech by The Human, Brian, and all Sigils while 100,000 twilight sentinels stand watching on the rim.
- `0256_Chapter 256 The Parley in the Star Gardens.txt` is a non-combat standoff heavy on villain exposition (Undethroned reciting Ryo's family's deaths verbatim) and a long rebuttal.
