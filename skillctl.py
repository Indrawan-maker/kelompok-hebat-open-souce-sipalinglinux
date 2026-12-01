#!/usr/bin/env python3
"""
OpenAgent-SDLC CLI (skillctl.py)
Zero-dependency Open-Source AI Agent Skills Manager, Validator, & Token Auditor.

Developed by Kelompok Open Source SI52:
- Hizbullah Abdul Karim (2441919003) — Project Lead & Core Developer
- Muhammad Indrawan Ismail (2441919026) — System Analyst & Repository Admin
- Hafizh Ashshahabah Nashiir (2441919052) — Technical Writer & QA Documentation

License: MIT
"""

from __future__ import annotations

import argparse
import math
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_SKILLS_DIR = BASE_DIR / "skills"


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
    if "token-saver" in folder_name:
        return "Core Token-Saver"
    if folder_name.startswith("sdlc-"):
        return "SDLC Lifecycle"
    if "security" in folder_name or "owasp" in folder_name or "attack" in folder_name:
        return "Security & OWASP"
    return "Specialist & Engineering"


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
        # Include any reference files when computing total full-load size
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

    print("=" * 94)
    print(f" OPENAGENT-SDLC SKILL CATALOG ({len(skills)} Modul Open-Source Tersedia)")
    print("=" * 94)
    print(f"{'No':<4} {'Nama Skill':<32} {'Kategori':<24} {'Est. Token (Index/Full)'}")
    print("-" * 94)
    for idx, s in enumerate(skills, 1):
        tok_info = f"{s.index_tokens_est:>4} / {s.full_tokens_est:<5} tok"
        print(f"{idx:<4} {s.name:<32} {s.category:<24} {tok_info}")
    print("=" * 94)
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


def cmd_install(
    skill_names: List[str], install_all: bool, target_dir: Path, generate_agents_md: bool, skills_dir: Path
) -> int:
    catalog = discover_skills(skills_dir)
    if install_all:
        selected = catalog
    else:
        selected = [s for s in catalog if s.name in skill_names or s.folder in skill_names]
        if len(selected) != len(skill_names):
            found_ids = {s.name for s in selected} | {s.folder for s in selected}
            missing = [n for n in skill_names if n not in found_ids]
            print(f"[ERROR] Skill berikut tidak ditemukan: {', '.join(missing)}")
            return 1

    if not selected:
        print("[ERROR] Pilih minimal 1 nama skill atau gunakan flag --all.")
        return 1

    dest_skills_root = target_dir.resolve() / ".agents" / "skills"
    dest_skills_root.mkdir(parents=True, exist_ok=True)

    for s in selected:
        src_folder = s.skill_md_path.parent
        dst_folder = dest_skills_root / s.folder
        if dst_folder.exists():
            shutil.rmtree(dst_folder)
        shutil.copytree(src_folder, dst_folder)
        print(f" [INSTALLED] {s.name} -> {dst_folder}")

    if generate_agents_md:
        agents_md = target_dir.resolve() / "AGENTS.md"
        lines = [
            "# OpenAgent-SDLC Index (Auto-Generated)",
            "",
            "Proyek ini menggunakan arsitektur **Progressive Disclosure** hemat token.",
            "Aktifkan dan baca `SKILL.md` terkait hanya ketika mengerjakan fase yang relevan:",
            "",
        ]
        for s in selected:
            lines.append(f"- **`{s.name}`** (`.agents/skills/{s.folder}/SKILL.md`): {s.description}")
        lines.append("")
        agents_md.write_text("\n".join(lines), encoding="utf-8")
        print(f" [GENERATED] Indeks AGENTS.md -> {agents_md}")

    print(f"\nBerhasil memasang {len(selected)} modul skill ke '{target_dir.resolve()}'!")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="skillctl",
        description="OpenAgent-SDLC: Open-Source AI Agent Skills Manager & Token-Saving Auditor",
    )
    parser.add_argument(
        "--skills-dir",
        type=Path,
        default=DEFAULT_SKILLS_DIR,
        help="Lokasi direktori sumber katalog skills (default: ./skills)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="Tampilkan seluruh katalog modul Skill AI yang tersedia")

    p_search = sub.add_parser("search", help="Cari modul Skill AI berdasarkan kata kunci")
    p_search.add_argument("query", help="Kata kunci pencarian (contoh: security, token, sdlc)")

    p_info = sub.add_parser("info", help="Tampilkan rincian metadata dan struktur suatu Skill AI")
    p_info.add_argument("skill", help="Nama skill atau folder skill")

    sub.add_parser("validate", help="Validasi kelengkapan YAML frontmatter & struktur seluruh SKILL.md")

    sub.add_parser("audit-token", help="Hitung persentase penghematan token Progressive Disclosure")

    p_inst = sub.add_parser("install", help="Pasang modul Skill AI ke direktori proyek target")
    p_inst.add_argument("skills", nargs="*", help="Nama skill yang ingin dipasang")
    p_inst.add_argument("--all", action="store_true", help="Pasang seluruh modul skill sekaligus")
    p_inst.add_argument(
        "--target",
        type=Path,
        required=True,
        help="Path direktori proyek tujuan pemasangan (.agents/skills/)",
    )
    p_inst.add_argument(
        "--agents-md",
        action="store_true",
        help="Sekaligus buat berkas indeks AGENTS.md pada root proyek tujuan",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "list":
        return cmd_list(args.skills_dir)
    if args.command == "search":
        return cmd_search(args.query, args.skills_dir)
    if args.command == "info":
        return cmd_info(args.skill, args.skills_dir)
    if args.command == "validate":
        return cmd_validate(args.skills_dir)
    if args.command == "audit-token":
        cmd_audit_token(args.skills_dir)
        return 0
    if args.command == "install":
        return cmd_install(args.skills, args.all, args.target, args.agents_md, args.skills_dir)
    return 1


if __name__ == "__main__":
    sys.exit(main())
