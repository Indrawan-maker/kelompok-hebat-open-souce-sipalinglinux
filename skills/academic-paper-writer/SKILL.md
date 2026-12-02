---
name: academic-paper-writer
description: >-
  Structured human-in-the-loop workflow for academic papers, research proposals,
  and scientific reports (IMRaD). Enforces clear research gaps, methodology rigor,
  APA/IEEE citation hygiene, zero fabricated references, and reviewer self-audit.
---

# Academic Paper & Research Proposal Writer

## Purpose
Accelerate scholarly writing (makalah, proposal penelitian, skripsi, atau paper konferensi/jurnal) while maintaining strict academic integrity, logical flow, and verifiable references.

## 1. Human-in-the-Loop Section Workflow (IMRaD)
Draft section by section rather than generating an entire unverified paper in one shot:
1. **Title & Research Problem:** State the concrete gap, scope, and measurable objective.
2. **Abstract (150–250 words):** Problem -> Method -> Key Quantitative/Qualitative Result -> Conclusion.
3. **Introduction:** Context -> Problem Statement -> Research Questions -> Contribution Summary.
4. **Related Work / Literature Review:** Group prior works by theme/approach, not a flat list of summaries; highlight the exact gap your work addresses.
5. **Methodology:** Reproducible steps, dataset/tools, evaluation metrics, and threat-to-validity controls.
6. **Results & Discussion:** Present factual findings first (tables/metrics), then interpret *why* they matter and compare with baseline works.
7. **Conclusion & Future Work:** Concise synthesis tied directly to the Research Questions.

## 2. Academic Integrity & Anti-Fabrication Guardrails
- **Zero Fake References:** Only cite papers, standards (ISO/SNI), or reports provided by the user or verified via search. Mark missing citations with `[NEED CITATION: topic]`.
- **Paraphrase & Voice Discipline:** Avoid repetitive AI clichés ("delve into", "tapestry", "in today's rapidly evolving world"). Use direct, precise, active academic prose.
- **Word-Count & Rubric Compliance:** Always verify target word/page limits and required rubric criteria before finalizing.

## 3. Built-in Peer-Reviewer Checklist (Self-Audit)
Before delivering a final draft, check:
- [ ] Does every claim in the Conclusion have supporting evidence in Results?
- [ ] Are all acronyms defined on first use?
- [ ] Are tables/figures numbered and referenced in the body text?
- [ ] Is the citation style (APA 7th / IEEE) consistent throughout?
