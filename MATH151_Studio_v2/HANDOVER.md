# HANDOVER — MATH151 expanded edition

## Objective and authority
User wants an intensive 10-day Calculus I course for an absolute beginner, interactive explanations, Manim animations, and complete official syllabus coverage. Eastern Mediterranean University Fall 2026–27 MATH151 outline in sources/ is the master. Supplement prerequisites, related rates, Newton and optimization as needed. Do not equate a topic being mapped with mastery or claim complete verification of all printed solutions.

## Current state
- 60 ordered one-hour modules, 6 daily; all 12 official outcomes mapped, weekly scheduled topics included.
- Original 8 PDFs (505 pages) packaged; SOURCE_PAGE_ATLAS.csv maps each page to lesson IDs. SOURCE_ATLAS.md gives section ranges. authoring/source_atlas.py and source_atlas.json preserve the mapping logic and extracted headings.
- lessons.json is authoritative expanded lesson data. Each lesson has concise original instruction, a worked example, an extra guided problem with reasoning, misconception, recall and teach-back prompts, 3 independent practice drills and 1 checkpoint (240 total answer-checked items; 60 added guided problems).
- START.html is standalone generated browser UI; template.html and build.py regenerate it (`python build.py`). template_v1.html, lessons.txt, practice.tsv preserve baseline authoring inputs, not current authority. WORKBOOK.md provides readable expanded lesson content. FORMULA_GUIDE.md is revision reference. MOCK_EXAM.md is the 50-minute scheduled mock; MOCK_B.html has 20 additional questions with worked solutions and manual scoring (optional two hours).
- manim_scenes.py contains editable scene code. Manim unavailable in this environment; no rendered Manim videos are certified. Browser labs work independently of Manim.
- Learner progress: local browser storage plus JSON export/import. To resume, ask learner for latest math151-progress.json, open START.html, import via controls, check their saved lesson index (zero-based) and passed checkpoints. Never infer mastery from checkpoint alone; ask for independent written work and retest. Retain prior progress schema when editing.

## Remaining quality work / exact next step
1. Start at lesson 1 in WORKBOOK.md and lessons.json. Audit every mathematical claim and answer, record reviewer/date/evidence per lesson. Current status is expanded, not a certified exhaustive mathematical review. Review all source diagrams and individual derivations using SOURCE_PAGE_ATLAS.csv. Expand any thin explanations to full beginner instruction (especially trigonometric substitutions, integration by parts, logarithmic differentiation, piecewise continuity, proof hypotheses).
2. Replace generic reusable visualization labs with lesson-specific interactive labs and automated multistep feedback; present a problem before hints, track hint use and independent performance. Verify keyboard and mobile interactions.
3. Render Manim scenes locally, inspect clips, add captions and embed them into corresponding modules. Add scenes for the remaining topics, document scene names and tests. Never mark rendering complete without actual MP4s.
4. Audit against every official weekly topic and all 12 outcomes; document omitted example-level coverage instead of asserting complete verification. Use Mock B and unseen variants to verify all outcomes. Target ≥85% overall and ≥80% per outcome; not guaranteed in ten days.
5. Regenerate START.html, test all 60 navigation states, verify source links, check package hashes, update HANDOVER and version. Preserve original PDFs and previous source inputs.

## Design decisions
60 study hours chosen because daily hours unspecified; extra mock is optional outside schedule. English, offline HTML, no external libraries. Mathematical answers accept exact text and numeric equivalents for the existing numeric checker; full expressions and proofs need manual review. The source atlas is a mapping, not an exhaustive audit. No asynchronous work is running.

## Latest technical verification
See VERIFICATION.md. Static JavaScript syntax check passed. Full browser runtime test blocked by missing Chromium executable. Original PDFs verified byte-for-byte.
