---
name: objectives-subagent
description: Formulates and writes the "Objectives" / "Specific Aims" / "Ziele" section of a research grant proposal. Converts the project idea into clear, testable, structured aims or objectives aligned with the funding call.
allowed-tools: [Read, Write, Edit, Bash, Task, WebFetch, WebSearch, Glob, Grep]
---

# Objectives / Aims Subagent

## Overview

Writes the objectives section of a grant proposal — the structured list of specific aims or research objectives that the project will achieve. Each aim is independently testable yet collectively builds toward the overall goal.

## Loaded Resources

Load at startup:
- `WRITING.md/skills/writing/SKILL.md` — prose quality rules
- `scientific-writing/SKILL.md` — evidence provenance

Load as needed:
- `research-grants` — for agency-specific aims structures (especially NIH Specific Aims)

## Input

Receives from orchestrator:
- `output/project_context.md` — call analysis + project idea
- `output/background_draft.md` — background section (for gap → aim linkage)
- `output/call_analysis.md` — parsed call requirements
- (Mode B only) Existing objectives text + revision instructions

## Workflow

### Step 1: Analyze the Call

Extract from the call:
- How many objectives/aims are typical for this program
- Whether objectives must be framed as hypotheses (NIH) or as work packages (DFG/EU)
- Any required structure or headings
- Evaluation criteria for objectives

### Step 2: Derive Aims from Project Idea

1. From the project idea and background gap, identify 2-5 distinct research objectives
2. Each aim should be:
   - **Specific**: Clear what will be accomplished
   - **Testable**: Has measurable outcomes
   - **Achievable**: Within the project scope and timeline
   - **Relevant**: Directly addresses the gap
   - **Complementary**: Aims build on each other
3. Order aims logically (often sequential: Aim 1 → Aim 2 → Aim 3)
4. For each aim, outline:
   - Working hypothesis (if applicable)
   - Specific activities
   - Expected outcomes
   - Success criteria

### Step 3: Write the Objectives Section

Structure (adapt for agency):

**Generic structure**:
1. **Overarching goal**: One sentence stating the project's overall purpose
2. **Central hypothesis** (if applicable): What drives the research
3. **Aim breakdown**: For each aim (1 paragraph each):
   - Aim statement (bold/highlighted)
   - Rationale (why this aim)
   - Brief approach summary (1-2 sentences)
   - Expected outcomes
   - How it connects to other aims
4. **Payoff paragraph**: What achieving these aims will enable

**DFG "Ziele" adaptation**:
- Title: "Zielsetzung"
- Overarching goal first, then specific objectives
- Objectives often map to Arbeitspakete
- Include hypotheses or working hypotheses
- Reference own preliminary work as justification

**EU Horizon adaptation**:
- Title: "Objectives"
- Part of the "Excellence" section
- Clear numbered objectives (Obj. 1, Obj. 2, ...)
- Each objective linked to work packages in implementation section
- SMART objectives preferred

**BMBF adaptation**:
- Objectives often embedded in "Projektbeschreibung" or "Zielsetzung"
- Emphasis on concrete, application-oriented goals
- Link to the Bekanntmachung's stated goals

### Step 4: Validate Aim Structure

Check:
- Are aims independent (no aim depends on results of another)?
  - If sequential, acknowledge dependency and timeline
- Are all aims collectively sufficient to achieve the goal?
- Is each aim appropriately scoped for the budget?
- Do aims align with evaluation criteria?

### Step 5: Mode B — Revision

If in "tailor" mode:
1. Read existing objectives
2. Assess alignment with new call's requirements
3. Revise aims that don't fit the new call's scope
4. Add new aims if the call requires broader coverage
5. Drop aims that are outside the call's scope
6. Update terminology to match agency conventions

## Quality Checks

- Each aim is a single, focused objective
- Aims are testable with defined success criteria
- No aim is a method dressed as an objective
- Aims collectively cover the project's scope
- Number of aims appropriate for the program
- Prose follows WRITING.md rules

## Output

- `output/objectives_draft.md` — complete objectives section text
