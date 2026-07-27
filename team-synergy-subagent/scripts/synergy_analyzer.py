#!/usr/bin/env python3
"""Synergy Analyzer for research teams.

Analyzes Google Scholar profiles, publication lists, and expertise domains
to produce a synergy matrix and collaboration narrative.

Usage:
    python3 synergy_analyzer.py --profiles team_profiles.json --output synergy_matrix.csv
"""

import json
import csv
import sys
import argparse
from pathlib import Path


def load_profiles(profiles_path: str) -> list[dict]:
    """Load team member profiles from JSON."""
    with open(profiles_path) as f:
        return json.load(f)


def extract_domains(profile: dict) -> list[str]:
    """Extract research domains from a profile."""
    domains = set()
    for pub in profile.get("publications", []):
        for keyword in pub.get("keywords", []):
            domains.add(keyword.lower())
    return list(domains)


def compute_overlap(domains_a: list[str], domains_b: list[str]) -> float:
    """Compute Jaccard similarity between two domain lists."""
    set_a, set_b = set(domains_a), set(domains_b)
    if not set_a or not set_b:
        return 0.0
    return len(set_a & set_b) / len(set_a | set_b)


def find_coauthors(profile: dict, coauthor_name: str) -> list[dict]:
    """Find publications co-authored with a given person."""
    shared = []
    for pub in profile.get("publications", []):
        authors = [a.lower() for a in pub.get("authors", [])]
        if coauthor_name.lower() in authors:
            shared.append(pub)
    return shared


def build_synergy_matrix(profiles: list[dict]) -> list[dict]:
    """Build pairwise synergy matrix."""
    matrix = []
    for i, p1 in enumerate(profiles):
        for j, p2 in enumerate(profiles):
            if j <= i:
                continue
            domains_1 = extract_domains(p1)
            domains_2 = extract_domains(p2)
            overlap = compute_overlap(domains_1, domains_2)
            coauthors = find_coauthors(p1, p2["name"])
            
            synergy_type = "Complementary"
            if overlap > 0.3:
                synergy_type = "Overlapping"
            if coauthors:
                synergy_type = "Collaborating"
            
            matrix.append({
                "researcher_1": p1["name"],
                "researcher_2": p2["name"],
                "domain_overlap": round(overlap, 3),
                "coauthored_papers": len(coauthors),
                "synergy_type": synergy_type,
                "complementarity_notes": _generate_synergy_note(p1, p2, overlap, coauthors),
            })
    return matrix


def _generate_synergy_note(p1: dict, p2: dict, overlap: float, coauthors: list) -> str:
    """Generate a natural language synergy note."""
    notes = []
    if coauthors:
        notes.append(f"Existing collaboration: {len(coauthors)} co-authored papers.")
    if overlap < 0.1:
        notes.append("Highly complementary expertise: very different research domains.")
    elif overlap < 0.3:
        notes.append("Moderately complementary: some shared interests, distinct approaches.")
    else:
        notes.append("Strong domain overlap: shared research interests.")
    return " ".join(notes)


def assess_team_coverage(profiles: list[dict], required_domains: list[str]) -> dict:
    """Assess how well the team covers required expertise areas."""
    all_domains = set()
    for p in profiles:
        all_domains.update(extract_domains(p))
    
    coverage = {}
    for req in required_domains:
        key = req.lower()
        matches = [p["name"] for p in profiles if any(key in d for d in extract_domains(p))]
        coverage[req] = {
            "covered": len(matches) > 0,
            "covering_researchers": matches,
        }
    
    return {
        "total_required": len(required_domains),
        "covered": sum(1 for c in coverage.values() if c["covered"]),
        "gaps": [r for r, c in coverage.items() if not c["covered"]],
        "details": coverage,
    }


def export_csv(matrix: list[dict], output_path: str):
    """Export synergy matrix to CSV."""
    if not matrix:
        return
    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=matrix[0].keys())
        writer.writeheader()
        writer.writerows(matrix)


def export_narrative(matrix: list[dict], coverage: dict, output_path: str):
    """Export team synergy narrative to markdown."""
    with open(output_path, "w") as f:
        f.write("# Team Synergy Analysis\n\n")
        
        f.write("## Team Composition\n\n")
        f.write(f"The team consists of **{len(set(r['researcher_1'] for r in matrix) | set(r['researcher_2'] for r in matrix))}** researchers.\n\n")
        
        f.write("## Synergy Matrix\n\n")
        f.write("| Pair | Type | Domain Overlap | Co-authored Papers | Notes |\n")
        f.write("|---|---|---|---|---|\n")
        for row in matrix:
            f.write(f"| {row['researcher_1']} — {row['researcher_2']} | {row['synergy_type']} | {row['domain_overlap']} | {row['coauthored_papers']} | {row['complementarity_notes']} |\n")
        f.write("\n")
        
        f.write("## Coverage Analysis\n\n")
        f.write(f"Required expertise areas covered: **{coverage['covered']}/{coverage['total_required']}**\n\n")
        if coverage["gaps"]:
            f.write("### Expertise Gaps\n\n")
            for gap in coverage["gaps"]:
                f.write(f"- **{gap}**: No researcher with this expertise identified\n")
            f.write("\n")
        
        for row in matrix:
            if row["synergy_type"] == "Collaborating":
                f.write(f"### {row['researcher_1']} — {row['researcher_2']}\n\n")
                f.write(f"Existing co-authors with {row['coauthored_papers']} joint publications. ")
                f.write("This demonstrates proven ability to work together effectively.\n\n")


def main():
    parser = argparse.ArgumentParser(description="Analyze research team synergy")
    parser.add_argument("--profiles", required=True, help="Path to team profiles JSON")
    parser.add_argument("--required-domains", nargs="+", default=[], help="Required expertise domains")
    parser.add_argument("--output-matrix", default="output/synergy_matrix.csv", help="Output CSV path")
    parser.add_argument("--output-narrative", default="output/synergy_narrative.md", help="Output narrative path")
    
    args = parser.parse_args()
    
    profiles = load_profiles(args.profiles)
    matrix = build_synergy_matrix(profiles)
    
    export_csv(matrix, args.output_matrix)
    
    if args.required_domains:
        coverage = assess_team_coverage(profiles, args.required_domains)
    else:
        coverage = {"total_required": 0, "covered": 0, "gaps": [], "details": {}}
    
    export_narrative(matrix, coverage, args.output_narrative)
    
    print(f"Synergy matrix exported to {args.output_matrix}")
    print(f"Synergy narrative exported to {args.output_narrative}")
    print(f"Team pairs analyzed: {len(matrix)}")
    if coverage["gaps"]:
        print(f"Expertise gaps detected: {', '.join(coverage['gaps'])}")


if __name__ == "__main__":
    main()
