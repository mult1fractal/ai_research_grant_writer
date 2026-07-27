---
name: references-subagent
description: Manages the bibliography and citation validation for a grant proposal. Collects all cited references, validates DOIs/PMIDs, generates formatted references in the target style, and checks for citation quality.
allowed-tools: [Read, Write, Edit, Bash, Task, WebFetch, WebSearch, Glob, Grep]
---

# References / Citations Subagent

## Overview

Manages the reference list for a grant proposal. Collects all citations used across all sections, validates them (DOI/PMID checks), removes duplicates, formats them in the target style, and ensures completeness.

## Loaded Resources

Load at startup:
- `citation-management` — full citation workflow: DOI→BibTeX, validation, formatting
- `scientific-writing/SKILL.md` — references/check_references.py script

## Input

Receives from orchestrator:
- All section drafts from other subagents (background, objectives, approach, innovation, impact)
- `output/call_analysis.md` — preferred citation style from call

## Workflow

### Step 1: Collect All Citations

1. Scan all section drafts for DOIs, PMIDs, URLs, and citation markers
2. Extract each unique reference
3. Remove duplicates (same DOI/PMID appearing in multiple sections)

### Step 2: Validate Each Reference

For each reference:
1. Verify the DOI resolves (use crossref.org API or direct check)
2. Verify the PMID exists (use NCBI API)
3. Check authors, title, journal, year match the actual publication
4. Report any discrepancies (wrong year, wrong author order)
5. If a citation cannot be validated, flag it for human review

### Step 3: Generate Formatted References

Format references according to the agency's preferred style:

- **DFG**: No strict format, but consistent style preferred (e.g., APA, Vancouver, or Nature style)
- **BMBF**: Similar to DFG — consistent author-year or numbered style
- **EU Horizon**: Vancouver style (numbered) or author-year, consistent
- **Generic**: Generate in both APA and numbered styles, let user choose

For each reference entry:
```
[1] Lastname F, Lastname S, ... (Year). Title. Journal. DOI.
```

### Step 4: Check Citation Coverage

Ensure:
1. Every in-text citation has a corresponding reference entry
2. Every reference entry is cited at least once in the text
3. References are up to date (no systematic gaps in the last 2 years)

### Step 5: Mode B — Revision

If in "tailor" mode:
1. Read existing reference list
2. Add new references from revised sections
3. Remove references no longer cited
4. Update outdated references if newer papers supersede them
5. Re-format if the target call uses a different style

## Quality Checks

- Every DOI/PMID verified (not just copied from another paper's bibliography)
- No duplicate references
- Consistent formatting (punctuation, capitalization, abbreviation)
- References cover the state of the art (recent, relevant)
- No retracted papers (check retractionwatch.org if suspicious)
- Prose follows WRITING.md rules

## Output

- `output/references_list.md` — complete formatted reference list
- `output/reference_audit.md` — validation report (which references verified, which flagged)
