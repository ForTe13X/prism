"""Generate modern minimalistic GitHub Light/Dark adaptive SVG charts for the Prism README.

All metrics reflect verified PRISM-HYPERION v2.5 live polyglot benchmarks,
5-round recursive red-team critic audits, and controlled scientific parity tests.
Outputs paired *-dark.svg and *-light.svg files into docs/charts/.
Zero external dependencies (Python standard library only).
"""

from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "docs" / "charts"

FONT_SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "card_bg": "#161b22",
        "card_bg_alt": "#0d1117",
        "card_border": "#262c36",
        "divider": "#262c36",
        "grid": "#21262d",
        "text": "#f0f6fc",
        "text_sec": "#9aa4b2",
        "text_muted": "#6e7681",
        "emerald": "#34d399",
        "emerald_soft": "#102d27",
        "sky": "#38bdf8",
        "sky_soft": "#102736",
        "amber": "#fbbf24",
        "amber_soft": "#2e2412",
        "violet": "#a78bfa",
        "violet_soft": "#211a36",
        "coral": "#f87171",
        "coral_soft": "#34171a",
        "slate_bar": "#30363d",
        "heat_lo": (28, 33, 44),
        "heat_hi": (16, 118, 92),
        "heat_txt": "#f0f6fc",
    },
    "light": {
        "card_bg": "#f8fafc",
        "card_bg_alt": "#ffffff",
        "card_border": "#e2e8f0",
        "divider": "#e2e8f0",
        "grid": "#e2e8f0",
        "text": "#0f172a",
        "text_sec": "#475569",
        "text_muted": "#64748b",
        "emerald": "#059669",
        "emerald_soft": "#ecfdf5",
        "sky": "#0284c7",
        "sky_soft": "#f0f9ff",
        "amber": "#d97706",
        "amber_soft": "#fffbeb",
        "violet": "#7c3aed",
        "violet_soft": "#f5f3ff",
        "coral": "#dc2626",
        "coral_soft": "#fef2f2",
        "slate_bar": "#cbd5e1",
        "heat_lo": (235, 240, 246),
        "heat_hi": (52, 168, 131),
        "heat_txt": "#0f172a",
    },
}


def lerp_rgb(c0: tuple[int, int, int], c1: tuple[int, int, int], f: float) -> str:
    f = max(0.0, min(1.0, f))
    r = int(round(c0[0] + (c1[0] - c0[0]) * f))
    g = int(round(c0[1] + (c1[1] - c0[1]) * f))
    b = int(round(c0[2] + (c1[2] - c0[2]) * f))
    return f"#{r:02x}{g:02x}{b:02x}"


def svg_wrap(w: int, h: int, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img">\n'
        f"  <style>\n"
        f"    .sans {{ font-family: {FONT_SANS}; }}\n"
        f"    .mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}\n"
        f"  </style>\n"
        f"{body}\n"
        f"</svg>\n"
    )


def render_kpi_strip(t: dict) -> str:
    w, h = 960, 122
    cards = [
        ("CORE PIPELINE", "205.2×", "26.57 ms vs Python 5,453 ms", t["emerald"]),
        ("DATAGEN 1K SWEEP", "532.6×", "7.35 ms · 135,984 pkgs/s", t["sky"]),
        ("5-CRITIC QA", "10.0 / 10", "Auto C1–C4 · Visual UX 9.7/10", t["violet"]),
        ("AXIOM TOKEN SAVING", "~61%", "vs bare RAG · Split 0.62 → 0.95", t["amber"]),
    ]
    gap = 14
    cw = (w - gap * 3) / 4.0
    parts = []
    for i, (label, val, sub, accent) in enumerate(cards):
        x = i * (cw + gap)
        parts.append(
            f'  <rect x="{x + 0.5:.1f}" y="0.5" width="{cw - 1:.1f}" height="{h - 1}" rx="12" '
            f'fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>'
        )
        parts.append(f'  <rect x="{x + 18:.1f}" y="17" width="22" height="3" rx="1.5" fill="{accent}"/>')
        parts.append(
            f'  <text x="{x + 18:.1f}" y="39" class="sans" font-size="10.2" font-weight="600" '
            f'letter-spacing="0.09em" fill="{t["text_muted"]}">{escape(label)}</text>'
        )
        parts.append(
            f'  <text x="{x + 18:.1f}" y="77" class="mono" font-size="27.5" font-weight="700" '
            f'fill="{t["text"]}">{escape(val)}</text>'
        )
        parts.append(
            f'  <text x="{x + 18:.1f}" y="102" class="sans" font-size="10.8" '
            f'fill="{t["text_sec"]}">{escape(sub)}</text>'
        )
    return svg_wrap(w, h, "\n".join(parts))


