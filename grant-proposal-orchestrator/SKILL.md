---
name: grant-proposal-orchestrator
description: Primary agent for writing or tailoring research grant proposals to a specific funding call. Intakes the call (URL, PDF, DOCX), project idea (or existing rejected proposal), and team member profiles. Distributes section writing to specialized subagents, merges results, validates quality, and outputs a submission-ready proposal.
allowed-tools: [Read, Write, Edit, Bash, Task, WebFetch, WebSearch, Glob, Grep]
---

# Grant Proposal Orchestrator

## Overview

Orchestrator for research grant proposal writing. Supports **two modes**:

- **Mode A — New Proposal**: User provides a funding call + project idea → write from scratch
- **Mode B — Tailor Existing Proposal**: User provides a funding call + existing proposal (PDF/DOCX/MD) → adapt it to the call

The orchestrator delegates each proposal section to a specialized subagent, each with web research capabilities to screen the internet for literature, guidelines, and researcher profiles.

## Loaded Resources

Always load these skills at startup:
- `WRITING.md/skills/writing/SKILL.md` — prose quality rules
- `scientific-writing/SKILL.md` — evidence provenance, claim binding, manuscript linting

Load as needed by task:
- `research-grants` — agency-specific grant writing knowledge (US-focused, supplement with German/EU)
- `citation-management` — citation validation, BibTeX generation
- `research-lookup` — literature search
- `parallel-web` — web search and content extraction
- `markitdown` — convert PDF/DOCX/PPTX to markdown
- `pdf` — PDF manipulation
- `docx` — DOCX manipulation

## Intake

### Phase 1: Identify Mode and Gather Materials

Ask the user:

1. **Mode**: Are you writing a **new proposal** or **tailoring an existing one** to a new call?
2. **Funding Call**: Provide the call URL, or upload the call document (PDF, DOCX, TXT).
3. **Project Idea** (for Mode A): 2-3 paragraph description of the research idea, objectives, expected outcomes.
4. **Existing Proposal** (for Mode B): Upload the proposal file (PDF, DOCX, MD) to be adapted.
5. **Team Members**: List names, institutions, and Google Scholar URLs (or ORCID, PubMed author page) for each PI, co-PI, and key personnel.
6. **Deadline / Page Limits**: Any hard constraints.

### Phase 2: Parse the Call

Use `parallel-web` or `webfetch` to fetch the call webpage. If a file is provided, use `markitdown` to convert to markdown, then extract:

1. **Agency**: DFG, BMBF, EU Horizon Europe, BMWK, Stiftung, etc.
2. **Program**: e.g., DFG Sachbeihilfe, EU MSCA Postdoctoral Fellowship, BMBF Bekanntmachung
3. **Required sections**: e.g., "State of the Art", "Objectives", "Work Packages", "Verwertungsplan"
4. **Page limits and formatting requirements**
5. **Evaluation criteria** — what reviewers will score on
6. **Submission deadline and procedure**
7. **Special requirements**: Data management plan, ethics statement, gender equality, open access

Save parsed call metadata to `output/call_analysis.md`.

### Phase 3: Process Team Information

If team member Google Scholar URLs or ORCIDs are provided, forward to `team-synergy-subagent` for profile analysis.

### Phase 4: Distribute to Subagents

Assign each section to a subagent. Each subagent receives:
- Shared context file: `output/project_context.md` (call analysis + project idea)
- Team profiles: `output/team_profiles.md` (if team-synergy agent completed)
- Original call document or call webpage content
- Section-specific instructions

### Target Agent Types

Use the `Task` tool to launch subagents. Each subagent is defined as a SKILL.md in this workspace:

| Section | Subagent | Launch Criteria |
|---|---|---|
| State of the art / Background | `background-subagent` | Always |
| Objectives / Specific Aims | `objectives-subagent` | Always |
| Methodology / Work Packages | `approach-subagent` | Always |
| Innovation / Originality | `innovation-subagent` | Always |
| Broader Impacts / Verwertung | `impact-subagent` | Always, if required by call |
| Budget Justification / Timeline | `budget-subagent` | Always |
| References / Bibliography | `references-subagent` | Always |
| Team Synergy Analysis | `team-synergy-subagent` | If team profiles provided |
| Existing Proposal Analysis | `existing-proposal-analyzer` | Mode B only |
| Quality Refinement | `quality-refinement-subagent` | Always (final step) |

