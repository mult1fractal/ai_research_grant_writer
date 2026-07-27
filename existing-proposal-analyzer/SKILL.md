---
name: existing-proposal-analyzer
description: Analyzes an existing proposal (PDF, DOCX, MD) and maps its sections against the requirements of a new funding call. Identifies what to keep, revise, drop, or add. Enables Mode B (tailor existing proposal to a new call).
allowed-tools: [Read, Write, Edit, Bash, Task, WebFetch, WebSearch, Glob, Grep]
---

# Existing Proposal Analyzer

## Overview

Reads an existing proposal (e.g., from a rejected submission), decomposes it into logical sections, and maps each section against the target funding call's requirements. Produces a preservation/revision plan that the orchestrator uses to assign work to subagents.

## Loaded Resources

Load at startup:
- `markitdown` — convert PDF/DOCX/PPTX to markdown
- `pdf` — PDF text extraction
- `docx` — DOCX text extraction

## Input

Receives from orchestrator:
- Path to the existing proposal file (PDF, DOCX, or MD)
- `output/call_analysis.md` — parsed target call requirements
- `output/project_context.md` — the project's core idea (may differ from existing proposal)

## Workflow

### Step 1: Ingest the Existing Proposal

1. Determine file type (PDF, DOCX, MD, TXT)
2. Convert to markdown using the appropriate tool:
   - PDF → `markitdown` or `pdf` skill
   - DOCX → `markitdown` or `docx` skill
   - MD → read directly
3. Save full text to `output/existing_proposal_full.md`

### Step 2: Identify Sections

Use headings, structure, and content analysis to identify the proposal's sections:

Common section patterns:
- **German (DFG/BMBF)**: Zielsetzung, Forschungsstand, Arbeitsprogramm, Arbeitspakete, Verwertungsplan, Meilensteine, Ressourcen
- **EU Horizon**: Excellence, Impact, Implementation, Work Packages, Management
- **Generic**: Introduction/Background, Specific Aims, Methods, Timeline, Budget

For each section, extract:
- Section heading and page range
- Key claims and citations
- Figures and tables
- Summary of content (2-3 sentences)

Save as `output/existing_sections.md`.

### Step 3: Map to Target Call

For each section of the existing proposal, compare against the target call's required sections and evaluation criteria. Classify each as:

| Classification | Meaning | Action |
|---|---|---|
| **KEEP** | Section fits the new call well with minimal changes | Reuse as-is or with minor edits |
| **REVISE** | Section partially fits but needs adaptation (different emphasis, scope, audience) | Send to relevant subagent with existing text as input |
| **DROP** | Section is irrelevant to the new call | Remove |
| **ADD** | Section required by new call but missing from existing proposal | Send to relevant subagent as new writing task |

### Step 4: Gap Analysis

Identify specific mismatches:

1. **Scope mismatch**: Existing proposal is broader/narrower than the new call
2. **Agency mismatch**: Different terminology, format, or evaluation criteria
3. **Timing mismatch**: Existing data/literature may be outdated
4. **Team mismatch**: Different personnel or roles
5. **Budget mismatch**: Different budget structure or limits
6. **Impact mismatch**: Different broader impact requirements (e.g., DFG vs. BMBF vs. EU)

### Step 5: Produce Preservation Plan

Output a structured plan:

```yaml
existing_sections:
  - id: sec_1
    heading: "State of the Art"
    classification: REVISE
    reason: "Target call requires more focus on clinical applications"
    assigned_subagent: background-subagent
    input: "existing_proposal_full.md (lines 45-120)"
  - id: sec_2
    heading: "Work Package 1: Sequencing"
    classification: KEEP
    reason: "Methodology largely unchanged"
  - id: sec_3
    heading: "Verwertungsplan"
    classification: ADD
    reason: "Not present in existing proposal, required by DFG"
    assigned_subagent: impact-subagent
missing_sections_required:
  - "Data Management Plan"
  - "Gender Equality Statement"
dropped_sections:
  - "Prior Grant Results" - not required by target call
```

## Output

Return to orchestrator:
- `output/existing_sections.md` — full section decomposition
- `output/preservation_plan.md` — the KEEP/REVISE/DROP/ADD plan with subagent assignments
- Summary of key differences to guide revision
