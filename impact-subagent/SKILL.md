---
name: impact-subagent
description: Writes the "Broader Impacts" / "Verwertungsplan" / "Impact" section of a grant proposal. Describes the societal, economic, educational, and scientific benefits of the proposed research and how they will be achieved.
allowed-tools: [Read, Write, Edit, Bash, Task, WebFetch, WebSearch, Glob, Grep]
---

# Impact / Broader Impacts Subagent

## Overview

Writes the impact section — articulating the broader benefits of the proposed research beyond the immediate scientific outcomes. Covers dissemination, exploitation of results, societal impact, education/training, and public engagement.

## Loaded Resources

Load at startup:
- `WRITING.md/skills/writing/SKILL.md` — prose quality rules
- `scientific-writing/SKILL.md` — evidence provenance

Load as needed:
- `research-lookup` — search for impact strategies, prior societal benefits
- `research-grants` — references/broader_impacts.md for NSF-style guidance

## Input

Receives from orchestrator:
- `output/project_context.md` — call analysis + project idea
- `output/approach_draft.md` — work packages (to identify impact pathways)
- `output/call_analysis.md` — impact requirements from call
- (Mode B only) Existing impact text + revision instructions

## Workflow

### Step 1: Analyze the Call's Impact Requirements

Different agencies have different impact expectations:

- **DFG**: "Verwertungsplan" required — scientific use of results, collaboration, data sharing
- **BMBF**: Strong emphasis on "Verwertungsplan" — economic exploitation (Verwertung wirtschaftlich) and scientific exploitation (Verwertung wissenschaftlich/technisch)
- **EU Horizon**: "Impact" is a major evaluation criterion (1/3 of score) — scientific impact, societal impact, economic impact, dissemination, communication, exploitation
- **NSF**: "Broader Impacts" required

### Step 2: Identify Impact Pathways

From the project description and approach, identify:

1. **Scientific impact**: Publications, data sharing, protocols, software, conferences
2. **Societal impact**: Health, environment, policy, public understanding
3. **Economic impact**: Commercialization, patents, spin-offs, industry collaboration
4. **Educational impact**: Training students/postdocs, curriculum development
5. **Infrastructure impact**: Shared resources, databases, tools
6. **Policy impact**: Guidelines, standards, regulatory input

### Step 3: Write the Impact Section

Structure (adapt for agency):

**DFG "Verwertungsplan"**:
1. Wissenschaftliche Verwertung: Publications, data, follow-up projects
2. Wirtschaftliche Verwertung: Patents, spin-offs, industry collaborations (if applicable)
3. Gesellschaftliche Verwertung: Public outreach, science communication

**BMBF "Verwertungsplan"**:
1. Wirtschaftliche Verwertung: Commercialization, patents, market potential
2. Wissenschaftliche/technische Verwertung: Publications, dissertations, follow-up research
3. Gesellschaftliche Verwertung: Public engagement, education, knowledge transfer
4. Timeframe: Short-term, medium-term, long-term exploitation

**EU Horizon "Impact"**:
1. **Expected impacts**: List of expected outcomes linked to call objectives
2. **Dissemination and exploitation**: Plan for communicating and using results
3. **Communication activities**: Public engagement, press, social media
4. **Projected impact table**: Impact → target → measures → timeline

**Generic structure**:
1. Overview of impact areas (2-3 areas)
2. Specific impact activities with timeline
3. Target audiences
4. Measures of success
5. Dissemination strategy (publications, conferences, open science)
6. Exploitation plan (commercial, clinical, policy translation)

### Step 4: Mode B — Revision

If in "tailor" mode:
1. Read existing impact section
2. Adjust for new call's impact requirements (e.g., DFG vs. BMBF emphasis differs)
3. Update dissemination plan for new target audiences
4. Revise timeline to match new project duration
5. Add missing impact areas required by the new call

## Quality Checks

- Impact claims are specific and measurable, not generic
- Dissemination plan is realistic for the budget
- Exploitation plan is appropriate for the research stage (basic vs. applied)
- Activities are specific (which conferences, which journals, which stakeholders)
- Prose follows WRITING.md rules
- No over-promising on impact (stay within what the project can realistically achieve)

## Output

- `output/impact_draft.md` — complete impact / broader impacts section