def render_polyglot_perf(t: dict) -> str:
    w, h = 960, 384
    gap = 14
    cw = (w - gap) / 2.0

    parts = [
        f'  <rect x="0.5" y="0.5" width="{cw - 1:.1f}" height="{h - 1}" rx="12" '
        f'fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>',
        f'  <rect x="{cw + gap + 0.5:.1f}" y="0.5" width="{cw - 1:.1f}" height="{h - 1}" rx="12" '
        f'fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>',
    ]

    # === Left Card: End-to-End Pipeline Speedup ===
    lx = 20.0
    lw = cw - 40.0
    parts.append(
        f'  <text x="{lx}" y="30" class="sans" font-size="13.5" font-weight="650" fill="{t["text"]}">'
        f"End-to-End Research Pipeline (v1 → v2.5)</text>"
    )
    parts.append(
        f'  <text x="{lx}" y="48" class="sans" font-size="11" fill="{t["text_muted"]}">'
        f"Upstream Python FastAPI vs 4-language native PRISM-HYPERION (~6.3 MB)</text>"
    )
    parts.append(f'  <line x1="{lx}" y1="62" x2="{cw - 20:.1f}" y2="62" stroke="{t["divider"]}" stroke-width="1"/>')

    parts.append(f'  <rect x="{lx}" y="72" width="10" height="6" rx="2" fill="{t["slate_bar"]}"/>')
    parts.append(f'  <text x="{lx + 15}" y="78" class="sans" font-size="10.2" fill="{t["text_muted"]}">Python v1</text>')
    parts.append(f'  <rect x="{lx + 84}" y="72" width="10" height="6" rx="2" fill="{t["emerald"]}"/>')
    parts.append(f'  <text x="{lx + 99}" y="78" class="sans" font-size="10.2" fill="{t["text_sec"]}">HYPERION v2.5 (4-Lang Native)</text>')

    pipe_rows = [
        ("48-Frame Synth (SHA-NI)", "63.3 ms", "2.96 ms", "21.4×", 0.22, 1.00, t["sky"]),
        ("2-Ch Split · 40 Seeds (ASM+MT)", "1,021.8 ms", "7.58 ms", "134.8×", 0.10, 1.00, t["violet"]),
        ("Nexus Gate60 + BH-FDR12", "4,361.2 ms", "15.97 ms", "273.1×", 0.06, 1.00, t["amber"]),
        ("TOTAL Comparable Core Pipeline", "5,453.0 ms", "26.57 ms", "205.2×", 0.08, 1.00, t["emerald"]),
        ("Integrated Datagen 1K Sweep", "3,916.4 ms", "7.35 ms", "532.6×", 0.04, 1.00, t["emerald"]),
    ]
    ry = 106
    for title, old_lbl, new_lbl, badge, f_old, f_new, col in pipe_rows:
        is_tot = title.startswith("TOTAL")
        parts.append(
            f'  <text x="{lx}" y="{ry}" class="sans" font-size="11.2" font-weight="{"650" if is_tot else "520"}" '
            f'fill="{t["text"]}">{escape(title)}</text>'
        )
        bw = 58
        bx = lx + lw - bw
        parts.append(f'  <rect x="{bx:.1f}" y="{ry - 11}" width="{bw}" height="16" rx="4" fill="{t["emerald_soft"]}"/>')
        parts.append(
            f'  <text x="{bx + bw/2:.1f}" y="{ry + 0.5}" text-anchor="middle" class="mono" '
            f'font-size="10" font-weight="700" fill="{t["emerald"]}">{escape(badge)}</text>'
        )
        bar_len = lw - 102
        parts.append(f'  <rect x="{lx}" y="{ry + 6}" width="{bar_len:.1f}" height="5" rx="2.5" fill="{t["grid"]}"/>')
        parts.append(f'  <rect x="{lx}" y="{ry + 6}" width="{max(bar_len * f_old, 6):.1f}" height="5" rx="2.5" fill="{t["slate_bar"]}"/>')
        parts.append(
            f'  <text x="{lx + lw:.1f}" y="{ry + 11.5}" text-anchor="end" class="mono" font-size="9.5" '
            f'fill="{t["text_muted"]}">{escape(old_lbl)}</text>'
        )
        parts.append(f'  <rect x="{lx}" y="{ry + 15}" width="{bar_len:.1f}" height="6" rx="3" fill="{t["grid"]}"/>')
        parts.append(f'  <rect x="{lx}" y="{ry + 15}" width="{bar_len * f_new:.1f}" height="6" rx="3" fill="{col}"/>')
        parts.append(
            f'  <text x="{lx + lw:.1f}" y="{ry + 21.5}" text-anchor="end" class="mono" font-size="9.8" '
            f'font-weight="650" fill="{t["text"]}">{escape(new_lbl)}</text>'
        )
        ry += 53

    # === Right Card: Pure Kernel & Policy Solver Showdown (Lower is Better) ===
    rx0 = cw + gap
    rx = rx0 + 20.0
    rw = cw - 40.0
    parts.append(
        f'  <text x="{rx:.1f}" y="30" class="sans" font-size="13.5" font-weight="650" fill="{t["text"]}">'
        f"Pure Kernel &amp; Policy Solver Showdown</text>"
    )
    parts.append(
        f'  <text x="{rx:.1f}" y="48" class="sans" font-size="11" fill="{t["text_muted"]}">'
        f"Measured wall latency in ms (lower is better · exact error bounds)</text>"
    )
    parts.append(f'  <line x1="{rx:.1f}" y1="62" x2="{rx0 + cw - 20:.1f}" y2="62" stroke="{t["divider"]}" stroke-width="1"/>')

    # Group A: 524k x 64D f64 L2 Distance Kernel
    parts.append(
        f'  <text x="{rx:.1f}" y="82" class="mono" font-size="9.8" font-weight="700" letter-spacing="0.06em" '
        f'fill="{t["sky"]}">A · 524,288 × 64D f64 L2 DISTANCE KERNEL</text>'
    )
    grp_a = [
        ("Rust Scalar Loop", 8.09, "8.09 ms (1.00×)", t["amber"], False),
        ("x86-64 AVX2 + FMA", 3.46, "3.46 ms (2.34×)", t["violet"], False),
        ("x86-64 AVX-512F 4×", 1.97, "1.97 ms (4.11× · err 3e-14)", t["emerald"], True),
    ]
    bar_x = rx + 132.0
    bar_max = rw - 132.0 - 166.0
    ky = 104.0
    for kname, ms, tag, col, is_win in grp_a:
        parts.append(
            f'  <text x="{rx:.1f}" y="{ky + 3.5:.1f}" class="sans" font-size="10.8" '
            f'font-weight="{"650" if is_win else "450"}" fill="{t["text"] if is_win else t["text_sec"]}">{escape(kname)}</text>'
        )
        parts.append(f'  <rect x="{bar_x:.1f}" y="{ky - 6:.1f}" width="{bar_max:.1f}" height="12" rx="3.5" fill="{t["grid"]}"/>')
        bw_v = (ms / 9.6) * bar_max
        parts.append(f'  <rect x="{bar_x:.1f}" y="{ky - 6:.1f}" width="{bw_v:.1f}" height="12" rx="3.5" fill="{col}"/>')
        parts.append(
            f'  <text x="{rx + rw:.1f}" y="{ky + 3.5:.1f}" text-anchor="end" class="mono" font-size="9.6" '
            f'font-weight="{"700" if is_win else "500"}" fill="{col if is_win else t["text_sec"]}">{escape(tag)}</text>'
        )
        ky += 28.0

    parts.append(
        f'  <line x1="{rx:.1f}" y1="{ky + 2:.1f}" x2="{rx0 + cw - 20:.1f}" y2="{ky + 2:.1f}" '
        f'stroke="{t["divider"]}" stroke-width="1" stroke-dasharray="4 4"/>'
    )

    # Group B: K=1,024 Policy Rollout
    ky += 24.0
    parts.append(
        f'  <text x="{rx:.1f}" y="{ky:.1f}" class="mono" font-size="9.8" font-weight="700" letter-spacing="0.06em" '
        f'fill="{t["violet"]}">B · K=1,024 CRN POLICY MONTE CARLO ROLLOUT</text>'
    )
    grp_b = [
        ("PRISM-LISP Tree-Walk", 9.53, "9.53 ms (2.67× slower)", t["coral"], False),
        ("Rust Scalar Fallback", 4.34, "4.34 ms (1.22×)", t["sky"], False),
        ("PRISM-LISP Bytecode VM", 4.00, "4.00 ms (2.38× vs tree)", t["amber"], False),
        ("Fortran 2018 SIMD", 3.57, "3.57 ms (#1 · err 0.00e0)", t["emerald"], True),
    ]
    ky += 22.0
    for kname, ms, tag, col, is_win in grp_b:
        parts.append(
            f'  <text x="{rx:.1f}" y="{ky + 3.5:.1f}" class="sans" font-size="10.8" '
            f'font-weight="{"650" if is_win else "450"}" fill="{t["text"] if is_win else t["text_sec"]}">{escape(kname)}</text>'
        )
        parts.append(f'  <rect x="{bar_x:.1f}" y="{ky - 6:.1f}" width="{bar_max:.1f}" height="12" rx="3.5" fill="{t["grid"]}"/>')
        bw_v = (ms / 9.6) * bar_max
        parts.append(f'  <rect x="{bar_x:.1f}" y="{ky - 6:.1f}" width="{bw_v:.1f}" height="12" rx="3.5" fill="{col}"/>')
        parts.append(
            f'  <text x="{rx + rw:.1f}" y="{ky + 3.5:.1f}" text-anchor="end" class="mono" font-size="9.6" '
            f'font-weight="{"700" if is_win else "500"}" fill="{col if is_win else t["text_sec"]}">{escape(tag)}</text>'
        )
        ky += 28.0

    # Bottom verification footer inside right card
    parts.append(
        f'  <rect x="{rx:.1f}" y="346" width="{rw:.1f}" height="24" rx="6" fill="{t["card_bg_alt"]}" stroke="{t["card_border"]}" stroke-width="1"/>'
    )
    parts.append(
        f'  <text x="{rx + rw/2:.1f}" y="361.5" text-anchor="middle" class="mono" font-size="9.5" fill="{t["text_sec"]}">'
        f"gfortran -O3 -Werror=0 · Dual-ABI ASM · Bit-Exact FNV-1a: 2b9805df65cb5755</text>"
    )

    return svg_wrap(w, h, "\n".join(parts))


