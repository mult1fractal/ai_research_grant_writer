---
name: innovation-subagent
description: Researches and writes the "Innovation" / "Originality" / "Novelty" section of a grant proposal. Compares the proposed approach against the current state of the art to articulate what is new, creative, and paradigm-shifting.
allowed-tools: [Read, Write, Edit, Bash, Task, WebFetch, WebSearch, Glob, Grep]
---

# Innovation Subagent

## Overview

Writes the innovation section — articulating what is novel about the proposed research. This requires a clear understanding of the current state of the art (from the background section) and a precise description of what the proposed work adds.

## Loaded Resources

Load at startup:
- `WRITING.md/skills/writing/SKILL.md` — prose quality rules
- `scientific-writing/SKILL.md` — evidence provenance

Load as needed:
- `research-lookup` — search for competing approaches, patents, prior work
- `literature-review` — comprehensive search for prior innovations

## Input

Receives from orchestrator:
- `output/project_context.md` — call analysis + project idea
- `output/background_draft.md` — state of the art (needed to identify novelty)
- `output/objectives_draft.md` — what the project will do
- `output/approach_draft.md` — how the project will do it
- `output/call_analysis.md` — innovation requirements from call

## Workflow

### Step 1: Analyze the Novelty

1. Compare proposed approach against the state of the art (from background section)
2. Identify specific ways the proposal is different from existing work:
   - **Conceptual innovation**: New framework, model, or theory
   - **Methodological innovation**: Novel technique or protocol
   - **Technological innovation**: New device, software, or tool
   - **Application innovation**: Existing method applied to a new domain
   - **Integrative innovation**: Combining approaches in a new way
   - **Scale innovation**: Unprecedented scope or resolution
3. Search for competing approaches: patent databases, clinical trials, prior grants
4. Verify that the claimed innovations are genuinely novel (not just "new to me")

### Step 2: Write the Innovation Section

Structure (adapt for agency):

**Generic structure**:
1. **Opening**: What limitations of current approaches does this proposal overcome?
2. **Innovation statement**: What is new? (2-3 key innovations)
3. **Comparison**: How is this different from existing work? (specific references)
4. **Why it matters**: What will the innovation enable?
5. **Feasibility**: Why the innovation is achievable, not speculative

**DFG "Originalität" adaptation**:
- Embedded in "Zielsetzung" or separate "Originalität der Forschungsidee"
- Emphasis on scientific originality and potential for breakthrough
- Reference to international state of research
- How the proposal challenges or extends current paradigms

**EU Horizon adaptation**:
- Part of "Excellence" section
- "Advances beyond the state of the art"
- Explicit comparison table: current state → proposed advance → novelty
- Include interdisciplinary aspects if relevant

### Step 3: Mode B — Revision

If in "tailor" mode:
1. Read existing innovation section
2. Update for new call's priorities (what counts as innovation may differ)
3. Re-benchmark against updated state of the art
4. Add new innovations if scope expanded
5. Remove claims that are no longer novel (if others have since published)

## Quality Checks

- Every novelty claim is supported by evidence (comparison to specific prior work)
- No false claims of priority ("first" without verification)
- Innovation is plausible given the team and resources
- Clear distinction between incremental and transformative advances
- Prose follows WRITING.md rules

## Output

- `output/innovation_draft.md` — complete innovation section text
