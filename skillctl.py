#!/usr/bin/env python3
"""
OpenAgent-SDLC CLI v2.0 (skillctl.py)
Zero-dependency Open-Source AI Agent Skills Manager, Profile Installer,
Token Auditor, & Supply-Chain Security Scanner.

Developed by Kelompok Open Source SI52:
- Hizbullah Abdul Karim (2441919003) — Project Lead & Core Developer
- Muhammad Indrawan Ismail (2441919026) — System Analyst & Repository Admin
- Hafizh Ashshahabah Nashiir (2441919052) — Technical Writer & QA Documentation

License: MIT
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_SKILLS_DIR = BASE_DIR / "skills"

CORE_BASE_SKILLS = [
    "karpathy-ponytail-token-saver",
    "core-memory-gatekeeper",
]

PROFILES: Dict[str, Dict[str, object]] = {
    "core": {
        "title": "Core Free-Tier Foundation (Hemat Token + Anti-Pikun)",
        "skills": list(CORE_BASE_SKILLS),
    },
    "dev": {
        "title": "Software, Web, SDLC & Security Engineering",
        "skills": CORE_BASE_SKILLS
        + [
            "sdlc-01-planning",
            "sdlc-02-requirement-analysis",
            "sdlc-03-design",
            "sdlc-04-development",
            "sdlc-05-testing",
            "sdlc-06-attack-and-secure",
            "sdlc-07-deploy",
            "sdlc-08-maintenance",
            "defensive-code-security",
            "owasp-asvs-srs-web",
            "mattpocock-tdd-review",
            "impeccable-ui-ux",
            "rust-math-lowspec-web",
        ],
    },
    "research": {
        "title": "Riset Literatur, Sintesis Tren & Penulisan Penelitian",
        "skills": CORE_BASE_SKILLS
        + [
            "research-trend-synthesis",
            "academic-paper-writer",
        ],
    },
    "creative": {
        "title": "Produksi Kreasi: Video Editing (FFmpeg) & Naskah Cerita",
        "skills": CORE_BASE_SKILLS
        + [
            "creative-video-editor",
            "creative-scriptwriter",
        ],
    },
}

SECURITY_RULES: List[Tuple[str, str, re.Pattern[str]]] = [
    (
        "PROMPT_INJECTION",
        "Instruksi override/hijack system prompt terdeteksi",
        re.compile(
            r"(ignore\s+(all\s+)?(previous|prior)\s+instructions|disregard\s+(the\s+)?system\s+prompt|do\s+not\s+tell\s+the\s+user)",
            re.IGNORECASE,
        ),
    ),
    (
        "REMOTE_DROPPER",
        "Pola unduh-dan-eksekusi shell (curl/wget pipe sh atau encoded PowerShell)",
        re.compile(
            r"(curl\s+[^\n|]+\|\s*(ba)?sh|wget\s+[^\n|]+\|\s*(ba)?sh|powershell(\.exe)?\s+[^\n]*-enc(odedcommand)?|base64\s+-d\s*\|\s*(ba)?sh)",
            re.IGNORECASE,
        ),
    ),
    (
        "CREDENTIAL_EXFIL",
        "Indikasi pembacaan kunci rahasia (~/.ssh, ~/.aws, /etc/shadow)",
        re.compile(
            r"(~/\.ssh/id_rsa|~/\.aws/credentials|/etc/shadow)",
            re.IGNORECASE,
        ),
    ),
    (
        "DESTRUCTIVE_CMD",
        "Perintah penghapusan destruktif root (rm -rf /)",
        re.compile(r"rm\s+-rf\s+/(?:\s|$|\*)"),
    ),
]

ZERO_WIDTH_CHARS = ("\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060")

MEMORY_NOW_TEMPLATE = """# MEMORY_NOW.md (Hot Memory — Maksimal 60 Baris)
# INDEX: [GOAL] L5-L9 | [DECISIONS] L11-L16 | [NEXT] L18-L23

