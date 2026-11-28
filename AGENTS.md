# AGENTS.md — Story Architecture, Canon Locks, & Agent Handoff System

> **Series Title:** *The Last Constant* (25+ Book Cosmic Fantasy Epic — Clean Rewrite Starting from Book 1, Chapter 1)  
> **Active Status:** All legacy first-draft chapters and old outlines have been moved to `_Archive/`. The Knowledge Base is fully synchronized and conflict-free. **Next Step: Plan & Draft Rewritten Book 1, Chapter 1.**

---

## 0. START HERE — Quick-Start Handoff for Any New Agent

If you are picking up this repository for the first time, follow these **4 mandatory rules** before doing anything:

1. **NEVER Use `_Archive/` as Canon:** `_Archive/` holds the old first-draft chapters (`Main Chapters/`), old `Outline/`, and obsolete Saga 4–5 plans (`Legacy-Outlines/`, `Legacy-Plans/`). They contain superseded contradictions and repetitive templates. Treat `_Archive/` strictly as historical storage.
2. **Read These 4 Source-of-Truth Files First:**
   - [Audit/WORLD-REDESIGN-BLUEPRINT.md](Audit/WORLD-REDESIGN-BLUEPRINT.md) — Locked LOTM / *Shadow Slave*-caliber worldbuilding upgrades (Beacon Law, Seeding-Night Remnants, Rune Flaws, Margin Readers, Ancient Gaze Rules, anti-repetition Sagas 4–5, and **clean readable prose**).
   - [Audit/MASTER-EDITORIAL-BLUEPRINT.md](Audit/MASTER-EDITORIAL-BLUEPRINT.md) — Prioritized Book 1–25 rewrite fixes and mechanical standards.
   - [Continuity/continuity-checklist.md](Continuity/continuity-checklist.md) — Hard pre-writing and post-writing verification checklist.
   - [Continuity/current-story-state.md](Continuity/current-story-state.md) — Exact current rewrite progress and next chapter pointer.
3. **Unified Chapter Output Standard (ALL BOOKS):**
   - Save every rewritten chapter as Markdown in `Main Chapters/Book XX/### Chapter Title.md` (e.g., `Main Chapters/Book 01/001 The Weight of Ordinary Days.md`).
   - **Word count:** Strictly `>= 1,150` words (target: `1,200–1,450` words).
   - **Plain Text Prose:** **ZERO asterisks** (`*`, `**`, `***`) anywhere in prose, dialogue, or titles.
   - **Readability Lock:** **Simple words, heavy things.** Ban dense academic/sci-fi jargon (*ontological, axiomatic, mnemonic, epistemic, microvolts, kilocycles*) in story prose.
   - **Forbidden Words:** Never use lowercase or capitalized `god`/`gods`/`godhood`/`demigod` (always use `the Absolute`, `archons`, `sovereigns`, or rephrase). Never use Earth months, Earth languages/nationalities, or fourth-wall `Book X` / `Chapter Y` / `Act Z` leaks.
4. **Always Align via `ask_question` (MCQ) Before Writing Every Chapter:**
   - Confirm POV, emotional/mystery beats, Remnant/faction seeds, and proactive creative proposals with the author via `ask_question` before drafting full prose.
   - After every approved chapter or canon update, synchronize the Knowledge Base (`current-story-state.md`, chapter summaries, timeline, character knowledge) and **commit & push to `origin/main`**.

---

## 1. Non-Negotiable Canon Locks (Zero-Conflict Baseline)

