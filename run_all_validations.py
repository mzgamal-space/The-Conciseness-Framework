# -*- coding: utf-8 -*-
"""
run_all_validations.py — Master One-Command Mathematical Validation &
Publication Figure Generator for The Conciseness Framework (Pillars 1–8).

Executes:
  1. Generates root architectural DAG schematic (`figures/fig0_framework_architecture_dag.png/.svg`).
  2. Executes standalone proof & numerical verification scripts for Pillars 1–8 and Consilience Standard:
     - 01_Foundation_of_Knowledge/validate_pillar1_foundation.py
     - 02_Finite_Infinity_Framework/validate_pillar2_finite_infinity.py
     - 03_Actualization_Theory/validate_pillar3_actualization.py
     - 04_Computational_Knowledge_Theory/validate_pillar4_ckt.py
     - 05_Consciousness_Prime_Reductions/validate_pillar5_consciousness.py
     - 06_First_Quanta_Theory/validate_pillar6_cosmos.py
     - 07_Prime_Base_Intelligence/validate_pillar7_pbi.py
     - 08_Pillars_of_the_Economy/validate_pillar8_economy.py
     - 00_Consilience_Standard/validate_consilience_standard.py
"""

import subprocess
import sys
import time
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

NAVY = "#0A1C3F"
TEAL = "#1B7F79"
BLUE = "#1E40AF"
AMBER = "#B45309"
VIOLET = "#6D28D9"
SLATE = "#475569"
MUTED_BG = "#F1F5F9"


