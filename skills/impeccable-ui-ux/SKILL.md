---
name: impeccable-ui-ux
description: Enforce Impeccable UI/UX design laws (pbakaus/impeccable), anti-AI-slop rules, Chrome Modern Web Guidance native HTML/CSS primitives, and Golden Ratio (phi = 1.618) + Fibonacci spatial proportions. Activate whenever designing, generating, or reviewing HTML, CSS, templates, forms, tables, dialogs, or frontend UX.
---

# Impeccable UI/UX & Modern Web Guidance Skill

Combines **Paul Bakaus's `impeccable` Design Engineering Laws**, **Chrome `modern-web-guidance` Baseline Web Primitives**, and **Golden Ratio ($\varphi = 1.618$) Mathematical Proportions** to eliminate generic "AI slop" and produce high-craft, accessible, zero-bloat web interfaces.

---

## 1. The 5 Forbidden "AI Slop" Anti-Patterns (`impeccable` Detector Rules)

Never generate any of these 5 visual clichés:
1. **No Uncalibrated Font Monotony:**
   - Do not slap generic unstyled `Inter` everywhere without typographic hierarchy.
   - For financial ledgers and currency tables (`SI-Keluarga`), **MANDATE** `font-variant-numeric: tabular-nums;` (and a clean monospace/tabular stack for `Rp` amounts, dates, and masked account numbers `****-****-1234`) so digits align vertically to the pixel.
2. **No Purple-to-Blue / Indigo SaaS Gradients:**
   - Never use `linear-gradient(...)` with violet, indigo, or neon blue (`#6366f1`, `#8b5cf6`).
   - Use purposeful, high-trust financial surfaces (deep forest/teal `#0f3d3e`, crisp paper `#ffffff`, warm stone `#f4f6f8`, emerald `#065f46` for `MASUK`, crimson `#991b1b` for `KELUAR`).
3. **No Cards Nested Inside Cards:**
   - Never wrap a `.card` inside another `.card` with redundant borders and box-shadows.
   - Group related content within a single container using **Fibonacci spacing** (`8px`, `13px`, `21px`, `34px`) and subtle `1px solid` horizontal dividers.
4. **No Gray Text on Colored Backgrounds:**
   - Never place muted gray text on colored badges, headers, or dark surfaces.
   - Enforce **WCAG AAA ($\ge 7:1$)** contrast ratio for all primary text and financial figures.
5. **No Floating Icon Tiles Above Section Headings:**
   - Do not place decorative rounded-square icon boxes centered above headings. Keep section headers left-aligned, scannable, and action-oriented.

---

## 2. Chrome Modern Web Guidance (Native Zero-JS-Bloat Primitives)

Always prefer native Baseline HTML/CSS platform capabilities over custom JS widgets:

### A. Confirmation & Input Modals (`<dialog>`)
- Use the native `<dialog>` element opened via `.showModal()` for destructive confirmations (e.g., menghapus transaksi atau rekening keluarga).
- Style backdrop natively via `dialog::backdrop { background: rgb(17 24 39 / 0.55); }` and close via `<form method="dialog">` or `commandfor` / `close()`.

### B. Forms, Validation & Numeric Input UX
- Always pair every `<input>` and `<select>` with an explicit `<label for="...">`.
- For Rupiah nominal inputs (`amount`), use `type="number" min="1" max="1000000000" step="1" inputmode="numeric" required`.
- **Use `:user-invalid` instead of `:invalid`:** Never show red error borders on untouched empty form fields before the user interacts with them:
  ```css
  input:user-invalid, select:user-invalid {
    border-color: var(--color-keluar);
    outline-color: var(--color-keluar);
  }
  ```

### C. Responsive Financial Data Tables
- Wrap data tables (`transactions`, `audit_logs`) in a scroll container (`overflow-x: auto; -webkit-overflow-scrolling: touch;`) with `<caption>` or `aria-label`.
- Right-align all numeric/Rupiah columns (`text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap;`) and left-align text/category columns.

### D. Accessibility & Motion Hygiene
- Respect `prefers-reduced-motion`:
  ```css
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: 0.01ms !important;
      transition-duration: 0.01ms !important;
      scroll-behavior: auto !important;
    }
  }
  ```
- Provide visible `:focus-visible` outlines (`outline: 2px solid var(--accent-primary); outline-offset: 2px;`) on all interactive controls.

---

## 3. Mathematical Spatial System (Golden Ratio $\varphi = 1.618$ & Fibonacci)

- **Grid Proportion:** Main workspace vs. summary/account sidebar uses `grid-template-columns: 1.618fr 1fr;` (`61.8% : 38.2%`), collapsing cleanly to `1fr` at `@media (max-width: 768px)`.
- **Fibonacci Spacing Tokens Only:** `5px`, `8px`, `13px`, `21px`, `34px`, `55px`.
- **UX Writing & Harden Rules (`/impeccable harden`):**
  - Keep Indonesian microcopy concise and outcome-focused (*"Catat Kas Masuk"*, *"Hapus Rekening"*, *"Keluar Sesi"*).
  - Always design explicit **Empty States** (e.g., *"Belum ada mutasi kas bulan ini"*), **Error Banners** (generic, non-technical), and long-text wrapping (`overflow-wrap: anywhere`) so layout never breaks.
