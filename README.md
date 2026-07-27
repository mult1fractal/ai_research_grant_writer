# Research Grant Writer AI

Multi-agent system for writing new research grant proposals or tailoring existing proposals to a specific funding call.

## Modes

**Mode A** — Write a new proposal from scratch given a funding call and a project idea.

**Mode B** — Take an existing proposal (e.g. a rejected draft) and adapt it to a new funding call.

## Requirements

- **Python 3.11+** (for DOCX export and linting scripts)
- **python-docx** — `pip install python-docx` (required for DOCX output)

## Quick Start

### 1. Load the orchestrator agent

Tell your AI assistant to load this skill:

```
Load the skill at ./grant-proposal-orchestrator/SKILL.md
```

Or, if you are in opencode:

```
/load grant-proposal-orchestrator
```

### 2. Provide the required materials

The orchestrator will ask you for:

| Item | Mode A | Mode B |
|---|---|---|
| **Funding call** | URL or PDF/DOCX file | URL or PDF/DOCX file |
| **Project idea** | 2-3 paragraph description | — (read from existing proposal) |
| **Existing proposal** | — | PDF or DOCX or Markdown file |
| **Team members** | Names + Google Scholar URLs or ORCIDs | Same |
| **Deadline / page limits** | Optional | Optional |

#### Examples of what to say

```
I want to apply for the DFG Sachbeihilfe call.
Here is the call: https://www.dfg.de/foerderung/programme/einzelfoerderung/sachbeihilfe/
My idea is to develop a machine learning model to predict hospital-onset bacteremia
using electronic health record data. The team includes Dr. Alice (PI, Google Scholar:
scholar.google.com/citations?user=xxx), Dr. Bob (Co-I, ORCID: 0000-0002-...), and
Dr. Carol (collaborator, scholar.google.com/citations?user=yyy).
```

```
I have a proposal that was rejected from BMBF last year. I want to adapt it to
this new call: https://www.bmbf.de/bekanntmachung-xyz
Here is the existing proposal (attached: proposal.pdf).
The team is the same as before.
```

### 3. Wait for the orchestrator to work

The orchestrator will:

1. **Parse the call** — fetch the webpage or convert the file, extract agency, program, required sections, evaluation criteria, page limits, budget rules
2. **Analyze the team** (if profiles provided) — launch the team-synergy subagent to fetch Google Scholar data, map expertise, find co-authorship patterns, identify gaps
3. **Analyze existing proposal** (Mode B only) — decompose into sections, classify each as KEEP / REVISE / DROP / ADD relative to the new call
4. **Launch subagents in parallel** — one per section, each with web research capability:
   - Background subagent — screens PubMed/Google Scholar, writes state of the art
   - Objectives subagent — formulates specific aims or objectives
   - Approach subagent — writes work packages, methods, milestones, timeline
   - Innovation subagent — articulates novelty
   - Impact subagent — writes broader impacts / Verwertungsplan
   - Budget subagent — budget justification + Gantt chart
   - References subagent — validates citations, formats bibliography
5. **Merge sections** — combine into a single coherent proposal
6. **Validate** — check evidence binding (scientific-writing linter), prose quality (WRITING.md), page limits, formatting
7. **Quality refine** — launch the quality-refinement subagent to strip em dashes, remove AI-sounding phrases, fix grammar, and sanity-check completeness. Produces `output/refinement_report.md`
8. **Build DOCX** — run the DOCX export script to produce a Word file for portal submission
9. **Present the draft** for your review

### 4. Review and refine

The orchestrator will present the full proposal draft. You can:

- Request revisions to any section
- Ask for additional literature searches
- Adjust the budget figures
- Change the formatting for a different agency

## Example Workflows

### Mode A: New DFG Sachbeihilfe Proposal

```
You: Load the grant-proposal-orchestrator skill.
AI: Ready. What funding call and project idea do you have?

You: I want to apply for DFG Sachbeihilfe.
     Call: https://www.dfg.de/foerderung/programme/einzelfoerderung/sachbeihilfe/
     Project: We want to study the role of the gut microbiome in hospital-onset
     bacteremia using metagenomic sequencing and machine learning.
     Team: Dr. Alice (scholar.google.com/citations?user=abc),
           Dr. Bob (orcid.org/0000-0002-xxxx),
           Dr. Carol (scholar.google.com/citations?user=def)

AI: Parsing the DFG Sachbeihilfe call... done.
    Fetching Google Scholar profiles... done.
    Launching subagents: background, objectives, approach, innovation, impact, budget, references.
    (takes a few minutes)
    Proposal draft ready in output/proposal_final.md.
    Please review.
```

### Mode B: Tailor Rejected BMBF Proposal to New Call

```
You: Load the grant-proposal-orchestrator skill.

You: Mode B. I have a rejected BMBF proposal (proposal.pdf) and want to adapt it
     to this new call: https://www.bmbf.de/bekanntmachung-neu
     Team is unchanged.

AI: Parsing the new call... done.
    Analyzing existing proposal... done.
    Preservation plan:
      - KEEP: State of the art, Methods (WPs 1-3), Team section
      - REVISE: Impact section (BMBF requires stronger Verwertungsplan)
      - ADD: Data management plan (new requirement)
      - DROP: Prior grant results (not relevant)
    Launching subagents for REVISE and ADD sections...
    Proposal adapted and ready in output/proposal_final.md.
```

