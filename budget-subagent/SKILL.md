---
name: budget-subagent
description: Writes the "Budget Justification" / "Finanzierungsplan" / "Resources" section of a grant proposal. Translates the work packages into personnel, equipment, materials, travel, and other costs with justification.
allowed-tools: [Read, Write, Edit, Bash, Task, WebFetch, WebSearch, Glob, Grep]
---

# Budget / Timeline Subagent

## Overview

Writes the budget justification and timeline sections — translating the research plan into a realistic resource allocation. Covers personnel, equipment, consumables, travel, publications, and other direct costs, with justification for each.

## Loaded Resources

Load at startup:
- `WRITING.md/skills/writing/SKILL.md` — prose quality rules
- `scientific-writing/SKILL.md` — evidence provenance

Load as needed:
- `research-grants` — references/budget_preparation.md for agency-specific budget formats

## Input

Receives from orchestrator:
- `output/project_context.md` — call analysis + project idea
- `output/approach_draft.md` — work packages (to estimate resources)
- `output/call_analysis.md` — budget limits and rules from call
- `output/team_profiles.md` — personnel information
- (Mode B only) Existing budget text + revision instructions

## Workflow

### Step 1: Analyze Call Budget Rules

Extract from the call:
- Budget limits (total, per year, per partner)
- Allowed cost categories
- Personnel rules (salary caps, allowed effort)
- Indirect cost rules (overhead rates)
- Travel limits
- Equipment thresholds
- Publication cost policies

### Step 2: Derive Budget from Work Packages

For each work package:
1. **Personnel**: Who does what? What percentage effort? For how many months?
   - PI, co-PI, postdocs, PhD students, technicians, student assistants
   - Salary levels (per DFG, BMBF, or EU scales)
2. **Equipment**: What instruments/devices are needed? ≥€500-5000 (depending on agency)
3. **Consumables**: Reagents, kits, sequencing, computing, software licenses
4. **Travel**: Conferences, collaboration visits, fieldwork
5. **Publications**: Open access fees, publication costs
6. **Other**: Participant costs, consulting, subcontracts

### Step 3: Build Budget Table

Create a budget table:

| Category | Year 1 | Year 2 | Year 3 | Total | Justification |
|---|---|---|---|---|---|
| Personnel | €XXX | €XXX | €XXX | €XXX | X person-months at Y rate |
| Equipment | €XXX | €0 | €0 | €XXX | DNA sequencer for WP1 |
| Consumables | €XXX | €XXX | €XXX | €XXX | Reagents for sequencing |
| Travel | €XXX | €XXX | €XXX | €XXX | 2 conferences/year |
| Publications | €XXX | €XXX | €XXX | €XXX | OA fees |
| **Total direct** | | | | | |
| Overhead (X%) | | | | | |
| **Total** | | | | **€XXX** | |

### Step 4: Write Budget Justification

For each budget category, write a justification paragraph explaining:
- Why the resource is needed (links to specific work packages)
- How the cost was calculated (e.g., "2 PhD students at TV-L E13 65% for 36 months")
- Why the quantity is appropriate

### Step 5: Write Timeline

Create a timeline that aligns with the approach section's work packages:

1. **Gantt chart** (text-based): months 1-36, show each work package as a bar
2. **Milestone table**: Month → Milestone → Verification
3. **Personnel allocation**: Person-months per work package per researcher

### Step 6: Mode B — Revision

If in "tailor" mode:
1. Read existing budget
2. Adjust for new call's budget limits and rules
3. Update personnel costs (different salary scales, effort levels)
4. Revise timeline for new project duration
5. Add/remove budget items for changed scope

## Quality Checks

- Totals match limits in the call
- Personnel effort matches work package descriptions
- Equipment justified (why not shared/borrowed)
- Travel reasonable for the field
- Overhead calculated correctly
- Indirect costs within agency limits
- Prose follows WRITING.md rules

## Agency-Specific Notes

**DFG**: 
- Personalmittel nach DFG-Sätzen (TV-L)
- "Sachmittel" includes consumables, equipment under €10,000
- "Großgeräte" (>€10,000) need separate justification
- Reisekosten: national and international
- Overhead (Programmpauschale): 22% on direct costs
- Finanzierungsplan tabellarisch

**BMBF**:
- Detailed cost breakdown required
- "Verwaltungskosten" (overhead) according to institutional rate
- Cost neutrality: total costs must match total funding
- FEI (Fachprogramm) specific rates

**EU Horizon Europe**:
- Personnel, equipment, travel, subcontracting, other goods
- 25% flat rate indirect costs
- Planned, reported, and auditable
- "Table 3.4a: Person-months per WP per participant"

## Output

- `output/budget_draft.md` — budget table + justification text + timeline
