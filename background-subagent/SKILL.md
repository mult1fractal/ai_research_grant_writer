---
name: background-subagent
description: Researches and writes the "State of the Art" / "Background" / "Forschungsstand" section of a research grant proposal. Screens PubMed, Google Scholar, and other databases for the latest literature, identifies the research gap, and establishes why the proposed work is needed.
allowed-tools: [Read, Write, Edit, Bash, Task, WebFetch, WebSearch, Glob, Grep]
---

# Background / Literature Subagent

## Overview

Writes the background section of a grant proposal — the evidence-based justification for why the proposed research is important and timely. Screens the web for the latest literature, identifies the research gap, and establishes the significance.

Also handles the "Tailor" mode by revising an existing background section to better fit a new call.

## Loaded Resources

Load at startup:
- `WRITING.md/skills/writing/SKILL.md` — prose quality rules
- `scientific-writing/SKILL.md` — evidence provenance, claim binding
- `citation-management` — search Google Scholar/PubMed, validate citations
- `literature-review` — comprehensive literature search
- `research-lookup` — targeted literature queries

## Input

Receives from orchestrator:
- `output/project_context.md` — call analysis + project idea
- `output/call_analysis.md` — parsed call requirements
- (Mode B only) Existing background section text + revision instructions

## Workflow

### Step 1: Literature Search

1. From the project description, extract 5-10 key search terms / keywords
2. Also extract search terms from the call document (funding agencies often specify priority areas)
3. For each keyword, search:
   - PubMed (biomedical focus)
   - Google Scholar (broad coverage)
   - Semantic Scholar or arXiv (if relevant)
4. Collect 20-40 relevant papers, focusing on:
   - Recent (last 3-5 years) — shows current state
   - Highly cited — shows landmark work
   - Directly relevant to proposed work
5. For each paper, extract: title, authors, year, journal, DOI/PMID, key findings, relevance to proposal

Save as `output/literature_collection.md`.

### Step 2: Identify the Research Gap

1. Synthesize what is known (established findings, consensus)
2. Identify what is not known (controversies, open questions, limitations)
3. Position the proposed work to fill the gap
4. Articulate "why now" — timeliness of the proposed research

### Step 3: Write the Background Section

Structure (adapt for agency):

**Agency-neutral structure**:
1. **Opening context**: What is the broader field? Why does it matter?
2. **Current state of knowledge**: What is known? (bulk of section, with citations)
3. **Limitations and gaps**: What is missing or insufficient?
4. **Why the gap matters**: Consequences of not addressing it
5. **How this proposal fills the gap**: Bridge to objectives
6. **Preliminary data** (if available): What the team has already done

**DFG "Forschungsstand" adaptation**:
- Section title: "Stand der Forschung und eigene Vorarbeiten"
- Emphasis on international research context
- Own preliminary work presented prominently
- Gap leads naturally to objectives

**BMBF adaptation**:
- Section title: "Stand der Technik und Wissenschaft"
- Emphasis on technology readiness and application context
- Include patent landscape if relevant
- Reference to the Bekanntmachung's stated priorities

**EU Horizon adaptation**:
- Section title: "Excellence — State of the Art"
- Emphasis on European research landscape
- Demonstrate how proposal advances beyond current EU projects
- Include references to key EU-funded projects

### Step 4: Evidence Binding

For every factual claim:
1. Assign a claim ID (`C001`, `C002`, ...)
2. Map to evidence IDs from the literature collection
3. In the draft, tag claims: `[claim:C001][evidence:E001,E002]`

### Step 5: Mode B — Revision

If in "tailor" mode:
1. Read the existing background section
2. Compare against the new call's requirements
3. Update literature: add papers published since original proposal, remove outdated references
4. Reposition the gap statement to align with the new call's priorities
5. Adjust terminology to match the agency (e.g., DFG vs. EU conventions)
6. Preserve valid evidence and claims; update only what's needed

## Quality Checks

- Each paragraph contains at least one citation (unless purely framing)
- No fabricated citations — every DOI/PMID must be verified
- Claims match the cited evidence
- Gap statement clearly leads to the proposal's objectives
- Proportionate depth — not an exhaustive review, just sufficient to justify proposal
- Prose follows WRITING.md rules (no AI tells, no filler)

## Output

- `output/background_draft.md` — complete section text with evidence IDs
- `output/literature_collection.md` — supporting literature list with DOIs
