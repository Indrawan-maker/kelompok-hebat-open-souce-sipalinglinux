---
name: research-trend-synthesis
description: >-
  Token-budgeted trend discovery and literature synthesis workflow for recent
  tech, academic, and community discussions (inspired by MIT last30days pattern).
  Enforces source grounding, recency checks, anti-hallucination verification,
  and pre-summarization so free-tier AI models do not hit rate limits.
---

# Research & Trend Synthesis (Token-Budgeted)

## Purpose
Gather, cross-check, and synthesize recent community trends (GitHub releases, RFCs, security advisories, papers, and technical discussions) without wasting tokens on raw web dumps or hallucinating citations.

## 1. Scope & Query Framing (Before Searching)
- Define the exact **Time Window** (e.g., last 30 days, last 12 months, or historical baseline).
- Define **3–5 targeted search queries** instead of broad vague prompts.
- Separate **Primary Sources** (official docs, GitHub releases, peer-reviewed papers, CVE advisories) from **Secondary Commentary** (blogs, forums, social threads).

## 2. Token-Safe Ingestion Pipeline
- **Never dump raw HTML or 10 full articles into context at once.**
- Extract only: `Title`, `Source/URL`, `Date`, `Key Claim/Metric`, and `Verification Status`.
- Cap each source digest to **3–5 bullet points** before synthesizing.

## 3. Verification & Anti-Hallucination Rules
1. **No Fabricated Citations:** Never invent DOIs, arXiv IDs, star counts, or benchmarks. If a metric cannot be verified from a retrieved source, mark it `[Unverified]`.
2. **Cross-Check Consensus vs Hype:** Explicitly distinguish between widely adopted production practices and experimental viral demos.
3. **License & Security Check (for FOSS tools/repos):** Always record the repository's SPDX license (`MIT`, `Apache-2.0`, `GPL-3.0`, etc.) and flag any unverified or risky supply-chain patterns.

## 4. Standard Synthesis Output Format
1. **Executive Summary** (3–5 sentences answering the core research question).
2. **Evidence Matrix** (`Topic | Primary Source | Date | Key Finding | Confidence`).
3. **Actionable Recommendations** (concrete next steps ranked by effort vs impact).
4. **Verified References** (exact URLs/citations only).
