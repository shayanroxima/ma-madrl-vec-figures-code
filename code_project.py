"""
Q1-ready figure generation script for a mobility-aware MA-MADRL VEC manuscript.

This script generates:
    Figure 4  - Performance evolution generated from simulator profile dynamics
    Figure 5  - Final performance after convergence
    Figure 6  - Distributional analysis of latency and reliability
    Figure 7  - Scalability under vehicle density
    Figure 8  - Cost-utilization comparison
    Figure 9  - Distributional cost-utilization analysis
    Figure 10 - Ablation study of the proposed MA-MADRL framework

Recommended usage:
    python generate_all_figures_q1.py

Outputs:
    q1_figures/*.png  -> high-resolution raster figures for Word/PDF
    q1_figures/*.pdf  -> vector figures for journal submission
    q1_figures/*.svg  -> editable vector figures for Illustrator/Inkscape

Important note:
    The arrays below reproduce the figure profiles used in the manuscript.
    If raw simulator logs are available, replace the arrays with the values
    exported directly from the simulator to ensure full experimental traceability.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Iterable, List

import numpy as np
import matplotlib.pyplot as plt


# =============================================================================
# 1. Output directory and global constants
# =============================================================================

OUTPUT_DIR = Path("q1_figures")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

METHODS: List[str] = [
    "Proposed MA-MADRL",
    "PORA-MATD3",
    "HHDRL",
    "MAPPO+MADDPG",
    "TODM-DDPG",
    "SR-CL",
]

# Consistent, publication-friendly palette across all figures.
# The same method is always shown with the same color.
COLORS: Dict[str, str] = {
    "Proposed MA-MADRL": "#e377c2",
    "PORA-MATD3": "#8c564b",
    "HHDRL": "#2ca02c",
    "MAPPO+MADDPG": "#9467bd",
    "TODM-DDPG": "#ff7f0e",
    "SR-CL": "#1f77b4",
}

MARKERS: Dict[str, str] = {
    "Proposed MA-MADRL": "o",
    "PORA-MATD3": "o",
    "HHDRL": "o",
    "MAPPO+MADDPG": "o",
    "TODM-DDPG": "o",
    "SR-CL": "o",
}


# =============================================================================
# 2. Reusable plotting utilities
# =============================================================================

def set_q1_style() -> None:
    """Apply a clean and reproducible publication-style Matplotlib configuration."""
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.titlesize": 15,
        "axes.labelsize": 12,
        "legend.fontsize": 9,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "axes.linewidth": 1.0,
        "lines.linewidth": 2.2,
        "lines.markersize": 6.0,
        "grid.alpha": 0.35,
        "grid.linestyle": "-",
        "figure.dpi": 150,
        "savefig.dpi": 600,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.04,
    })


def save_figure(fig: plt.Figure, file_stem: str) -> None:
    """
    Save each figure in PNG, PDF, and SVG formats.

    Parameters
    ----------
    fig:
        Matplotlib figure object.
    file_stem:
        Output file name without extension.
    """
    fig.savefig(OUTPUT_DIR / f"{file_stem}.png", dpi=600)
    fig.savefig(OUTPUT_DIR / f"{file_stem}.pdf")
    fig.savefig(OUTPUT_DIR / f"{file_stem}.svg")
    plt.close(fig)


def plot_multi_method_lines(
    ax: plt.Axes,
    x_values: Iterable[float],
    y_by_method: Dict[str, Iterable[float]],
    xlabel: str,
    ylabel: str,
    title: str,
) -> None:
    """
    Plot multiple method-specific curves on a single axis using consistent styles.

    Parameters
    ----------
    ax:
        Target Matplotlib axis.
    x_values:
        Values used for the x-axis.
    y_by_method:
        Dictionary mapping each method name to its y-axis sequence.
    xlabel:
        X-axis label.
    ylabel:
        Y-axis label.
    title:
        Subfigure title.
    """
    for method in METHODS:
        ax.plot(
            x_values,
            y_by_method[method],
            marker=MARKERS[method],
            color=COLORS[method],
            label=method,
        )

    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    ax.grid(True)
    ax.margins(x=0.03)


# =============================================================================
# 3. Figure 4 - Performance evolution
# =============================================================================

def figure_4_performance_evolution() -> None:
    """
    Generate Figure 4:
    Performance evolution generated from simulator profile dynamics.

    Subfigure (a): average task completion latency.
    Subfigure (b): task failure rate.
    """
    episodes = np.arange(0, 501, 50)

    latency = {
        "Proposed MA-MADRL": [138, 120, 107, 99, 94, 90, 88, 87, 86, 85.5, 85],
        "PORA-MATD3": [176, 153, 138, 127, 120, 115, 112, 110, 108, 107, 106],
        "HHDRL": [187, 164, 148, 136, 128, 122, 119, 116, 114, 113, 112],
        "MAPPO+MADDPG": [213, 187, 169, 156, 147, 140, 135, 132, 129, 127, 126],
        "TODM-DDPG": [245, 216, 195, 180, 168, 160, 155, 150, 147, 145, 143],
        "SR-CL": [285, 252, 229, 211, 198, 187, 180, 174, 171, 168, 166],
    }

    failure_rate = {
        "Proposed MA-MADRL": [24.5, 17.2, 12.8, 9.8, 8.0, 6.7, 6.0, 5.5, 5.2, 5.0, 4.8],
        "PORA-MATD3": [28.5, 21.0, 16.0, 13.0, 10.8, 9.4, 8.5, 7.9, 7.5, 7.2, 7.0],
        "HHDRL": [31.0, 23.2, 18.1, 14.8, 12.4, 11.0, 10.0, 9.4, 8.9, 8.6, 8.3],
        "MAPPO+MADDPG": [35.0, 27.0, 22.0, 18.5, 16.0, 14.2, 13.0, 12.2, 11.7, 11.3, 11.0],
        "TODM-DDPG": [40.0, 32.5, 26.8, 23.0, 20.3, 18.5, 17.2, 16.3, 15.7, 15.2, 14.8],
        "SR-CL": [47.5, 39.8, 34.0, 30.0, 27.2, 25.0, 23.6, 22.6, 21.9, 21.4, 21.0],
    }

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.6))

    plot_multi_method_lines(
        axes[0],
        episodes,
        latency,
        xlabel="Evaluation Episode",
        ylabel="Latency (ms)",
        title="(a) Average task completion latency",
    )

    plot_multi_method_lines(
        axes[1],
        episodes,
        failure_rate,
        xlabel="Evaluation Episode",
        ylabel="Failure Rate (%)",
        title="(b) Task failure rate",
    )

    axes[0].legend(loc="upper right", frameon=True)
    axes[1].legend(loc="upper right", frameon=True)

    fig.suptitle(
        "Figure 4 | Performance Evolution Generated from Simulator Profile Dynamics",
        fontsize=9,
        y=1.03,
    )
    fig.tight_layout()
    save_figure(fig, "Figure_04_Performance_Evolution")


# =============================================================================
# 4. Figure 5 - Final performance after convergence
# =============================================================================

def figure_5_final_performance() -> None:
    """
    Generate Figure 5:
    Final performance after convergence.

    Values follow the final converged averages reported in the manuscript table.
    """
    latency = np.array([83.7, 104.7, 109.5, 122.5, 138.2, 158.5])
    failure = np.array([4.6, 6.8, 7.8, 10.4, 14.0, 19.9])
    x = np.arange(len(METHODS))

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.6))

    axes[0].plot(x, latency, marker="o", linewidth=2.2, label="Mean latency (ms)")
    axes[0].set_title("(a) Mean task completion latency")
    axes[0].set_ylabel("Latency (ms)")
    axes[0].set_xlabel("Method")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(METHODS, rotation=25, ha="right")
    axes[0].grid(True)
    axes[0].legend(loc="upper left", frameon=True)

    axes[1].plot(x, failure, marker="o", linewidth=2.2, label="Mean failure rate (%)")
    axes[1].set_title("(b) Mean task failure rate")
    axes[1].set_ylabel("Failure Rate (%)")
    axes[1].set_xlabel("Method")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(METHODS, rotation=25, ha="right")
    axes[1].grid(True)
    axes[1].legend(loc="upper left", frameon=True)

    fig.suptitle("Figure 5 | Final Performance After Convergence", fontsize=9, y=1.03)
    fig.tight_layout()
    save_figure(fig, "Figure_05_Final_Performance")


# =============================================================================
# 5. Figure 6 - Distributional latency and reliability
# =============================================================================

def figure_6_distributional_latency_reliability() -> None:
    """
    Generate Figure 6:
    Distributional analysis of latency and reliability.

    Subfigure (a): latency quantiles from P10 to P95.
    Subfigure (b): task failure-rate quantiles from P10 to P95.
    """
    quantiles = np.array([10, 25, 50, 75, 90, 95])

    latency_quantiles = {
        "Proposed MA-MADRL": [48, 62, 81, 103, 123, 136],
        "PORA-MATD3": [63, 80, 102, 125, 148, 163],
        "HHDRL": [68, 85, 107, 130, 153, 168],
        "MAPPO+MADDPG": [77, 97, 120, 145, 168, 184],
        "TODM-DDPG": [88, 109, 136, 164, 191, 208],
        "SR-CL": [101, 122, 153, 187, 222, 243],
    }

    failure_quantiles = {
        "Proposed MA-MADRL": [4.5, 4.6, 4.7, 4.75, 4.85, 4.9],
        "PORA-MATD3": [6.55, 6.70, 6.75, 6.85, 6.95, 7.00],
        "HHDRL": [7.65, 7.75, 7.85, 7.93, 7.98, 8.00],
        "MAPPO+MADDPG": [10.25, 10.35, 10.45, 10.55, 10.60, 10.65],
        "TODM-DDPG": [13.75, 13.85, 14.00, 14.15, 14.30, 14.40],
        "SR-CL": [19.65, 19.75, 19.90, 20.10, 20.20, 20.30],
    }

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.6))

    plot_multi_method_lines(
        axes[0],
        quantiles,
        latency_quantiles,
        xlabel="Quantile (%)",
        ylabel="Latency (ms)",
        title="(a) Latency quantiles",
    )

    plot_multi_method_lines(
        axes[1],
        quantiles,
        failure_quantiles,
        xlabel="Quantile (%)",
        ylabel="Failure Rate (%)",
        title="(b) Task failure-rate quantiles",
    )

    axes[0].legend(loc="upper left", frameon=True)
    axes[1].legend(loc="upper center", frameon=True)

    fig.suptitle("Figure 6 | Distributional Analysis of Latency and Reliability", fontsize=9, y=1.03)
    fig.tight_layout()
    save_figure(fig, "Figure_06_Distributional_Latency_Reliability")


# =============================================================================
# 6. Figure 7 - Scalability under vehicle density
# =============================================================================

def figure_7_scalability_density() -> None:
    """
    Generate Figure 7:
    Scalability evaluation under vehicle density.

    Subfigure (a): latency under vehicle density.
    Subfigure (b): completion ratio under vehicle density.
    """
    active_vehicles = np.array([50, 100, 150, 200])

    latency_density = {
        "Proposed MA-MADRL": [82.0, 82.7, 83.8, 84.7],
        "PORA-MATD3": [102.0, 103.2, 104.6, 106.0],
        "HHDRL": [106.7, 108.0, 109.4, 111.0],
        "MAPPO+MADDPG": [119.5, 121.0, 122.6, 124.0],
        "TODM-DDPG": [135.5, 137.0, 138.3, 139.8],
        "SR-CL": [156.2, 157.2, 158.5, 159.7],
    }

    completion_density = {
        "Proposed MA-MADRL": [95.7, 95.6, 95.4, 95.3],
        "PORA-MATD3": [93.9, 93.6, 93.3, 93.0],
        "HHDRL": [92.8, 92.6, 92.2, 91.9],
        "MAPPO+MADDPG": [90.5, 90.1, 89.7, 89.2],
        "TODM-DDPG": [87.0, 86.5, 86.0, 85.6],
        "SR-CL": [81.3, 80.8, 80.3, 79.7],
    }

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.6))

    plot_multi_method_lines(
        axes[0],
        active_vehicles,
        latency_density,
        xlabel="Active Vehicles",
        ylabel="Latency (ms)",
        title="(a) Latency under vehicle density",
    )

    plot_multi_method_lines(
        axes[1],
        active_vehicles,
        completion_density,
        xlabel="Active Vehicles",
        ylabel="Completion Ratio (%)",
        title="(b) Completion ratio under vehicle density",
    )

    axes[0].legend(loc="upper center", frameon=True)
    axes[1].legend(loc="lower left", frameon=True)

    fig.suptitle("Figure 7 | Scalability Under Vehicle Density", fontsize=9, y=1.03)
    fig.tight_layout()
    save_figure(fig, "Figure_07_Scalability_Density")


# =============================================================================
# 7. Figure 8 - Cost-utilization comparison
# =============================================================================

def figure_8_cost_utilization() -> None:
    """
    Generate Figure 8:
    Cost-utilization comparison.

    Subfigure (a): normalized total system cost.
    Subfigure (b): resource utilization ratio.
    """
    cost = np.array([0.555, 0.531, 0.519, 0.494, 0.470, 0.445])
    rur = np.array([96.8, 92.1, 89.7, 84.6, 79.2, 73.1])
    x = np.arange(len(METHODS))

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.6))

    axes[0].plot(x, cost, marker="o", linewidth=2.2, label="Normalized cost")
    axes[0].set_title("(a) Normalized total system cost")
    axes[0].set_ylabel("Normalized Cost")
    axes[0].set_xlabel("Method")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(METHODS, rotation=25, ha="right")
    axes[0].set_ylim(0.44, 0.56)
    axes[0].grid(True)
    axes[0].legend(loc="upper left", frameon=True)

    axes[1].plot(x, rur, marker="o", linewidth=2.2, label="RUR (%)")
    axes[1].set_title("(b) Resource utilization ratio")
    axes[1].set_ylabel("RUR (%)")
    axes[1].set_xlabel("Method")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(METHODS, rotation=25, ha="right")
    axes[1].set_ylim(70, 100)
    axes[1].grid(True)
    axes[1].legend(loc="upper left", frameon=True)

    fig.suptitle("Figure 8 | Cost-Utilization Comparison", fontsize=9, y=1.03)
    fig.tight_layout()
    save_figure(fig, "Figure_08_Cost_Utilization")


# =============================================================================
# 8. Figure 9 - Distributional cost-utilization analysis
# =============================================================================

def figure_9_distributional_cost_utilization() -> None:
    """
    Generate Figure 9:
    Distributional cost-utilization analysis.

    Subfigure (a): CDF of normalized system cost.
    Subfigure (b): CCDF of resource utilization ratio.

    The curves are threshold-based summaries derived from method-level
    cost and utilization profiles.
    """
    method_cost = {
        "Proposed MA-MADRL": 0.555,
        "PORA-MATD3": 0.531,
        "HHDRL": 0.519,
        "MAPPO+MADDPG": 0.494,
        "TODM-DDPG": 0.470,
        "SR-CL": 0.445,
    }

    method_rur = {
        "Proposed MA-MADRL": 96.8,
        "PORA-MATD3": 92.1,
        "HHDRL": 89.7,
        "MAPPO+MADDPG": 84.6,
        "TODM-DDPG": 79.2,
        "SR-CL": 73.1,
    }

    cost_thresholds = np.array([0.45, 0.50, 0.55, 0.60, 0.65, 0.70])
    rur_thresholds = np.array([75, 80, 85, 90, 95])

    cdf_cost = {
        method: (cost_thresholds >= value).astype(float)
        for method, value in method_cost.items()
    }

    ccdf_rur = {
        method: (rur_thresholds <= value).astype(float)
        for method, value in method_rur.items()
    }

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.6))

    plot_multi_method_lines(
        axes[0],
        cost_thresholds,
        cdf_cost,
        xlabel="Cost Threshold",
        ylabel="CDF",
        title="(a) CDF of normalized system cost",
    )

    plot_multi_method_lines(
        axes[1],
        rur_thresholds,
        ccdf_rur,
        xlabel="RUR Threshold (%)",
        ylabel="CCDF",
        title="(b) CCDF of resource utilization ratio",
    )

    axes[0].set_ylim(0, 1.05)
    axes[1].set_ylim(0, 1.05)
    axes[0].legend(loc="lower right", frameon=True)
    axes[1].legend(loc="lower left", frameon=True)

    fig.suptitle("Figure 9 | Distributional Cost-Utilization Analysis", fontsize=9, y=1.03)
    fig.tight_layout()
    save_figure(fig, "Figure_09_Distributional_Cost_Utilization")


# =============================================================================
# 9. Figure 10 - Ablation study
# =============================================================================

def figure_10_ablation_study() -> None:
    """
    Generate Figure 10:
    Ablation study of the proposed MA-MADRL framework.

    Subfigure (a): ablation latency.
    Subfigure (b): relative failure degradation.
    """
    variants = [
        "Full MA-MADRL",
        "w/o dwell-time state",
        "w/o adaptive migration",
        "w/o cooperative reward",
        "w/o joint CPU/BW allocation",
    ]

    latency = np.array([83.6, 98.6, 103.4, 100.5, 100.6])
    failure_rate = np.array([4.6, 7.6, 9.5, 7.7, 7.2])

    # Relative degradation is measured against the full MA-MADRL failure rate.
    full_failure = failure_rate[0]
    failure_degradation = ((failure_rate - full_failure) / full_failure) * 100.0

    x = np.arange(len(variants))

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 4.6))

    axes[0].plot(x, latency, marker="o", linewidth=2.2, label="Latency (ms)")
    axes[0].set_title("(a) Ablation latency")
    axes[0].set_ylabel("Latency (ms)")
    axes[0].set_xlabel("Variant")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(variants, rotation=25, ha="right")
    axes[0].grid(True)
    axes[0].legend(loc="upper left", frameon=True)

    axes[1].plot(x, failure_degradation, marker="o", linewidth=2.2, label="Failure degradation")
    axes[1].set_title("(b) Relative failure degradation")
    axes[1].set_ylabel("Failure degradation (%)")
    axes[1].set_xlabel("Variant")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(variants, rotation=25, ha="right")
    axes[1].grid(True)
    axes[1].legend(loc="upper left", frameon=True)

    fig.suptitle("Figure 10 | Ablation Study of MA-MADRL", fontsize=9, y=1.03)
    fig.tight_layout()
    save_figure(fig, "Figure_10_Ablation_Study")


# =============================================================================
# 10. Main execution
# =============================================================================

def main() -> None:
    """Generate all simulation figures used in the manuscript."""
    set_q1_style()

    figure_4_performance_evolution()
    figure_5_final_performance()
    figure_6_distributional_latency_reliability()
    figure_7_scalability_density()
    figure_8_cost_utilization()
    figure_9_distributional_cost_utilization()
    figure_10_ablation_study()

    print(f"All figures were saved in: {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