## Output Structure

```
output/
├── call_analysis.md               ← Parsed call requirements
├── project_context.md              ← Combined call + idea context
├── team_profiles.md                ← Raw Google Scholar data per researcher
├── synergy_analysis.md             ← Synergy matrix + narrative (if team analyzed)
├── existing_sections.md            ← Section decomposition (Mode B)
├── preservation_plan.md            ← KEEP/REVISE/DROP/ADD plan (Mode B)
├── literature_collection.md        ← Papers collected by background subagent
├── background_draft.md             ← Individual section drafts
├── objectives_draft.md
├── approach_draft.md
├── innovation_draft.md
├── impact_draft.md
├── budget_draft.md
├── references_list.md
├── reference_audit.md              ← Citation validation report
├── proposal_final.md               ← Merged final proposal
├── proposal_refined.md             ← After quality-refinement pass
└── refinement_report.md            ← Full audit of changes made by quality-refinement
```

## Agency-Specific Guidance

Agency reference files are in `agency-references/` for quick lookup:

| File | Contents |
|---|---|
| `dfg/dfg-grant-types.md` | Sachbeihilfe, Emmy Noether, SFB, GRK — structure, review criteria, terminology |
| `bmbf/bmbf-grant-types.md` | Verbundprojekt, Skizze→Vollantrag, Verwertungsplan, Projektträger |
| `eu-horizon/eu-horizon-grant-types.md` | RIA, IA, MSCA, ERC — Pillar II, evaluation criteria, budget rules |

Each subagent loads the relevant agency guide automatically based on the parsed call.

## How the Agents Work Together

```
                    ┌──────────────────────────────┐
                    │  grant-proposal-orchestrator  │
                    │  (intake, routing, merge)     │
                    └──────┬───────┬───────┬───────┘
                           │       │       │
         ┌─────────────────┼───────┼───────┼──────────────────┐
         ▼                 ▼       ▼       ▼                   ▼
   ┌──────────┐   ┌──────────┐   ┌──────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
   │background│   │approach  │   │team  │   │existing- │   │quality-  │   │ (other   │
   │subagent  │   │subagent  │   │synergy│   │proposal- │   │refinement│   │subagents)│
   │+research-│   │+research-│   │subagent│   │analyzer  │   │subagent  │   │          │
   │ lookup   │   │ lookup   │   │+scholar│   │+markit-  │   │(final)   │   │          │
   │+citation │   │          │   │eval    │   │down      │   │          │   │          │
   └──────────┘   └──────────┘   └────────┘   └──────────┘   └──────────┘   └──────────┘
```

## Quality Refinement

The **quality-refinement-subagent** runs automatically as the final step after proposal assembly. It performs five checks on the output:

| Check | What It Does |
|---|---|
| **Em dash audit** | Replaces all em dashes (`—`) with en dashes, commas, or sentence splits. Em dashes read as informal in German grant writing and are not tolerated. |
| **AI phrase detection** | Scans for ~80 common AI tells (e.g. "leveraging", "groundbreaking", "plays a pivotal role", "it is worth noting that") and replaces them with natural alternatives. |
| **Grammar & wording** | Fixes subject-verb agreement, passive voice, tense errors, missing articles. Prefers active voice and cuts padding ("in order to" → "to", "due to the fact that" → "because"). |
| **Human prose pass** | Varies sentence openings, mixes sentence lengths, removes bureaucratic padding ("it should be noted that"), eliminates redundancy. |
| **Sanity check** | Verifies budget ≤ call limit, durations match, applicant name is consistent, PhD date is within eligibility window, host institution is in the correct state, no orphan references, no placeholders. |

The subagent produces two outputs:
- `proposal_refined.md` — the polished document
- `refinement_report.md` — a full audit listing every change made, organized by check category

Review the refinement report before final submission to understand every modification.

### Running Standalone

You can run the quality-refinement subagent on any document outside the full pipeline:

```
In opencode:
/load quality-refinement-subagent

Then provide:
- Path to your document
- The document will be refined in place with a *_refined.md output
```

### Installation

The quality-refinement-subagent is a workspace skill located at `quality-refinement-subagent/SKILL.md`. It requires no external dependencies or API keys — only Read, Write, Edit, Bash, Glob, and Grep tool access.

**For opencode**: The subagent is loaded automatically by the orchestrator. To register it for standalone `/load` usage, symlink it:

```bash
mkdir -p ~/.config/opencode/skills
ln -s /path/to/quality-refinement-subagent ~/.config/opencode/skills/quality-refinement-subagent
```

## Tips

- **Provide Google Scholar URLs** for better team synergy analysis. The subagent cross-references publications and identifies co-authorships automatically.
- **For Mode B**, older proposals work well — the existing-proposal-analyzer identifies what needs updating (newer literature, changed call priorities).
- **Specify page limits** if the call doesn't state them explicitly, so the budget and approach subagents can scope appropriately.
- **Review the reference audit** — the references subagent validates every DOI/PMID and flags any that fail to resolve.
- **Review the refinement report** — it tells you exactly what changed and why. If the subagent removed something you want to keep, you can restore it from the original.
- **DOCX is auto-built** by the orchestrator after quality refinement. Install `python-docx` if missing: `pip install python-docx`.
- The system uses `scientific-writing` scripts for final linting. Run `python3 scientific-writing/scripts/lint_manuscript.py output/proposal_final.md` manually if needed.
