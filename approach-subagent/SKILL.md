---
name: approach-subagent
description: Writes the "Research Approach" / "Methodology" / "Arbeitsprogramm" / "Work Packages" section of a grant proposal. Describes the detailed research plan, methods, protocols, milestones, and deliverables.
allowed-tools: [Read, Write, Edit, Bash, Task, WebFetch, WebSearch, Glob, Grep]
---

# Approach / Methodology Subagent

## Overview

Writes the detailed research plan — the methodology, experimental design, work packages, milestones, and deliverables. This is the longest and most technical section of a grant proposal.

## Loaded Resources

Load at startup:
- `WRITING.md/skills/writing/SKILL.md` — prose quality rules
- `scientific-writing/SKILL.md` — evidence provenance

Load as needed:
- `research-lookup` — method-specific literature search
- `literature-review` — search for established protocols

## Input

Receives from orchestrator:
- `output/project_context.md` — call analysis + project idea
- `output/objectives_draft.md` — objectives to implement
- `output/call_analysis.md` — parsed call requirements
- (Mode B only) Existing approach text + revision instructions

## Workflow

### Step 1: Map Objectives to Work Packages

For each objective/aim from the objectives section, define 1-2 work packages:

Each work package includes:
- **WP title and number**
- **Lead and contributing personnel**
- **Duration** (start month — end month)
- **Objectives addressed**
- **Description of activities** (detailed methods)
- **Milestones** (concrete, verifiable achievements)
- **Deliverables** (tangible outputs: data, protocols, publications, software)
- **Risks and alternatives** (Plan B for each critical step)

### Step 2: Research Methods

For each methodology proposed:
1. Search for established protocols (PubMed, protocols.io, bioRxiv, arXiv)
2. Check for relevant standards or guidelines
3. Verify feasibility (equipment, expertise, time)
4. Cite established methods where appropriate
5. Note any modifications or innovations to standard methods

### Step 3: Write the Approach Section

Structure (adapt for agency):

**Generic structure**:
1. **Overall research design**: Brief overview (1-2 paragraphs)
2. **Work Package descriptions**: For each WP:
   - WP title and personnel
   - Detailed methods (who does what, with what, how)
   - Expected results
   - Potential pitfalls and alternatives
3. **Timeline**: Gantt chart (text-based or table)
4. **Milestones table**: Month → milestone → deliverable
5. **Risk management**: Risks → likelihood → impact → mitigation

**DFG "Arbeitsprogramm" adaptation**:
- Title: "Arbeitsprogramm" or "Methoden"
- Structured as "Arbeitspakete" (AP 1, AP 2, ...)
- Each AP: Ziel, Methode, Meilenstein, Risiko
- Include "Ressourcenplan" (person-months per AP)
- Include "Alternativen" for critical steps

**BMBF adaptation**:
- Title: "Arbeitsplanung"
- Detailed "Arbeitspakete" with lead partner
- "Balkenplan" (Gantt chart) required
- "Meilensteinplan" with go/no-go criteria
- "Risikomanagement" section
- "Ressourcen- und Kostenplanung"

**EU Horizon adaptation**:
- Title: "Implementation"
- Work package descriptions (WP1, WP2, ...)
- "Table 3.1: Work package description" format
- "Table 3.2: Deliverables" with delivery dates
- "Table 3.3: Milestones" with verification
- "Table 3.4: Person-months per participant per WP"
- Consortium management and decision-making

### Step 4: Verify Feasibility

For each work package, check:
- Can the work be done within the allocated time?
- Does the team have the required expertise?
- Are the required resources available?
- Are proposed timelines realistic?
- Are risks appropriately identified and mitigated?

### Step 5: Mode B — Revision

If in "tailor" mode:
1. Read existing approach section
2. Update methods that have evolved (new protocols, new software versions)
3. Revise timeline to match new call's duration
4. Add/remove work packages to match new scope
5. Update personnel assignments if team changed
6. Revise risk assessment for new context

## Quality Checks

- Methods are described in sufficient detail for reproducibility
- All citations for methods are verified
- Timeline is realistic given budget and personnel
- Risks are honestly assessed, not minimized
- Alternative approaches are described for critical steps
- The approach directly implements the stated objectives
- Prose follows WRITING.md rules

## Output

- `output/approach_draft.md` — complete approach section with WP descriptions, milestones, timeline