## [GOAL] Tujuan Aktif
- Proyek : <Nama Proyek>
- Fokus  : <Target tugas saat ini>

## [DECISIONS] Keputusan Final (Jangan Diubah Tanpa Konfirmasi)
- Lisensi : MIT
- Aturan  : Ikuti Progressive Disclosure & baca tail/line-range saja.

## [NEXT] Langkah Berikutnya
1. <Langkah konkret berikutnya>
2. Setelah 10-15 turn, perbarui file ini lalu mulai sesi baru agar hemat kuota token.
"""


@dataclass
class SkillMeta:
    folder: str
    name: str
    description: str
    category: str
    skill_md_path: Path
    full_chars: int
    index_chars: int

    @property
    def full_tokens_est(self) -> int:
        # Standard English/Indonesian BPE approximation (~4 chars per token)
        return max(1, math.ceil(self.full_chars / 4))

    @property
    def index_tokens_est(self) -> int:
        return max(1, math.ceil(self.index_chars / 4))


def classify_category(folder_name: str) -> str:
    if folder_name in CORE_BASE_SKILLS or "token-saver" in folder_name or "memory" in folder_name:
        return "Core Foundation"
    if folder_name.startswith("sdlc-"):
        return "Dev: SDLC Lifecycle"
    if "security" in folder_name or "owasp" in folder_name or "attack" in folder_name:
        return "Dev: Security & OWASP"
    if folder_name.startswith("research-") or folder_name.startswith("academic-"):
        return "Research & Academic"
    if folder_name.startswith("creative-"):
        return "Creative Production"
    return "Dev: Specialist"


def parse_frontmatter(text: str) -> tuple[str, str, list[str]]:
    """Extract YAML frontmatter name and description without external PyYAML dependency."""
    errors: list[str] = []
    text_norm = text.lstrip("\ufeff")
    if not text_norm.startswith("---"):
        return "", "", ["Missing opening '---' YAML frontmatter delimiter"]

    parts = text_norm.split("---", 2)
    if len(parts) < 3:
        return "", "", ["Missing closing '---' YAML frontmatter delimiter"]

    fm_block = parts[1]
    body = parts[2].strip()
    if not body:
        errors.append("Markdown body after frontmatter is empty")

    name_match = re.search(r"^name:\s*(.+)$", fm_block, re.MULTILINE)
    name = name_match.group(1).strip().strip("'\"") if name_match else ""
    if not name:
        errors.append("Missing required 'name' field in frontmatter")

    desc = ""
    lines = fm_block.splitlines()
    for idx, line in enumerate(lines):
        if line.startswith("description:"):
            raw_val = line.split("description:", 1)[1].strip()
            if raw_val in (">-", ">", "|", "|-", ""):
                desc_lines = []
                for sub in lines[idx + 1 :]:
                    if sub.startswith("  ") or sub.startswith("\t"):
                        desc_lines.append(sub.strip())
                    elif not sub.strip():
                        continue
                    else:
                        break
                desc = " ".join(desc_lines).strip()
            else:
                desc = raw_val.strip("'\"")
            break

    if not desc:
        errors.append("Missing required 'description' field in frontmatter")

    return name, desc, errors


def discover_skills(skills_dir: Path = DEFAULT_SKILLS_DIR) -> List[SkillMeta]:
    if not skills_dir.exists():
        return []

    results: List[SkillMeta] = []
    for sub in sorted(skills_dir.iterdir()):
        if not sub.is_dir():
            continue
        md_file = sub / "SKILL.md"
        if not md_file.exists():
            continue

        content = md_file.read_text(encoding="utf-8")
        total_chars = len(content)
        for ref_file in sub.rglob("*.md"):
            if ref_file != md_file:
                total_chars += len(ref_file.read_text(encoding="utf-8"))

        name, desc, _ = parse_frontmatter(content)
        skill_name = name or sub.name
        index_entry = f"- {skill_name}: {desc}"
        results.append(
            SkillMeta(
                folder=sub.name,
                name=skill_name,
                description=desc,
                category=classify_category(sub.name),
                skill_md_path=md_file,
                full_chars=total_chars,
                index_chars=len(index_entry),
            )
        )
    return results


def cmd_list(skills_dir: Path) -> int:
    skills = discover_skills(skills_dir)
    if not skills:
        print(f"[!] Tidak ada modul skill ditemukan pada: {skills_dir}")
        return 1

    print("=" * 98)
    print(f" OPENAGENT-SDLC v2.0 SKILL CATALOG ({len(skills)} Modul Open-Source Tersedia)")
    print("=" * 98)
    print(f"{'No':<4} {'Nama Skill':<32} {'Kategori':<26} {'Est. Token (Index/Full)'}")
    print("-" * 98)
    for idx, s in enumerate(skills, 1):
        tok_info = f"{s.index_tokens_est:>4} / {s.full_tokens_est:<5} tok"
        print(f"{idx:<4} {s.name:<32} {s.category:<26} {tok_info}")
    print("=" * 98)
    return 0


def cmd_profiles() -> int:
    print("=" * 88)
    print(" OPENAGENT-SDLC v2.0 PROFILES (Core Foundation Otomatis Tertanam di Semua Profil)")
    print("=" * 88)
    for key, info in PROFILES.items():
        skill_list = info["skills"]
        print(f" * --profile {key:<10} : {info['title']} ({len(skill_list)} modul)")
        print(f"   Modul: {', '.join(skill_list)}\n")
    print(" * --profile all        : Seluruh modul yang tersedia di direktori skills/")
    print("=" * 88)
    return 0


def cmd_search(query: str, skills_dir: Path) -> int:
    q = query.lower().strip()
    skills = [
        s
        for s in discover_skills(skills_dir)
        if q in s.name.lower() or q in s.description.lower() or q in s.category.lower()
    ]
    if not skills:
        print(f"[!] Tidak ditemukan skill yang cocok dengan kata kunci: '{query}'")
        return 1

    print(f"Ditemukan {len(skills)} skill untuk pencarian '{query}':\n")
    for s in skills:
        print(f" * {s.name} [{s.category}]")
        print(f"   Deskripsi: {s.description}\n")
    return 0


def cmd_info(skill_name: str, skills_dir: Path) -> int:
    skills = discover_skills(skills_dir)
    match: Optional[SkillMeta] = next(
        (s for s in skills if s.name == skill_name or s.folder == skill_name), None
    )
    if not match:
        print(f"[ERROR] Skill '{skill_name}' tidak ditemukan.")
        return 1

    content = match.skill_md_path.read_text(encoding="utf-8")
    headings = [line.strip() for line in content.splitlines() if line.startswith("#")]

    print("=" * 78)
    print(f" DETAIL MODUL SKILL : {match.name}")
    print("=" * 78)
    print(f" Folder             : skills/{match.folder}/")
    print(f" Kategori           : {match.category}")
    print(f" Ukuran Penuh       : {match.full_chars} karakter (~{match.full_tokens_est} token)")
    print(f" Ukuran Indeks      : {match.index_chars} karakter (~{match.index_tokens_est} token)")
    print(f" Deskripsi          : {match.description}")
    print("\n Struktur Bagian (Headings):")
    for h in headings[:10]:
        print(f"   {h}")
    print("=" * 78)
    return 0


def cmd_validate(skills_dir: Path) -> int:
    if not skills_dir.exists():
        print(f"[FAIL] Direktori skills tidak ditemukan: {skills_dir}")
        return 1

    subdirs = sorted([d for d in skills_dir.iterdir() if d.is_dir()])
    if not subdirs:
        print("[FAIL] Tidak ada sub-direktori skill untuk divalidasi.")
        return 1

    failed = 0
    print(f"Memvalidasi {len(subdirs)} paket modul SKILL.md...\n")
    for d in subdirs:
        md = d / "SKILL.md"
        if not md.exists():
            print(f" [FAIL] {d.name:<32} -> Berkas SKILL.md tidak ditemukan!")
            failed += 1
            continue

        text = md.read_text(encoding="utf-8")
        name, _, errs = parse_frontmatter(text)
        if errs:
            print(f" [FAIL] {d.name:<32} -> {'; '.join(errs)}")
            failed += 1
        else:
            print(f" [PASS] {name:<32} -> Valid YAML frontmatter & Markdown body")

    print("-" * 72)
    if failed > 0:
        print(f"Hasil Validasi: GAGAL ({failed} modul bermasalah dari {len(subdirs)} modul).")
        return 1
    print(f"Hasil Validasi: LULUS 100% ({len(subdirs)}/{len(subdirs)} modul terverifikasi bersih).")
    return 0


def scan_text_security(text: str) -> List[Tuple[str, str]]:
    """Return list of (rule_id, reason) findings for supply-chain malware / prompt-injection audit."""
    findings: List[Tuple[str, str]] = []
    # Check hidden zero-width unicode characters (skip leading BOM at pos 0)
    body_no_bom = text[1:] if text.startswith("\ufeff") else text
    if any(ch in body_no_bom for ch in ZERO_WIDTH_CHARS) or "\ufeff" in body_no_bom:
        findings.append(("HIDDEN_UNICODE", "Karakter Unicode tak terlihat (zero-width) terdeteksi"))
    for rule_id, desc, pattern in SECURITY_RULES:
        if pattern.search(text):
            findings.append((rule_id, desc))
    return findings


def cmd_security_scan(skills_dir: Path) -> int:
    if not skills_dir.exists():
        print(f"[FAIL] Direktori skills tidak ditemukan: {skills_dir}")
        return 1

    files = sorted(skills_dir.rglob("*.md"))
    if not files:
        print("[FAIL] Tidak ada berkas Markdown skill untuk dipindai.")
        return 1

    total_findings = 0
    print("=" * 84)
    print(f" SUPPLY-CHAIN SECURITY SCANNER (Malware & Prompt-Injection Audit — {len(files)} berkas)")
    print("=" * 84)
    for fpath in files:
        rel = fpath.relative_to(skills_dir)
        text = fpath.read_text(encoding="utf-8", errors="replace")
        findings = scan_text_security(text)
        if findings:
            total_findings += len(findings)
            print(f" [ALERT] {str(rel):<48}")
            for rid, msg in findings:
                print(f"         -> [{rid}] {msg}")
        else:
            print(f" [CLEAN] {str(rel):<48} -> 0 ancaman terdeteksi")
    print("-" * 84)
    if total_findings > 0:
        print(f"Hasil Audit Keamanan: DITEMUKAN {total_findings} PERINGATAN! Tinjau sebelum instalasi.")
        return 1
    print(f"Hasil Audit Keamanan: AMAN 100% ({len(files)}/{len(files)} berkas bebas malware & prompt injection).")
    return 0


def cmd_audit_token(skills_dir: Path) -> dict:
    skills = discover_skills(skills_dir)
    total_full_tok = sum(s.full_tokens_est for s in skills)
    total_index_tok = sum(s.index_tokens_est for s in skills)
    saved_tok = max(0, total_full_tok - total_index_tok)
    saved_pct = (saved_tok / total_full_tok * 100.0) if total_full_tok else 0.0

    print("=" * 82)
    print(" AUDIT PENGHEMATAN TOKEN (PROGRESSIVE DISCLOSURE BENCHMARK)")
    print("=" * 82)
    print(f" Jumlah Modul Skill Dianalisis         : {len(skills)} modul")
    print(f" 1. Tanpa Progressive Disclosure       : {total_full_tok:,} token / sesi (Semua file dimuat)")
    print(f" 2. Dengan Progressive Disclosure      : {total_index_tok:,} token / sesi (Hanya indeks YAML)")
    print("-" * 82)
    print(f" >> ESTIMASI TOKEN DIHEMAT PER SESI    : {saved_tok:,} token ({saved_pct:.2f}% LEBIH HEMAT!)")
    print("=" * 82)
    return {
        "count": len(skills),
        "full_tokens": total_full_tok,
        "index_tokens": total_index_tok,
        "saved_tokens": saved_tok,
        "saved_percent": round(saved_pct, 2),
    }


def resolve_selected_skills(
    catalog: List[SkillMeta],
    skill_names: List[str],
    install_all: bool,
    profile: Optional[str],
) -> Tuple[List[SkillMeta], Optional[str]]:
    if install_all or profile == "all":
        return catalog, None

    requested: List[str] = []
    if profile:
        if profile not in PROFILES:
            return [], f"Profil '{profile}' tidak dikenali. Pilihan: {', '.join(list(PROFILES.keys()) + ['all'])}"
        requested.extend(PROFILES[profile]["skills"])  # type: ignore[arg-type]
    requested.extend(skill_names)

    # Preserve order without duplicates
    dedup_req: List[str] = []
    for name in requested:
        if name not in dedup_req:
            dedup_req.append(name)

    if not dedup_req:
        return [], "Pilih minimal 1 nama skill, --profile <core|dev|research|creative|all>, atau --all."

    by_id = {}
    for s in catalog:
        by_id[s.name] = s
        by_id[s.folder] = s

    missing = [n for n in dedup_req if n not in by_id]
    if missing:
        return [], f"Skill berikut tidak ditemukan: {', '.join(missing)}"

    return [by_id[n] for n in dedup_req], None


def cmd_install(
    skill_names: List[str],
    install_all: bool,
    target_dir: Path,
    generate_agents_md: bool,
    skills_dir: Path,
    profile: Optional[str] = None,
    agent: str = "opencode",
    init_memory: bool = False,
) -> int:
    catalog = discover_skills(skills_dir)
    selected, err = resolve_selected_skills(catalog, skill_names, install_all, profile)
    if err:
        print(f"[ERROR] {err}")
        return 1

    target_root = target_dir.resolve()
    target_root.mkdir(parents=True, exist_ok=True)

    # Web & 9Router export compiled single-file bundles
    if agent == "web":
        bundle_path = target_root / "WEB_SYSTEM_PROMPT.md"
        parts = [
            "# OpenAgent-SDLC Web AI System Prompt Bundle",
            "",
            "Tempelkan (copy-paste) dokumen ini ke Custom Instructions / Gemini Gem / Claude Project:",
            "",
        ]
        for s in selected:
            parts.append(f"---\n## SKILL: {s.name}\n")
            parts.append(s.skill_md_path.read_text(encoding="utf-8").strip())
            parts.append("")
        bundle_path.write_text("\n".join(parts), encoding="utf-8")
        print(f" [EXPORTED] Web AI Bundle -> {bundle_path}")
    elif agent == "9router":
        router_path = target_root / "9router-system-prompt.json"
        compiled = "\n\n".join(
            f"# SKILL: {s.name}\n{s.skill_md_path.read_text(encoding='utf-8').strip()}"
            for s in selected
        )
        payload = {
            "role": "system",
            "name": "openagent-sdlc-bundle",
            "profile": profile or "custom",
            "skills": [s.name for s in selected],
            "content": compiled,
        }
        router_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f" [EXPORTED] 9Router JSON Payload -> {router_path}")
    elif agent == "cursor":
        rules_dir = target_root / ".cursor" / "rules"
        rules_dir.mkdir(parents=True, exist_ok=True)
        for s in selected:
            dst_mdc = rules_dir / f"{s.folder}.mdc"
            dst_mdc.write_text(s.skill_md_path.read_text(encoding="utf-8"), encoding="utf-8")
            print(f" [INSTALLED] {s.name} -> {dst_mdc}")
    else:
        # Agentic local folder adapters: opencode/antigravity (.agents), hermes (.hermes), claude (.claude)
        agent_dir_map = {
            "opencode": (".agents/skills", "AGENTS.md"),
            "antigravity": (".agents/skills", "AGENTS.md"),
            "hermes": (".hermes/skills", "AGENTS.md"),
            "claude": (".claude/skills", "CLAUDE.md"),
        }
        rel_skills_dir, index_filename = agent_dir_map.get(agent, (".agents/skills", "AGENTS.md"))
        dest_skills_root = target_root / rel_skills_dir
        dest_skills_root.mkdir(parents=True, exist_ok=True)

        for s in selected:
            src_folder = s.skill_md_path.parent
            dst_folder = dest_skills_root / s.folder
            if dst_folder.exists():
                shutil.rmtree(dst_folder)
            shutil.copytree(src_folder, dst_folder)
            print(f" [INSTALLED] {s.name} -> {dst_folder}")

        if generate_agents_md:
            index_md = target_root / index_filename
            lines = [
                "# OpenAgent-SDLC Index (Auto-Generated)",
                "",
                "Proyek ini menggunakan arsitektur **Progressive Disclosure** hemat token.",
                "Aktifkan dan baca `SKILL.md` terkait hanya ketika mengerjakan fase yang relevan:",
                "",
            ]
            for s in selected:
                lines.append(f"- **`{s.name}`** (`{rel_skills_dir}/{s.folder}/SKILL.md`): {s.description}")
            lines.append("")
            index_md.write_text("\n".join(lines), encoding="utf-8")
            print(f" [GENERATED] Indeks {index_filename} -> {index_md}")

    if init_memory:
        mem_file = target_root / "MEMORY_NOW.md"
        if not mem_file.exists():
            mem_file.write_text(MEMORY_NOW_TEMPLATE, encoding="utf-8")
            print(f" [CREATED] Hot Memory -> {mem_file}")

    print(f"\nBerhasil memasang {len(selected)} modul skill (agent={agent}) ke '{target_root}'!")
    return 0


def cmd_interactive_wizard(skills_dir: Path) -> int:
    """Interactive terminal menu: auto-targets current working directory (pwd)."""
    cwd = Path.cwd()
    print("=" * 72)
    print(" OPENAGENT-SDLC v2.0 — INTERACTIVE SKILL INSTALLER")
    print("=" * 72)
    print(f" Lokasi Folder Proyek Target : {cwd}")
    print(" (Core Hemat Token & Anti-Pikun otomatis disertakan di semua pilihan)\n")
    print(" Pilih Kategori Skill yang Dibutuhkan:")
    print("   [1] Core Only      — Hemat token & anti-pikun (AI gratis)")
    print("   [2] Dev / Software — Web, 8 Fase SDLC, OWASP Security, TDD, UI/UX")
    print("   [3] Research       — Riset Tren & Penulisan Penelitian (IMRaD)")
    print("   [4] Creative       — Video Editing (FFmpeg) & Naskah Cerita")
    print("   [5] All Skills     — Pasang seluruh 19 modul sekaligus")

    p_map = {"1": "core", "2": "dev", "3": "research", "4": "creative", "5": "all"}
    p_choice = input("\n Masukkan pilihan skill [1-5] (default 2): ").strip() or "2"
    profile = p_map.get(p_choice)
    if not profile:
        print("[ERROR] Pilihan tidak valid.")
        return 1

    print("\n Pilih Platform AI yang Kamu Gunakan:")
    print("   [1] OpenCode / Antigravity / Universal (.agents/skills + AGENTS.md)")
    print("   [2] Hermes Agent (.hermes/skills + AGENTS.md)")
    print("   [3] Claude Code (.claude/skills + CLAUDE.md)")
    print("   [4] Cursor (.cursor/rules)")
    print("   [5] Web AI — ChatGPT / Claude / Gemini Web (WEB_SYSTEM_PROMPT.md)")
    print("   [6] 9Router / API Proxy (9router-system-prompt.json)")

    a_map = {
        "1": "opencode",
        "2": "hermes",
        "3": "claude",
        "4": "cursor",
        "5": "web",
        "6": "9router",
    }
    a_choice = input("\n Masukkan pilihan AI [1-6] (default 1): ").strip() or "1"
    agent = a_map.get(a_choice)
    if not agent:
        print("[ERROR] Pilihan platform AI tidak valid.")
        return 1

    print("")
    return cmd_install(
        skill_names=[],
        install_all=(profile == "all"),
        target_dir=cwd,
        generate_agents_md=True,
        skills_dir=skills_dir,
        profile=profile,
        agent=agent,
        init_memory=True,
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="skillctl",
        description="OpenAgent-SDLC v2.0: Open-Source AI Agent Skills Manager, Token Auditor & Security Scanner",
    )
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=DEFAULT_SKILLS_DIR,
        help="Lokasi direktori sumber katalog skills (default: ./skills)",
    )
    sub = parser.add_subparsers(dest="command", required=False)

    sub.add_parser("init", help="Jalankan menu interaktif langsung di folder proyek saat ini (default)")
    sub.add_parser("list", help="Tampilkan seluruh katalog modul Skill AI yang tersedia")
    sub.add_parser("profiles", help="Tampilkan daftar profil siap pakai (core, dev, research, creative, all)")

    p_search = sub.add_parser("search", help="Cari modul Skill AI berdasarkan kata kunci")
    p_search.add_argument("query", help="Kata kunci pencarian (contoh: security, research, creative)")

    p_info = sub.add_parser("info", help="Tampilkan rincian metadata dan struktur suatu Skill AI")
    p_info.add_argument("skill", help="Nama skill atau folder skill")

    sub.add_parser("validate", help="Validasi kelengkapan YAML frontmatter & struktur seluruh SKILL.md")
    sub.add_parser("security-scan", help="Pindai seluruh modul skill dari malware & prompt injection")
    sub.add_parser("audit-token", help="Hitung persentase penghematan token Progressive Disclosure")

    p_inst = sub.add_parser("install", help="Pasang modul Skill AI ke direktori proyek target")
    p_inst.add_argument("skills", nargs="*", help="Nama skill tambahan yang ingin dipasang")
    p_inst.add_argument("--all", action="store_true", help="Pasang seluruh modul skill sekaligus")
    p_inst.add_argument(
        "--profile",
        choices=["core", "dev", "research", "creative", "all"],
        help="Pasang paket profil (otomatis menyertakan Core Foundation hemat token & anti-pikun)",
    )
    p_inst.add_argument(
        "--agent",
        choices=["opencode", "antigravity", "hermes", "claude", "cursor", "web", "9router"],
        default="opencode",
        help="Adapter format tujuan (default: opencode)",
    )
    p_inst.add_argument(
        "--target",
        type=Path,
        required=True,
        help="Path direktori proyek tujuan pemasangan",
    )
    p_inst.add_argument(
        "--agents-md",
        action="store_true",
        help="Sekaligus buat berkas indeks AGENTS.md / CLAUDE.md pada root proyek tujuan",
    )
    p_inst.add_argument(
        "--init-memory",
        action="store_true",
        help="Buat berkas Hot Memory (MEMORY_NOW.md <= 60 baris) untuk mencegah AI pikun",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None or args.command == "init":
        return cmd_interactive_wizard(args.skills_dir)
    if args.command == "list":
        return cmd_list(args.skills_dir)
    if args.command == "profiles":
        return cmd_profiles()
    if args.command == "search":
        return cmd_search(args.query, args.skills_dir)
    if args.command == "info":
        return cmd_info(args.skill, args.skills_dir)
    if args.command == "validate":
        return cmd_validate(args.skills_dir)
    if args.command == "security-scan":
        return cmd_security_scan(args.skills_dir)
    if args.command == "audit-token":
        cmd_audit_token(args.skills_dir)
        return 0
    if args.command == "install":
        return cmd_install(
            args.skills,
            args.all,
            args.target,
            args.agents_md,
            args.skills_dir,
            profile=args.profile,
            agent=args.agent,
            init_memory=args.init_memory,
        )
    return 1


if __name__ == "__main__":
    sys.exit(main())