def generate_architecture_diagram():
    """Render publication-grade Diamond DAG schematic for The Conciseness Framework (Pillars 1–8)."""
    plt.rcParams.update({
        "font.family": "DejaVu Serif",
        "figure.facecolor": "white",
        "savefig.dpi": 300,
    })

    fig, ax = plt.subplots(figsize=(12.4, 10.4))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 12.8)
    ax.axis("off")

    ax.text(
        5.0, 12.42,
        "THE CONCISENESS FRAMEWORK — DEDUCTIVELY CLOSED DIAMOND DAG (PILLARS 1–8)",
        ha="center", va="center", fontsize=12.0, fontweight="bold", color=NAVY,
    )
    ax.text(
        5.0, 12.05,
        "Strict Directed Acyclic Hierarchy · Zero Forward or Lateral Leakage (P5 || P6) · Five-Prime Basis · Consilience (Phi_comp v1.4)",
        ha="center", va="center", fontsize=8.5, style="italic", color=SLATE,
    )

    core_nodes = [
        {
            "y": 10.55, "h": 1.08, "fc": "#EEF2FF", "ec": NAVY,
            "title": "PILLAR 1 — The Foundation of Knowledge Theory (v2.10)",
            "body": (
                "Immutable Ontological & Epistemological Root: Performative Understanding (Phi), Nothingness Impossibility,\n"
                "Event vs. Non-Event Exemption (Box E_A), Five Conceptual Primes P_C = {O, K, P, J, M}, Mercy–Time Bridge, Triad of Balance"
            ),
        },
        {
            "y": 9.00, "h": 1.08, "fc": "#ECFDF5", "ec": TEAL,
            "title": "PILLAR 2 — The Finite Infinity Framework (v2.0)",
            "body": (
                "1+3 Domain Architecture (Dom_R vs. Dom_P, Dom_M, Dom_C), Non-Compensatory Compliance P_hat_D(R),\n"
                "Operational Floor (delta_act, dt_min > 0), Ontological Curvature (B_cost, ||dX||_crit), Beginning Finitude & 8 Paradoxes"
            ),
        },
        {
            "y": 7.45, "h": 1.08, "fc": "#EFF6FF", "ec": BLUE,
            "title": "PILLAR 3 — The Actualization Theory (v6.0)",
            "body": (
                "Universal Dynamical Selection Engine: Banach Contraction T_M (k_D), Atomic Lattice B_fin, 5D Prime Orthant H_P^+,\n"
                "Domain Drift Hessian D_uv^(D), Dual Bifurcation, Stationary Drift W_caus, Fractal Transfer (R_l, phi), Simplex w* & Saturation v_inf"
            ),
        },
        {
            "y": 5.90, "h": 1.08, "fc": "#F0FDFA", "ec": "#0F766E",
            "title": "PILLAR 4 — The Computational Knowledge Theory (v4.0)",
            "body": (
                "Information-Complexity & Unsimulable Reality: Log-Barrier v_i = -ln P_i, Mean-Normalized C_inf (Prop 1.1),\n"
                "Debreu–Aczel Uniqueness, Contractive CAKI = 1 - k_eff < 1, Landauer P_wisdom [bits/s], Dual Unsimulability & Ascending Helix"
            ),
        },
    ]

    for idx, nd in enumerate(core_nodes):
        box = FancyBboxPatch(
            (0.65, nd["y"]), 8.70, nd["h"],
            boxstyle="round,pad=0.06,rounding_size=0.14",
            facecolor=nd["fc"], edgecolor=nd["ec"], linewidth=1.8,
        )
        ax.add_patch(box)
        ax.text(
            5.0, nd["y"] + nd["h"] * 0.72, nd["title"],
            ha="center", va="center", fontsize=9.6, fontweight="bold", color=NAVY,
        )
        ax.text(
            5.0, nd["y"] + nd["h"] * 0.30, nd["body"],
            ha="center", va="center", fontsize=7.9, color="#1E293B", linespacing=1.32,
        )
        if idx < len(core_nodes) - 1:
            y_top = nd["y"]
            y_bot = core_nodes[idx + 1]["y"] + core_nodes[idx + 1]["h"] + 0.06
            ax.annotate(
                "", xy=(5.0, y_bot), xytext=(5.0, y_top - 0.04),
                arrowprops=dict(arrowstyle="-|>,head_width=0.28,head_length=0.4", color=NAVY, lw=1.8),
            )

    # Parallel independent domain branches below Pillar 4: P5 (Cognition) || P6 (Cosmos)
    parallel_nodes = [
        {
            "x": 0.45, "y": 3.70, "w": 4.30, "h": 1.55, "fc": "#FEF3C7", "ec": AMBER,
            "title": "PILLAR 5 — Cognition Domain (v4.1)",
            "sub": "Consciousness Operations as Prime Reductions",
            "body": (
                "Qualia Psi_Q, Emergence of Intelligence,\n"
                "11 Question Operators Q_omega (alpha_omega),\n"
                "Complete Understanding Phi_comp, E_hat, DPDE,\n"
                "W_caus Traps, CoEx (W_e>=W_p) & Thm 8.1"
            ),
        },
        {
            "x": 5.25, "y": 3.70, "w": 4.30, "h": 1.55, "fc": "#F3E8FF", "ec": VIOLET,
            "title": "PILLAR 6 — Cosmos Domain (v2.0)",
            "sub": "The First Quanta Theory",
            "body": (
                "Physical Grammar & Causal Quantum Q_c,\n"
                "CAKI alpha (137.10/137.75) & Chalker–Coddington QHE,\n"
                "Poisson Space Boundary, Co-Stability GR (PPN=1),\n"
                "TPQ & w0=-0.83, Landauer 347.90 K, Zero-Obs QM"
            ),
        },
    ]

    for pnd in parallel_nodes:
        cx = pnd["x"] + pnd["w"] * 0.5
        box = FancyBboxPatch(
            (pnd["x"], pnd["y"]), pnd["w"], pnd["h"],
            boxstyle="round,pad=0.06,rounding_size=0.14",
            facecolor=pnd["fc"], edgecolor=pnd["ec"], linewidth=1.8,
        )
        ax.add_patch(box)
        ax.text(cx, pnd["y"] + pnd["h"] * 0.84, pnd["title"], ha="center", va="center", fontsize=9.1, fontweight="bold", color=NAVY)
        ax.text(cx, pnd["y"] + pnd["h"] * 0.67, pnd["sub"], ha="center", va="center", fontsize=8.0, style="italic", color=SLATE)
        ax.text(cx, pnd["y"] + pnd["h"] * 0.30, pnd["body"], ha="center", va="center", fontsize=7.5, color="#1E293B", linespacing=1.28)
        ax.annotate(
            "", xy=(cx, pnd["y"] + pnd["h"] + 0.06), xytext=(5.0, 5.86),
            arrowprops=dict(arrowstyle="-|>,head_width=0.25,head_length=0.38", color=NAVY, lw=1.7),
        )

    ax.text(
        5.0, 4.47, "ZERO\nLATERAL\nIMPORT",
        ha="center", va="center", fontsize=6.4, fontweight="bold", color="#991B1B",
        bbox=dict(boxstyle="round,pad=0.2", facecolor="#FEF2F2", edgecolor="#FCA5A5", lw=0.9),
    )

    # Pillar 7 — Prime-Base Intelligence (v1.20)
    p7_box = FancyBboxPatch(
        (1.15, 1.90), 7.70, 1.08,
        boxstyle="round,pad=0.06,rounding_size=0.14",
        facecolor="#CCFBF1", edgecolor=TEAL, linewidth=1.9, linestyle="-",
    )
    ax.add_patch(p7_box)
    ax.text(
        5.0, 2.45,
        "PILLAR 7 — AI & Agency Domain (v1.20): Prime-Base Intelligence (PBI)\n"
        "Log-Barrier Prop 1.1 | ClusteredLMHeadQCA + FDSA -> Actualizer | ConsilienceStandard & L4->L3\n"
        "L0-L3 + P-19/P-20/Thm D | PGSA & Hard Sovereignty (E_hat vs E_breve) | T4 GPU + Qwen2.5",
        ha="center", va="center", fontsize=7.6, color=NAVY, linespacing=1.32, fontweight="bold",
    )
    for cx in (2.60, 7.40):
        ax.annotate(
            "", xy=(5.0 + (cx - 5.0) * 0.45, 3.04), xytext=(cx, 3.64),
            arrowprops=dict(arrowstyle="-|>,head_width=0.25,head_length=0.38", color=NAVY, lw=1.7, ls="-"),
        )

    # Terminal Civilizational Apex: Pillar 8 — The Pillars of the Economy (v1.0)
    p8_box = FancyBboxPatch(
        (0.75, 0.25), 8.50, 1.08,
        boxstyle="round,pad=0.06,rounding_size=0.14",
        facecolor="#FFF7ED", edgecolor="#C2410C", linewidth=2.0, linestyle="-",
    )
    ax.add_patch(p8_box)
    ax.text(
        5.0, 0.80,
        "PILLAR 8 — Civilizational Apex (v1.0): The Pillars of the Economy (Tests 1–10 · P1–P5 Core + P7–P8 Coupling)\n"
        "Capitalist Coexistence O(N), 3 Cycles & Minsky, 5-Basket KKT, DWL & Z_circ Zakat, Finitude R_max vs Monopoly\n"
        "Self-Sufficiency Trade, Anti-Clandestine CHH, 5-Step Negotiation SPE, SIR Deconstruction & 8x11 Closure",
        ha="center", va="center", fontsize=7.5, color=NAVY, linespacing=1.32, fontweight="bold",
    )
    ax.annotate(
        "", xy=(5.0, 1.39), xytext=(5.0, 1.84),
        arrowprops=dict(arrowstyle="-|>,head_width=0.28,head_length=0.40", color="#C2410C", lw=1.9),
    )

    fig.tight_layout()
    for ext in ("png", "svg"):
        fig.savefig(FIG_DIR / f"fig0_framework_architecture_dag.{ext}", bbox_inches="tight")
    plt.close(fig)
    print(f"[PASS] Architectural DAG generated -> {FIG_DIR / 'fig0_framework_architecture_dag.png'}")