def render_research_critic(t: dict) -> str:
    w, h = 960, 356
    gap = 14
    cw = (w - gap) / 2.0

    parts = [
        f'  <rect x="0.5" y="0.5" width="{cw - 1:.1f}" height="{h - 1}" rx="12" '
        f'fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>',
        f'  <rect x="{cw + gap + 0.5:.1f}" y="0.5" width="{cw - 1:.1f}" height="{h - 1}" rx="12" '
        f'fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>',
    ]

    # === Left Card: Controlled Scientific Findings & Parity ===
    lx = 20.0
    lw = cw - 40.0
    parts.append(
        f'  <text x="{lx}" y="30" class="sans" font-size="13.5" font-weight="650" fill="{t["text"]}">'
        f"Controlled Research Findings &amp; Parity</text>"
    )
    parts.append(
        f'  <text x="{lx}" y="48" class="sans" font-size="11" fill="{t["text_muted"]}">'
        f"Pre-registered synthetic labs · negative results reported transparently</text>"
    )
    parts.append(f'  <line x1="{lx}" y1="62" x2="{cw - 20:.1f}" y2="62" stroke="{t["divider"]}" stroke-width="1"/>')

    findings = [
        (
            "2-Channel Independent Triangulation",
            "Single Ch: 0.6201",
            "2-Ch Agree: 0.9462",
            "+32.6 pp",
            0.6201,
            0.9462,
            t["emerald"],
            "Cross-channel corr = -0.0102 (measured independent; recall cost reported)",
        ),
        (
            "Axiom Layer vs Bare RAG Input Tokens",
            "Bare RAG: 100%",
            "Axiom Layer: ~39%",
            "-61% tok",
            1.00,
            0.39,
            t["sky"],
            "Structural token saving at non-decreasing quality; learned alias N* = ∞",
        ),
        (
            "Cross-Domain Galaxy BH-FDR Gate",
            "Top-Decile: 6.75",
            "BH-FDR Gate: 0.00",
            "0 false",
            0.96,
            0.03,
            t["violet"],
            "Absolute significance + FDR kills false cross-domain links (Rewire = 4.75)",
        ),
    ]

    fy = 86.0
    for title, old_l, new_l, badge, f_old, f_new, col, note in findings:
        parts.append(
            f'  <text x="{lx}" y="{fy}" class="sans" font-size="11.2" font-weight="600" fill="{t["text"]}">{escape(title)}</text>'
        )
        bw = 66
        bx = lx + lw - bw
        parts.append(f'  <rect x="{bx:.1f}" y="{fy - 11}" width="{bw}" height="16" rx="4" fill="{t["emerald_soft"]}"/>')
        parts.append(
            f'  <text x="{bx + bw/2:.1f}" y="{fy + 0.5}" text-anchor="middle" class="mono" '
            f'font-size="9.8" font-weight="700" fill="{t["emerald"]}">{escape(badge)}</text>'
        )
        bar_len = lw - 142
        parts.append(f'  <rect x="{lx}" y="{fy + 7}" width="{bar_len:.1f}" height="5" rx="2.5" fill="{t["grid"]}"/>')
        parts.append(f'  <rect x="{lx}" y="{fy + 7}" width="{max(bar_len * f_old, 6):.1f}" height="5" rx="2.5" fill="{t["slate_bar"]}"/>')
        parts.append(
            f'  <text x="{lx + lw:.1f}" y="{fy + 12.5}" text-anchor="end" class="mono" font-size="9.4" '
            f'fill="{t["text_muted"]}">{escape(old_l)}</text>'
        )
        parts.append(f'  <rect x="{lx}" y="{fy + 16}" width="{bar_len:.1f}" height="6" rx="3" fill="{t["grid"]}"/>')
        parts.append(f'  <rect x="{lx}" y="{fy + 16}" width="{max(bar_len * f_new, 6):.1f}" height="6" rx="3" fill="{col}"/>')
        parts.append(
            f'  <text x="{lx + lw:.1f}" y="{fy + 22.5}" text-anchor="end" class="mono" font-size="9.6" '
            f'font-weight="650" fill="{t["text"]}">{escape(new_l)}</text>'
        )
        parts.append(
            f'  <text x="{lx}" y="{fy + 38}" class="sans" font-size="9.8" fill="{t["text_muted"]}">{escape(note)}</text>'
        )
        fy += 68.0

    # Parity proof strip at bottom of left card
    parts.append(
        f'  <rect x="{lx}" y="294" width="{lw:.1f}" height="46" rx="8" fill="{t["card_bg_alt"]}" stroke="{t["card_border"]}" stroke-width="1"/>'
    )
    parts.append(
        f'  <text x="{lx + 14}" y="313" class="sans" font-size="9.8" font-weight="600" letter-spacing="0.06em" '
        f'fill="{t["text_muted"]}">SCIENTIFIC PARITY (PYTHON v1 ≡ HYPERION v2.5)</text>'
    )
    parts.append(
        f'  <text x="{lx + 14}" y="330" class="mono" font-size="9.2" fill="{t["text"]}">'
        f"Oracle AUC 1.000 · Time Null 0.4938 · Cross Old 6.75 vs 7.00 (11/12)</text>"
    )

    # === Right Card: 5-Round Recursive Critic Hardening ===
    rx0 = cw + gap
    rx = rx0 + 20.0
    rw = cw - 40.0
    parts.append(
        f'  <text x="{rx:.1f}" y="30" class="sans" font-size="13.5" font-weight="650" fill="{t["text"]}">'
        f"5-Round Recursive Critic Hardening</text>"
    )
    parts.append(
        f'  <text x="{rx:.1f}" y="48" class="sans" font-size="11" fill="{t["text_muted"]}">'
        f"Real defects caught &amp; fixed across v2.0 → v2.5 (zero greenwashing)</text>"
    )

    pill_x = rx0 + cw - 122
    parts.append(f'  <rect x="{pill_x:.1f}" y="16" width="102" height="22" rx="11" fill="{t["emerald_soft"]}"/>')
    parts.append(
        f'  <text x="{pill_x + 51:.1f}" y="31" text-anchor="middle" class="mono" font-size="10.5" '
        f'font-weight="700" fill="{t["emerald"]}">10.0 · UX 9.7</text>'
    )

    c_series = [
        ("C1 Parity", [10.0, 7.0, 10.0, 7.0, 10.0], t["emerald"], ""),
        ("C4 SIMD/MT", [9.0, 9.4, 7.7, 10.0, 10.0], t["amber"], ""),
        ("C5 Visual UX", [4.2, 9.3, 9.7, 9.7, 9.7], t["violet"], ""),
        ("C2/C3 ABI", [10.0, 10.0, 10.0, 10.0, 10.0], t["sky"], "4 3"),
    ]
    llx = rx
    for sname, _, scol, dash in c_series:
        da = f' stroke-dasharray="{dash}"' if dash else ""
        parts.append(f'  <line x1="{llx:.1f}" y1="68" x2="{llx + 12:.1f}" y2="68" stroke="{scol}" stroke-width="2.3"{da}/>')
        parts.append(f'  <text x="{llx + 16:.1f}" y="71.5" class="sans" font-size="10" fill="{t["text_sec"]}">{sname}</text>')
        llx += 16 + len(sname) * 5.8 + 13

    px0 = rx0 + 44.0
    px1 = w - 46.0
    py0 = 92.0
    py1 = 266.0

    def map_x(i: int) -> float:
        return px0 + (i / 4.0) * (px1 - px0)

    def map_y(v: float) -> float:
        return py1 - ((v - 3.5) / (10.5 - 3.5)) * (py1 - py0)

    for yv in [4, 6, 8, 10]:
        yy = map_y(yv)
        parts.append(f'  <line x1="{px0:.1f}" y1="{yy:.1f}" x2="{px1:.1f}" y2="{yy:.1f}" stroke="{t["grid"]}" stroke-width="1"/>')
        parts.append(f'  <text x="{px0 - 8:.1f}" y="{yy + 3.5:.1f}" text-anchor="end" class="mono" font-size="9.8" fill="{t["text_muted"]}">{yv}</text>')

    rounds = [("v2.0", "Base"), ("v2.1", "SHA+UI"), ("v2.2", "Hard"), ("v2.3", "SIMD"), ("v2.5", "Cert")]
    for i, (rv, rt) in enumerate(rounds):
        xx = map_x(i)
        parts.append(f'  <text x="{xx:.1f}" y="{py1 + 17:.1f}" text-anchor="middle" class="mono" font-size="10.2" font-weight="600" fill="{t["text"]}">{rv}</text>')
        parts.append(f'  <text x="{xx:.1f}" y="{py1 + 30:.1f}" text-anchor="middle" class="sans" font-size="9.2" fill="{t["text_muted"]}">{rt}</text>')

    # Draw C2/C3 first, then C5, C4, C1
    for sname, vals, scol, dash in [c_series[3], c_series[2], c_series[1], c_series[0]]:
        pts = " ".join(f"{map_x(i):.1f},{map_y(v):.1f}" for i, v in enumerate(vals))
        da = f' stroke-dasharray="{dash}"' if dash else ""
        parts.append(f'  <polyline fill="none" stroke="{scol}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"{da} points="{pts}"/>')
        for i, v in enumerate(vals):
            parts.append(f'  <circle cx="{map_x(i):.1f}" cy="{map_y(v):.1f}" r="3.6" fill="{t["card_bg"]}" stroke="{scol}" stroke-width="2.1"/>')

    # Non-overlapping end-labels & defect dip callouts
    parts.append(f'  <text x="{map_x(0) + 8:.1f}" y="{map_y(4.2) + 3:.1f}" class="mono" font-size="9.5" fill="{t["violet"]}">4.2 egui layout</text>')
    parts.append(f'  <text x="{map_x(1):.1f}" y="{map_y(7.0) + 15:.1f}" text-anchor="middle" class="mono" font-size="9.2" fill="{t["emerald"]}">SHA-NI fix</text>')
    parts.append(f'  <text x="{map_x(3):.1f}" y="{map_y(7.0) + 15:.1f}" text-anchor="middle" class="mono" font-size="9.2" fill="{t["emerald"]}">1-ULP F90 fix</text>')
    parts.append(f'  <text x="{map_x(4) + 7:.1f}" y="{map_y(10.0) + 2:.1f}" class="mono" font-size="10" font-weight="700" fill="{t["emerald"]}">10.0</text>')
    parts.append(f'  <text x="{map_x(4) + 7:.1f}" y="{map_y(9.7) + 12:.1f}" class="mono" font-size="10" font-weight="600" fill="{t["violet"]}">9.7</text>')

    # Certified invariants strip
    parts.append(
        f'  <rect x="{rx:.1f}" y="314" width="{rw:.1f}" height="26" rx="6" fill="{t["card_bg_alt"]}" stroke="{t["card_border"]}" stroke-width="1"/>'
    )
    parts.append(
        f'  <text x="{rx + rw/2:.1f}" y="330.5" text-anchor="middle" class="mono" font-size="9.5" fill="{t["text_sec"]}">'
        f"Honesty 5/5 · ABI Fuzz 13/13 · Lisp Sandbox 8/8 · Rust/F90 0 warnings</text>"
    )

    return svg_wrap(w, h, "\n".join(parts))


