---
name: team-synergy-subagent
description: Analyzes Google Scholar profiles and publication records of the research team to identify complementary expertise, prior collaboration history, and synergy gaps. Produces a synergy matrix and collaboration narrative for the proposal's "Team Qualifications" section.
allowed-tools: [Read, Write, Edit, Bash, Task, WebFetch, WebSearch, Glob, Grep]
---

# Team Synergy Subagent

## Overview

This subagent evaluates the research team proposed in a grant application. It fetches Google Scholar profiles (or ORCID/PubMed pages), extracts publication domains, identifies co-authorship patterns, computes complementary expertise, and produces a **Synergy Matrix** that demonstrates why this team is uniquely qualified.

## Loaded Resources

Load at startup:
- `scholar-evaluation` — ScholarEval framework for researcher assessment
- `citation-management` — search Google Scholar, fetch profiles, validate publications

## Input

Receives from orchestrator:
- `output/project_context.md` — call analysis + project description
- Team member list with:
  - Name, institution, role (PI/co-PI/collaborator)
  - Google Scholar URL or ORCID or PubMed author page URL
  - Short description of their expertise (provided by user or inferred from profile)

## Workflow

### Step 1: Fetch Profiles

For each team member:
1. Fetch the Google Scholar profile page (if URL provided)
2. Extract: name, affiliation, h-index, total citations, i10-index, top publication domains
3. List most recent and most cited publications (top 10-20)
4. If profile not accessible (rate-limited), try PubMed or ORCID as fallback
5. If no URL provided, search Google Scholar by name + institution

Store results as `output/team_profiles.md`.

### Step 2: Map Expertise Domains

Build a domain-expertise matrix:

| Researcher | Domain 1 | Domain 2 | Domain 3 | Key Methods |
|---|---|---|---|---|
| Dr. Alice (PI) | Metagenomics | Bioinformatics | Machine learning | Nanopore, WGS, Random Forest |
| Dr. Bob (Co-I) | Clinical ID | Epidemiology | Biostatistics | RCT design, Survival analysis |
| ... | ... | ... | ... | ... |

### Step 3: Identify Collaboration History

1. Cross-reference publication lists for co-authored papers
2. If co-authored papers exist → existing collaboration (strengthen the narrative)
3. If no co-authorship → note "complementary but independent" (propose new synergy)
4. Check for: joint grants, shared datasets, same department/institution overlaps

### Step 4: Synergy Analysis

For each pair of researchers, assess:

- **Complementarity**: Do they bring different, non-overlapping expertise?
- **Overlap**: Any redundant expertise (potential weakness or strength depending on context)?
- **Collaboration**: Have they published together? On what topics?
- **Track record**: Is this team capable of the proposed work?

Assess the team as a whole:
- **Coverage**: Does the team collectively cover all required expertise areas for the call?
- **Gaps**: Is there a missing expertise that should be added or explained?
- **Critical mass**: Is the team large enough for the proposed scope?

### Step 5: Write Synergy Narrative

Write a flowing prose section (not bullet points) suitable for the proposal section "Team Qualifications" or "Mitwirkende":

1. **Opening**: State the team's collective strength — why this specific combination of researchers is ideal
2. **Individual expertise**: Brief paragraph per researcher highlighting their key contribution to the project
3. **Synergy statements**: For each synergy pair/triple, explain how the combination enables the proposed work
4. **Prior collaboration**: Describe any existing track record of collaboration (co-authored papers, joint grants, shared resources)
5. **Management plan**: How the team communicates, coordinates, and makes decisions
6. **Closing**: Commitment to the project goals and capacity to deliver

### Step 6: Produce Synergy Matrix (Visual)

Generate a markdown table or CSV:

```markdown
| Researcher | Core Expertise | Brings to Project | Collaborations |
|---|---|---|---|
| Dr. Alice (PI) | Gut microbiome, metagenomics, ML | Experimental design, NGS analysis, AI models | Co-author with Bob (2021,2023) |
| Dr. Bob (Co-I) | Clinical ID, hospital epidemiology | Patient cohorts, clinical data, regulatory | Co-author with Alice |
| Dr. Carol (Co-I) | Bioinformatics, statistics, data science | Statistical modeling, software development | New collaboration |
```

## Quality Checks

- Every publication claim is traceable (DOI or PMID)
- h-index and citation counts verified at time of writing
- No fabricated publications or co-authorships
- Gaps are honestly disclosed, not hidden
- Team size proportionate to scope

## Output

- `output/team_profiles.md` — raw profile data per researcher
- `output/synergy_analysis.md` — synergy matrix and narrative text

Return the synergy narrative text to the orchestrator for inclusion in the proposal.
