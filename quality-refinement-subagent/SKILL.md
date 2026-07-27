---
name: quality-refinement-subagent
description: Final quality refinement for grant proposal sketches. Runs after assembly: screens for em dashes, AI-sounding phrases, grammar issues, and sanity-checks completeness. Produces a polished, human-sounding final document.
allowed-tools: [Read, Write, Edit, Bash, Glob, Grep]
---

# Quality Refinement Subagent

## Overview

Runs as the final step after a proposal sketch is assembled. Applies automated checks and manual refinements to ensure the document is submission-ready. Always produces two outputs: a refined document and a refinement report.

## Loaded Resources

- `quality-refinement-subagent/assets/ai_phrase_list.md` — curated list of AI tells to scan for

## Input

Receives from orchestrator:
- Path to the assembled sketch file (markdown)
- `output/call_analysis.md` — parsed call requirements (for sanity checks)
- `output/stammdaten.md` — personal data section (for cross-referencing)

## Workflow

### Step 1: Read the Sketch

Read the full assembled sketch document.

### Step 2: Run All Checks

Execute each check in sequence. For each, list every change in the refinement report.

#### Check A — Em Dash Audit

Search the entire document for em dash characters (`—` or `--`). Every em dash must be removed and replaced with one of:
- An en dash (`–`) with spaces — only for parenthetical breaks
- A colon (`:`) — for explanations or lists
- Rephrasing — split into two sentences, use commas, or restructure

**Rationale**: Em dashes are visually aggressive in grant sketches and read as informal. Reviewers in German funding agencies (CZS, DFG, BMBF) prefer cleaner punctuation.

#### Check B — AI Phrase Detection

Load the phrase list from `assets/ai_phrase_list.md`. Scan every sentence for matches. For each match:
1. Flag the location and matched phrase
2. Replace with natural, direct alternative from the phrase list
3. If no alternative is listed, rephrase manually to sound human

**Core principle**: If a phrase sounds like it came from a marketing brochure or a generic AI assistant, it must go.

#### Check C — Grammar and Wording Pass

Read the document line by line and fix:
- Subject-verb agreement errors
- Incorrect tense usage (past for methods, present for established facts)
- Missing articles (a, an, the)
- Comma splices and run-on sentences
- Preposition errors
- Ambiguous pronoun references

**Wording improvements**:
- Prefer active voice: "we developed" not "was developed by us"
- Cut padding: "in order to" → "to", "due to the fact that" → "because", "a number of" → "several"
- Replace weak verbs: "is involved in" → "mediates", "plays a role in" → "contributes to"
- Remove intensifiers: "very", "quite", "extremely", "remarkably"

#### Check D — Human-Sounding Prose Pass

Read the document as if you are the applicant speaking to a reviewer. Apply:
- Vary sentence openings (not every sentence starting with "The" or "We")
- Mix sentence lengths (short punchy sentences between longer explanatory ones)
- Use concrete language over abstract ("900 women" not "a large cohort")
- Remove bureaucratic padding ("It should be noted that", "It is important to mention that")
- Eliminate redundancy (don't say the same thing twice)
- Ensure each paragraph has one clear point

#### Check E — Sanity Check

Verify against the call requirements:

| Check | Pass/Fail |
|---|---|
| All 3 required sections present (Stammdaten, Project Description, Interdisciplinarity)? | |
| Page limits respected (~1 page Stammdaten, ~1 page Project, ~0.5 page Interdisc)? | |
| Budget ≤ 1.500.000 €? | |
| Duration 5 or 6 years? | |
| Language: English throughout? | |
| Applicant name consistent across all sections? | |
| PhD date within 4 years of submission deadline? | |
| Host institution in BW/RP/TH? | |
| No internal references to old HeraScan project or removed modules? | |
| No consortium language (verbund, partner, etc.)? | |
| All placeholder text replaced? | |
| Contact email present? | |

### Step 3: Apply Changes

Apply all fixes directly to the document text. Write the refined version to `*_refined.md`. Preserve the original as backup.

### Step 4: Write Refinement Report

Write to `output/refinement_report.md` with:

```yaml
# Refinement Report

## Summary
- Total changes made: N
- Em dashes removed: N
- AI phrases replaced: N
- Grammar fixes: N
- Sentence restructures: N

## Em Dash Changes
| Line | Original | Replacement |
|---|---|---|

## AI Phrase Changes
| Line | Original | Replacement |
|---|---|---|

## Grammar/Wording Changes
| Line | Before | After |
|---|---|---|

## Sanity Check
| Check | Status | Notes |
|---|---|---|
```

## Output

- `*_refined.md` — the polished sketch document
- `output/refinement_report.md` — full audit of changes