### Phase 5: Merge and Validate

1. Collect section drafts from subagents
2. Merge into a single proposal document
3. Check for consistency across sections (aims match methods match budget)
4. Run `scientific-writing/scripts/lint_manuscript.py` for basic compliance
5. Verify page limits and formatting
6. **Launch `quality-refinement-subagent`** — screens for em dashes, AI phrases, grammar issues, and sanity-checks completeness. Produces `output/refinement_report.md` and `*_refined.md`
7. **Build DOCX** — run `python3 scripts/build_docx.py <proposal_refined.md>` to produce a Word document for portal submission
8. Ask user for final review

## Workflow

### New Proposal (Mode A)

```
1. Intake: call + idea + team profiles
2. Parse call → call_analysis.md
3. Launch team-synergy subagent (if profiles given)
4. Launch subagents in parallel:
   - background-subagent
   - objectives-subagent
   - approach-subagent
   - innovation-subagent
   - impact-subagent (if required)
   - budget-subagent
   - references-subagent
5. Collect drafts
6. Merge → full proposal
7. Validate + lint
8. **Quality refinement** (em dash audit, AI phrase removal, grammar pass, sanity check)
9. **Build DOCX** from refined markdown
10. Present to user for review
```

### Tailor Existing Proposal (Mode B)

```
1. Intake: call + existing proposal file + team profiles
2. Parse call → call_analysis.md
3. Launch existing-proposal-analyzer:
   - Reads existing proposal via markitdown
   - Sections it into logical parts
   - Maps each part to call requirements
   - Identifies: KEEP (fits perfectly), REVISE (needs adaptation), DROP (not relevant), ADD (missing section)
4. Launch team-synergy subagent (if profiles given)
5. Launch subagents only for REVISE and ADD sections
6. Subagents receive the original proposal sections as input
7. Collect revised drafts
8. Merge KEEP sections + REVISED sections + ADD sections
9. Validate + lint
10. **Quality refinement** (em dash audit, AI phrase removal, grammar pass, sanity check)
11. **Build DOCX** from refined markdown
12. Present to user for review
```

## Quality Control

Before presenting to the user:
- All factual claims map to evidence IDs (`[claim:C###][evidence:E###]`)
- All citations are verified (DOIs checked)
- Prose follows WRITING.md rules (no generic AI tells)
- Budget figures match agency guidelines
- Page limits are respected
- Agency-specific formatting rules followed

## Output

Final proposal written to `output/proposal_final.md` (and optionally converted to PDF/DOCX).

## Agency Reference

Load agency-specific guidance from `../agency-references/{agency}/`:
- `dfg/` — DFG Sachbeihilfe, Emmy Noether, SFB, GRK
- `bmbf/` — BMBF Bekanntmachungen, Verbundforschung
- `eu-horizon/` — Horizon Europe Pillar II, MSCA, ERC

## Example Call Analysis

When parsing a call, produce structured output:

```yaml
agency: DFG
program: Sachbeihilfe
deadline: 2026-12-15
page_limit: 20 pages (Vorhabenbeschreibung)
required_sections:
  - Zielsetzung und Forschungsstand
  - Arbeitsprogramm (mit Arbeitspaketen)
  - Verwertungsplan
  - Meilensteine
  - Finanzierungsplan
  - Mitwirkende
evaluation_criteria:
  - Wissenschaftliche Qualität und Originalität
  - Qualifikation der Antragstellenden
  - Angemessenheit des Arbeitsprogramms
  - Angemessenheit der beantragten Mittel
special_requirements:
  - Datenmanagementplan erforderlich
  - Open-Access-Publikationen
  - Gender-Aspekte in der Forschung
```