def render_leverage_arch(t: dict) -> str:
    w, h = 960, 336
    gap = 14
    cw = (w - gap) / 2.0

    parts = [
        f'  <rect x="0.5" y="0.5" width="{cw - 1:.1f}" height="{h - 1}" rx="12" '
        f'fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>',
        f'  <rect x="{cw + gap + 0.5:.1f}" y="0.5" width="{cw - 1:.1f}" height="{h - 1}" rx="12" '
        f'fill="{t["card_bg"]}" stroke="{t["card_border"]}" stroke-width="1"/>',
    ]

    # === Left Card: 4-Language Leverage Matrix ===
    lx = 20.0
    lw = cw - 40.0
    parts.append(
        f'  <text x="{lx}" y="30" class="sans" font-size="13.5" font-weight="650" fill="{t["text"]}">'
        f"4-Language Polyglot Leverage Matrix</text>"
    )
    parts.append(
        f'  <text x="{lx}" y="48" class="sans" font-size="11" fill="{t["text_muted"]}">'
        f"Every language earns its place empirically (★ best · ! vzeroupper trap)</text>"
    )
    parts.append(f'  <line x1="{lx}" y1="62" x2="{cw - 20:.1f}" y2="62" stroke="{t["divider"]}" stroke-width="1"/>')

    cols = ["Rust", "x86 ASM", "LISP VM", "Fortran"]
    matrix = [
        ("Native GUI", [9.8, 1.0, 4.5, 0.5], 0, -1),
        ("64D SIMD", [5.2, 9.9, 1.5, 8.2], 1, -1),
        ("Tiny d&lt;8", [9.5, 3.2, 4.0, 5.5], 0, 1),
        ("SHA-256", [6.0, 9.6, 1.0, 2.0], 1, -1),
        ("Policy K=1k", [8.2, 7.5, 8.8, 9.8], 3, -1),
        ("NL / Macros", [6.5, 0.5, 9.9, 1.0], 2, -1),
        ("Safety Gate", [9.4, 3.5, 9.6, 7.0], 2, -1),
    ]
    gx0 = lx + 82.0
    gw = lw - 82.0
    cg = 5.0
    cell_w = (gw - cg * 3) / 4.0
    cell_h = 26.0
    gy0 = 88.0

    for c_i, cname in enumerate(cols):
        cx = gx0 + c_i * (cell_w + cg) + cell_w / 2.0
        parts.append(f'  <text x="{cx:.1f}" y="79" text-anchor="middle" class="mono" font-size="10" font-weight="650" fill="{t["text_sec"]}">{cname}</text>')

    for r_i, (rname, vals, win_i, trap_i) in enumerate(matrix):
        cy = gy0 + r_i * (cell_h + 5.0)
        parts.append(f'  <text x="{gx0 - 10:.1f}" y="{cy + 16.5:.1f}" text-anchor="end" class="sans" font-size="10.5" fill="{t["text_sec"]}">{rname}</text>')
        for c_i, val in enumerate(vals):
            cx = gx0 + c_i * (cell_w + cg)
            frac = val / 10.0
            fill_c = t["coral_soft"] if c_i == trap_i else lerp_rgb(t["heat_lo"], t["heat_hi"], frac)
            txt_c = t["coral"] if c_i == trap_i else t["heat_txt"]
            suffix = " ★" if c_i == win_i else (" !" if c_i == trap_i else "")
            wt = "700" if (c_i == win_i or c_i == trap_i) else "500"
            parts.append(f'  <rect x="{cx:.1f}" y="{cy:.1f}" width="{cell_w:.1f}" height="{cell_h:.1f}" rx="5" fill="{fill_c}"/>')
            parts.append(
                f'  <text x="{cx + cell_w/2:.1f}" y="{cy + 16.5:.1f}" text-anchor="middle" class="mono" '
                f'font-size="10.2" font-weight="{wt}" fill="{txt_c}">{val:.1f}{suffix}</text>'
            )

    parts.append(
        f'  <text x="{lx + lw/2:.1f}" y="321" text-anchor="middle" class="sans" font-size="9.8" fill="{t["text_muted"]}">'
        f"ASM dispatch automatically guards d ≥ 8 to bypass AVX-512 vzeroupper overhead</text>"
    )

    # === Right Card: UI = f(spec) Semantic Refraction Architecture ===
    rx0 = cw + gap
    rx = rx0 + 20.0
    rw = cw - 40.0
    parts.append(
        f'  <text x="{rx:.1f}" y="30" class="sans" font-size="13.5" font-weight="650" fill="{t["text"]}">'
        f"Semantic Refraction Architecture</text>"
    )
    parts.append(
        f'  <text x="{rx:.1f}" y="48" class="sans" font-size="11" fill="{t["text_muted"]}">'
        f"One declarative spec refracts into a full domain cockpit: UI = f(spec)</text>"
    )
    parts.append(f'  <line x1="{rx:.1f}" y1="62" x2="{rx0 + cw - 20:.1f}" y2="62" stroke="{t["divider"]}" stroke-width="1"/>')

    # Tier 1: Declarative Specs (3 domain pills)
    parts.append(
        f'  <rect x="{rx:.1f}" y="76" width="{rw:.1f}" height="60" rx="8" fill="{t["card_bg_alt"]}" stroke="{t["card_border"]}" stroke-width="1"/>'
    )
    parts.append(
        f'  <text x="{rx + 12:.1f}" y="94" class="mono" font-size="9.2" font-weight="700" letter-spacing="0.06em" '
        f'fill="{t["text_muted"]}">1 · DECLARATIVE SEMANTIC SPECS (ZERO ENGINE CODE CHANGE)</text>'
    )
    specs = [
        ("infra_monitoring.json", "Sapphire", t["sky"], t["sky_soft"]),
        ("library_catalog.json", "Amber", t["amber"], t["amber_soft"]),
        ("energy_grid.lisp", "Emerald", t["emerald"], t["emerald_soft"]),
    ]
    sw_box = (rw - 24 - 16) / 3.0
    for si, (sname, theme_l, col, soft) in enumerate(specs):
        sx = rx + 12 + si * (sw_box + 8)
        parts.append(f'  <rect x="{sx:.1f}" y="102" width="{sw_box:.1f}" height="24" rx="5" fill="{soft}" stroke="{col}" stroke-width="0.9"/>')
        parts.append(f'  <text x="{sx + sw_box/2:.1f}" y="117.5" text-anchor="middle" class="mono" font-size="8.7" font-weight="650" fill="{col}">{escape(sname)}</text>')

    # Down arrow 1
    mid_x = rx + rw / 2.0
    parts.append(f'  <line x1="{mid_x:.1f}" y1="138" x2="{mid_x:.1f}" y2="152" stroke="{t["text_muted"]}" stroke-width="1.5"/>')
    parts.append(f'  <polygon points="{mid_x - 4:.1f},149 {mid_x:.1f},155 {mid_x + 4:.1f},149" fill="{t["text_muted"]}"/>')

    # Tier 2: 4-Language Native Engine
    parts.append(
        f'  <rect x="{rx:.1f}" y="157" width="{rw:.1f}" height="68" rx="8" fill="{t["emerald_soft"]}" stroke="{t["emerald"]}" stroke-width="1.5"/>'
    )
    parts.append(
        f'  <text x="{rx + 12:.1f}" y="175" class="mono" font-size="9.2" font-weight="700" letter-spacing="0.06em" '
        f'fill="{t["emerald"]}">2 · PRISM-HYPERION RUNTIME (~6.3 MB SINGLE BINARY)</text>'
    )
    parts.append(
        f'  <text x="{rx + 12:.1f}" y="195" class="sans" font-size="10.8" font-weight="600" fill="{t["text"]}">'
        f"Rust eframe/egui  ·  x86-64 AVX-512/SHA-NI  ·  PRISM-LISP VM  ·  Fortran 2018</text>"
    )
    parts.append(
        f'  <text x="{rx + 12:.1f}" y="213" class="sans" font-size="10" fill="{t["text_sec"]}">'
        f"Widget resolver · Theme refraction · Sandboxed macros · Pure-Rust auto fallback</text>"
    )

    # Down arrow 2
    parts.append(f'  <line x1="{mid_x:.1f}" y1="227" x2="{mid_x:.1f}" y2="241" stroke="{t["text_muted"]}" stroke-width="1.5"/>')
    parts.append(f'  <polygon points="{mid_x - 4:.1f},238 {mid_x:.1f},244 {mid_x + 4:.1f},238" fill="{t["text_muted"]}"/>')

    # Tier 3: 7 Integrated Workspaces + Web Stack
    parts.append(
        f'  <rect x="{rx:.1f}" y="246" width="{rw:.1f}" height="74" rx="8" fill="{t["card_bg_alt"]}" stroke="{t["card_border"]}" stroke-width="1"/>'
    )
    parts.append(
        f'  <text x="{rx + 12:.1f}" y="264" class="mono" font-size="9.2" font-weight="700" letter-spacing="0.06em" '
        f'fill="{t["violet"]}">3 · 7 INTEGRATED WORKSPACES + WEB PARITY</text>'
    )
    parts.append(
        f'  <text x="{rx + 12:.1f}" y="284" class="mono" font-size="8.8" fill="{t["text"]}">'
        f"Cockpit · Ontology · Policy · Nexus FDR · Axiom-Gain · Datagen · 5-Critic QA</text>"
    )
    parts.append(
        f'  <text x="{rx + 12:.1f}" y="305" class="sans" font-size="9.6" fill="{t["text_sec"]}">'
        f"Original FastAPI + React/Vite web stack (29 backend + 8 frontend tests) preserved</text>"
    )

    return svg_wrap(w, h, "\n".join(parts))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for mode, theme in THEMES.items():
        outputs = {
            f"kpi-strip-{mode}.svg": render_kpi_strip(theme),
            f"polyglot-perf-{mode}.svg": render_polyglot_perf(theme),
            f"research-critic-{mode}.svg": render_research_critic(theme),
            f"leverage-arch-{mode}.svg": render_leverage_arch(theme),
        }
        for name, content in outputs.items():
            path = OUT_DIR / name
            path.write_text(content, encoding="utf-8", newline="\n")
            print(f"Wrote {path.relative_to(ROOT)} ({len(content):,} B)")


if __name__ == "__main__":
    main()