def main():
    t0 = time.perf_counter()
    print("================================================================================")
    print("  THE CONCISENESS FRAMEWORK — FULL MATHEMATICAL VALIDATION SUITE (PILLARS 1–8)  ")
    print("================================================================================\n")

    generate_architecture_diagram()
    print()

    scripts = [
        ROOT / "01_Foundation_of_Knowledge" / "validate_pillar1_foundation.py",
        ROOT / "02_Finite_Infinity_Framework" / "validate_pillar2_finite_infinity.py",
        ROOT / "03_Actualization_Theory" / "validate_pillar3_actualization.py",
        ROOT / "04_Computational_Knowledge_Theory" / "validate_pillar4_ckt.py",
        ROOT / "05_Consciousness_Prime_Reductions" / "validate_pillar5_consciousness.py",
        ROOT / "06_First_Quanta_Theory" / "validate_pillar6_cosmos.py",
        ROOT / "07_Prime_Base_Intelligence" / "validate_pillar7_pbi.py",
        ROOT / "08_Pillars_of_the_Economy" / "validate_pillar8_economy.py",
        ROOT / "00_Consilience_Standard" / "validate_consilience_standard.py",
    ]

    for script in scripts:
        if not script.exists():
            raise FileNotFoundError(f"Missing validation script: {script}")
        res = subprocess.run([sys.executable, str(script)], text=True)
        if res.returncode != 0:
            raise RuntimeError(f"Validation script failed with exit code {res.returncode}: {script}")
        print()

    elapsed = time.perf_counter() - t0
    print("================================================================================")
    print(f"  ALL PILLARS (1–8) MATHEMATICAL PROOFS & FIGURES VERIFIED IN {elapsed:.2f}s  ")
    print("================================================================================")


if __name__ == "__main__":
    main()