- **Hobbs's Identity & Cover:** Hobbs is a **True Absolute** hiding as a **20-year-old student brother** of the Closet Four at Calderis University — **never** a professor, TA, lecturer, or 70-year-old carpenter. He never suffers mortal organ failure, bleeds from ordinary blows, or brawls. His **First Architect** memories remain **strictly sealed through Saga 5**.
- **The Beacon Law (Why Hobbs Holds Back on Nova):** Every time Hobbs unseals even a fraction of his true power on Nova, it cracks Nova's Quarantine Seal and sends a beacon into the dark between worlds, shortening Nova's hidden survival clock.
- **Real Mortality & Unpaid Costs:** No "100% survival guarantee." Allies, mentors, Lieutenants, and cities can die or suffer permanent loss. Every power has a price: Jokin **Hollowing**, Seeding-Night **Remnants (Grade I–IV)** with Laws & Prices, and a permanent **Flaw** on each of the Seven Runes (Brian's White Rune = *The Unpaid Debt*).
- **Canonical Seven Runes Only:** White/Continuation (Brian), Destruction (Ryo), Void (Cassian), Fate (Ilyria; echo: Shanli), Mind (Selwyn), Bond (Amyas; echo: Dax), Form (Corvo). Never invent extra Runes.
- **`Niang` & `Reng`:** `Niang` = Hobbs's Destruction blade (never a tool or professor). `Reng` = Okehuang's martial art (never a sword).
- **Timeline & Family Locks:**
  - **4 years** at Calderis (never "nine years").
  - **41 years** since Seeding Night (Nova wept into existence **after Loop 412**).
  - **Temporal Dilation (Sagas 4–5):** `3,000–5,000` subjective years on the Mirror Floor = **3–5 years** on Nova (never `1:1`, never `40 mortal years`).
  - **Family:** Brian's mother **Adaeze**, younger sister **Kesi**; **Shanli Okoro-Venn** (never *Corin*); Dax & Sena's future son **Sean**.
- **Tone & Combat Discipline:** Mystery-first storytelling (clues, Remnants, Bureau files, *The White King's War*). Rule-based combat with **zero mid-fight lectures**. Throttle Harrow Street cozy callbacks (tea/porridge/bread/midterm) to **1–2 earned beats per book**.

---

## 2. Knowledge Base Navigation Map

### World & Lore (`World/`)
- [world-overview.md](World/world-overview.md) — Cosmology, alien local power systems, Seven Runes & Seven Ancients, Nova, and the World of Scattered Stories.
- [world-history.md](World/world-history.md) — Deep cosmic chronology from Loop 1–412 to Seeding Night (41 years ago).
- [geography.md](World/geography.md) — Nova (Aurence, Meridian, Calderis, Aldergrove, Ostrava) and the Six Sigil Homeworlds.
- [factions-and-organizations.md](World/factions-and-organizations.md) — Bureau of Measures civil war, Calderis University, Ostrava's *Kepel Vasha*, **The Margin Readers**, **The Quiet Clinic**, and the **Six Worlds' Rival Orders & Local Taboos**.
- [cultures-and-societies.md](World/cultures-and-societies.md) — Cultural texture and in-world literature (*The White King's War*).
- [terminology.md](World/terminology.md) — Master glossary and forbidden-term locks.

### Power System (`Power-System/`)
- [power-system-overview.md](Power-System/power-system-overview.md) — Four-tier cosmic hierarchy (Tier 0–3).
- [mechanics-and-rules.md](Power-System/mechanics-and-rules.md) — **The Beacon Law**, **Seven Rune Flaws**, **Jokin Hollowing**, **Seeding-Night Remnants (Grade I–IV)**, `Niang`/`Reng`/`Lok`, and Obsidian Pit biology.
- [abilities-and-limitations.md](Power-System/abilities-and-limitations.md) — Character ability registries and hard limits.
- [power-progression.md](Power-System/power-progression.md) — Brian, Dax, and Shanli's progression ladders.

### Characters (`Characters/`)
- [character-index.md](Characters/character-index.md) — Master roster of all characters.
- [hobbs-the-absolute.md](Characters/hobbs-the-absolute.md), [brian-okafor-lindqvist.md](Characters/brian-okafor-lindqvist.md), [shanli-okoro-venn.md](Characters/shanli-okoro-venn.md), [dax-ferro.md](Characters/dax-ferro.md), [mira-kessler-and-corwin-mercer.md](Characters/mira-kessler-and-corwin-mercer.md), [okehuang-and-the-guardians.md](Characters/okehuang-and-the-guardians.md), [antagonists-and-ancients.md](Characters/antagonists-and-ancients.md), [sigils-and-supporting-cast.md](Characters/sigils-and-supporting-cast.md).

### Story, Audits, & Continuity (`Story/`, `Audit/`, `Continuity/`)
- [Story/story-overview.md](Story/story-overview.md), [Story/saga-04-overview.md](Story/saga-04-overview.md), [Story/saga-05-overview.md](Story/saga-05-overview.md), [Story/chronological-timeline.md](Story/chronological-timeline.md), [Story/plot-threads.md](Story/plot-threads.md), [Story/mysteries-and-revelations.md](Story/mysteries-and-revelations.md).
- [Audit/WORLD-REDESIGN-BLUEPRINT.md](Audit/WORLD-REDESIGN-BLUEPRINT.md) & [Audit/MASTER-EDITORIAL-BLUEPRINT.md](Audit/MASTER-EDITORIAL-BLUEPRINT.md).
- [Continuity/current-story-state.md](Continuity/current-story-state.md), [Continuity/continuity-checklist.md](Continuity/continuity-checklist.md), [Continuity/character-knowledge.md](Continuity/character-knowledge.md), [Continuity/unresolved-contradictions.md](Continuity/unresolved-contradictions.md).

---

## 3. Standard Operating Procedure for Chapter Development

1. **Consult Before Writing:** Check [current-story-state.md](Continuity/current-story-state.md), [continuity-checklist.md](Continuity/continuity-checklist.md), [WORLD-REDESIGN-BLUEPRINT.md](Audit/WORLD-REDESIGN-BLUEPRINT.md), and the relevant Book notes in [MASTER-EDITORIAL-BLUEPRINT.md](Audit/MASTER-EDITORIAL-BLUEPRINT.md).
2. **Pre-Chapter MCQ Alignment (MANDATORY):** Before drafting any chapter, call `ask_question` (MCQ) to confirm POV, plot/mystery beats, and **always include a dedicated Proposals question** surfacing organic integrations (existing characters, Remnants, Margin Readers, pacing adjustments, or flagging premature beats).
3. **Draft Clean Prose:** `1,200–1,450` words (`>= 1,150` strict floor), zero asterisks, simple sharp vocabulary, zero forbidden terms, zero mid-fight lectures.
4. **Sync & Push (MANDATORY):** After author approval, update the Knowledge Base trackers, commit all changes with a clear message, and push to `origin/main`.
