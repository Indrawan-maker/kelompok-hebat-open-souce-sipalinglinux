---
name: core-memory-gatekeeper
description: >-
  Core anti-amnesia local memory and free-tier token-budget guard. Prevents AI
  context rot by maintaining a compact Hot Memory (MEMORY_NOW.md <= 60 lines),
  reading only targeted line ranges or tail outputs instead of full logs, and
  enforcing session reset checkpoints before hitting RPM/TPM rate limits.
---

# Core Memory Gatekeeper & Free-Tier Token Guard

## Purpose
Solve the two biggest failure modes of long-running CLI AI agents (especially on free-tier APIs):
1. **Context Rot ("AI Pikun"):** Losing early decisions after compaction/truncation.
2. **Quadratic Token Blowup ($O(N^2)$):** Re-sending entire chat histories and raw terminal logs on every tool call until hitting `429 Too Many Requests`.

## 1. Hot vs Cold Local Memory (Zero Vendor Lock-in)
Keep project memory in plain local Markdown files so you can switch models/CLIs (Gemini CLI, OpenCode, Claude Code, Hermes, Ollama) without losing state:
- **`MEMORY_NOW.md` (Hot Memory — HARD CAP: <= 60 lines):**
  - Store ONLY: current goal, finalized architectural decisions, active branch/files, known blockers, and the exact next step.
  - Put a compact `# INDEX` block at lines 1–10 if topic sections exist.
- **`memory/archive_YYYY-MM.md` (Cold Archive):**
  - Move completed milestones and old logs here. **NEVER read `memory/archive_*` in full** unless the user explicitly asks for historical details.

## 2. Selective Reading Protocol (Never Dump Full Files)
- **Locate before reading:** Use `grep -n` / `rg -n` to find the exact line numbers first.
- **Read tails, not full logs:** For test outputs or activity logs, read only the last 20–30 lines (`tail -n 30` on Linux/Bash or `Get-Content -Tail 30` on PowerShell).
- **Line-range reads:** Read only the needed range (`sed -n '40,75p'` or `StartLine..EndLine`) instead of loading entire 500+ line files.

## 3. Free-Tier Token Budget & Session Reset Rule
- **Base overhead target:** Keep `AGENTS.md` + `MEMORY_NOW.md` under **~2,500 tokens**.
- **Cut-off checkpoint:** After **10–15 turns** or right after completing one atomic task:
  1. Update `MEMORY_NOW.md` (keep it <= 60 lines).
  2. Recommend starting a fresh session (`/clear` or new chat) so the next turn resets the $O(N^2)$ input-token curve back to zero.
- **Output discipline:** Never paste 200-line raw stack traces or redundant explanations into chat; summarize root cause + exact diff.
