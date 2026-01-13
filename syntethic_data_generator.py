"""
Synthetic fNIRS Lateralization Data Generator
==============================================

This script generates synthetic Lateralization Index (LI) data for fNIRS studies
comparing right-hand vs left-hand motor conditions.

Features:
- Configurable sample size, effect size, and variability
- Multiple data generation scenarios (no effect, small, medium, large effects)
- Realistic noise and individual differences
- Visualization of generated data
- Export to CSV for further analysis

Author: fNIRS Analysis Tutorial
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats
from dataclasses import dataclass
from typing import Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# Configuration Class
# =============================================================================
@dataclass
class SyntheticDataConfig:
    """Configuration for synthetic data generation."""
    n_participants: int = 40
    baseline_li_mean: float = 0.0          # Mean LI at baseline (left-hand condition)
    baseline_li_std: float = 0.3           # Between-subject variability
    effect_size: float = 0.5               # Cohen's d (expected effect)
    within_subject_noise: float = 0.1      # Within-subject measurement noise
    seed: Optional[int] = None             # Random seed for reproducibility
    
    def __post_init__(self):
        if self.seed is not None:
            np.random.seed(self.seed)


# =============================================================================
# Data Generation Functions
# =============================================================================
def generate_paired_li_data(config: SyntheticDataConfig) -> Tuple[np.ndarray, np.ndarray, pd.DataFrame]:
    """
    Generate synthetic paired Lateralization Index data.
    
    The model assumes:
    - Each participant has a "true" baseline LI (individual differences)
    - Right-hand condition adds a systematic effect + noise
    - Left-hand condition has baseline + noise
    
    Parameters
    ----------
    config : SyntheticDataConfig
        Configuration object with generation parameters
        
    Returns
    -------
    right_hand_li : np.ndarray
        LI values for right-hand condition
    left_hand_li : np.ndarray
        LI values for left-hand condition
    df : pd.DataFrame
        DataFrame with all data and metadata
    """
    n = config.n_participants
    
    # Generate individual baseline LI (between-subject variability)
    individual_baseline = np.random.normal(
        config.baseline_li_mean, 
        config.baseline_li_std, 
        n
    )
    
    # Calculate the actual difference based on effect size
    # Effect size (d) = mean_diff / sd_diff
    # We want: mean_diff = d * within_subject_noise * sqrt(2)
    # (sqrt(2) because noise affects both measurements)
    mean_difference = config.effect_size * config.within_subject_noise * np.sqrt(2)
    
    # Generate left-hand condition (baseline + noise)
    left_noise = np.random.normal(0, config.within_subject_noise, n)
    left_hand_li = individual_baseline + left_noise
    
    # Generate right-hand condition (baseline + effect + noise)
    right_noise = np.random.normal(0, config.within_subject_noise, n)
    right_hand_li = individual_baseline + mean_difference + right_noise
    
    # Create DataFrame
    df = pd.DataFrame({
        'participant_id': [f'P{i+1:02d}' for i in range(n)],
        'individual_baseline': individual_baseline,
        'left_hand_li': left_hand_li,
        'right_hand_li': right_hand_li,
        'difference': right_hand_li - left_hand_li,
        'true_effect': mean_difference
    })
    
    return right_hand_li, left_hand_li, df


def generate_scenario_data(scenario: str, n: int = 20, seed: int = 42) -> Tuple[np.ndarray, np.ndarray, pd.DataFrame, str]:
    """
    Generate data for predefined experimental scenarios.
    
    Parameters
    ----------
    scenario : str
        One of: 'null', 'small', 'medium', 'large', 'very_large', 'noisy', 'clean'
    n : int
        Number of participants
    seed : int
        Random seed
        
    Returns
    -------
    right_hand_li, left_hand_li, df, description
    """
    scenarios = {
        'null': {
            'effect_size': 0.0,
            'within_subject_noise': 0.1,
            'baseline_li_std': 0.3,
            'description': 'Null Effect (d=0): No true difference between conditions'
        },
        'small': {
            'effect_size': 0.2,
            'within_subject_noise': 0.1,
            'baseline_li_std': 0.3,
            'description': 'Small Effect (d=0.2): Subtle but real difference'
        },
        'medium': {
            'effect_size': 0.5,
            'within_subject_noise': 0.1,
            'baseline_li_std': 0.3,
            'description': 'Medium Effect (d=0.5): Moderate difference'
        },
        'large': {
            'effect_size': 0.8,
            'within_subject_noise': 0.1,
            'baseline_li_std': 0.3,
            'description': 'Large Effect (d=0.8): Substantial difference'
        },
        'very_large': {
            'effect_size': 1.2,
            'within_subject_noise': 0.05,
            'baseline_li_std': 0.3,
            'description': 'Very Large Effect (d=1.2): Very consistent difference'
        },
        'noisy': {
            'effect_size': 0.5,
            'within_subject_noise': 0.3,
            'baseline_li_std': 0.5,
            'description': 'Noisy Data: Medium effect with high measurement noise'
        },
        'clean': {
            'effect_size': 0.5,
            'within_subject_noise': 0.03,
            'baseline_li_std': 0.2,
            'description': 'Clean Data: Medium effect with low noise'
        }
    }
    
    if scenario not in scenarios:
        raise ValueError(f"Unknown scenario: {scenario}. Choose from {list(scenarios.keys())}")
    
    params = scenarios[scenario]
    config = SyntheticDataConfig(
        n_participants=n,
        effect_size=params['effect_size'],
        within_subject_noise=params['within_subject_noise'],
        baseline_li_std=params['baseline_li_std'],
        seed=seed
    )
    
    right_li, left_li, df = generate_paired_li_data(config)
    return right_li, left_li, df, params['description']


# =============================================================================
# Statistical Analysis Function
# =============================================================================
def analyze_data(right_hand_li: np.ndarray, left_hand_li: np.ndarray) -> dict:
    """
    Perform comprehensive statistical analysis on paired data.
    
    Returns dictionary with all test results.
    """
    differences = right_hand_li - left_hand_li
    n = len(differences)
    
    # Descriptive statistics
    desc_stats = {
        'n': n,
        'right_mean': np.mean(right_hand_li),
        'right_std': np.std(right_hand_li, ddof=1),
        'left_mean': np.mean(left_hand_li),
        'left_std': np.std(left_hand_li, ddof=1),
        'diff_mean': np.mean(differences),
        'diff_std': np.std(differences, ddof=1),
        'diff_se': np.std(differences, ddof=1) / np.sqrt(n)
    }
    
    # Normality test
    shapiro_stat, shapiro_p = stats.shapiro(differences)
    
    # Paired t-test
    t_stat, t_p = stats.ttest_rel(right_hand_li, left_hand_li)
    cohens_d = np.mean(differences) / np.std(differences, ddof=1)
    
    # Wilcoxon signed-rank test
    try:
        wilcoxon_stat, wilcoxon_p = stats.wilcoxon(differences, alternative='two-sided')
    except ValueError:
        # All differences are zero
        wilcoxon_stat, wilcoxon_p = np.nan, 1.0
    
    # 95% Confidence Interval for mean difference
    ci_margin = stats.t.ppf(0.975, df=n-1) * desc_stats['diff_se']
    ci_lower = desc_stats['diff_mean'] - ci_margin
    ci_upper = desc_stats['diff_mean'] + ci_margin
    
    results = {
        **desc_stats,
        'shapiro_stat': shapiro_stat,
        'shapiro_p': shapiro_p,
        'normality_ok': shapiro_p > 0.05,
        't_stat': t_stat,
        't_p': t_p,
        'cohens_d': cohens_d,
        'wilcoxon_stat': wilcoxon_stat,
        'wilcoxon_p': wilcoxon_p,
        'ci_95_lower': ci_lower,
        'ci_95_upper': ci_upper
    }
    
    return results


# =============================================================================
# Visualization Functions
# =============================================================================
def plot_generated_data(right_hand_li: np.ndarray, left_hand_li: np.ndarray, 
                        df: pd.DataFrame, title: str = "Synthetic fNIRS Data") -> plt.Figure:
    """
    Create comprehensive visualization of generated data.
    """
    differences = right_hand_li - left_hand_li
    n = len(differences)
    results = analyze_data(right_hand_li, left_hand_li)
    
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    # -------------------------------------------------------------------------
    # Plot 1: Paired Observations (Spaghetti Plot)
    # -------------------------------------------------------------------------
    ax1 = axes[0, 0]
    for i in range(n):
        color = 'green' if differences[i] > 0 else 'red' if differences[i] < 0 else 'gray'
        alpha = 0.6 if n > 15 else 0.8
        ax1.plot([0, 1], [left_hand_li[i], right_hand_li[i]], 
                 color=color, linewidth=1.5, alpha=alpha, marker='o', markersize=5)
    
    # Add means
    ax1.scatter([0], [np.mean(left_hand_li)], color='blue', s=150, zorder=5, 
                marker='D', edgecolor='black', linewidth=2, label='Mean')
    ax1.scatter([1], [np.mean(right_hand_li)], color='blue', s=150, zorder=5, 
                marker='D', edgecolor='black', linewidth=2)
    
    ax1.set_xlim(-0.3, 1.3)
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(['Left Hand', 'Right Hand'], fontsize=11)
    ax1.set_ylabel('Lateralization Index', fontsize=11)
    ax1.set_title('Paired Observations', fontsize=12, fontweight='bold')
    ax1.grid(True, alpha=0.3, axis='y')
    
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], color='green', linewidth=2, label='Increase'),
        Line2D([0], [0], color='red', linewidth=2, label='Decrease'),
        Line2D([0], [0], marker='D', color='blue', linewidth=0, markersize=8, label='Mean')
    ]
    ax1.legend(handles=legend_elements, loc='best')
    
    # -------------------------------------------------------------------------
    # Plot 2: Distribution of Differences
    # -------------------------------------------------------------------------
    ax2 = axes[0, 1]
    ax2.hist(differences, bins='auto', density=True, alpha=0.7, 
             color='steelblue', edgecolor='black', label='Observed')
    
    # Overlay normal curve
    x = np.linspace(differences.min() - 0.1, differences.max() + 0.1, 100)
    normal_curve = stats.norm.pdf(x, results['diff_mean'], results['diff_std'])
    ax2.plot(x, normal_curve, 'r-', linewidth=2, label='Normal Fit')
    
    ax2.axvline(x=0, color='gray', linestyle='--', linewidth=2, label='Null (d=0)')
    ax2.axvline(x=results['diff_mean'], color='green', linestyle='-', linewidth=2, 
                label=f'Mean = {results["diff_mean"]:.3f}')
    
    ax2.set_xlabel('Difference (Right - Left)', fontsize=11)
    ax2.set_ylabel('Density', fontsize=11)
    ax2.set_title('Distribution of Differences', fontsize=12, fontweight='bold')
    ax2.legend(loc='best')
    ax2.grid(True, alpha=0.3)
    
    # -------------------------------------------------------------------------
    # Plot 3: Q-Q Plot
    # -------------------------------------------------------------------------
    ax3 = axes[0, 2]
    stats.probplot(differences, dist="norm", plot=ax3)
    ax3.set_title('Q-Q Plot (Normality Check)', fontsize=12, fontweight='bold')
    ax3.grid(True, alpha=0.3)
    
    # -------------------------------------------------------------------------
    # Plot 4: Box Plot Comparison
    # -------------------------------------------------------------------------
    ax4 = axes[1, 0]
    bp = ax4.boxplot([left_hand_li, right_hand_li], labels=['Left Hand', 'Right Hand'],
                     patch_artist=True, widths=0.6)
    
    colors = ['#ff9999', '#99ccff']
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    
    # Add individual points
    for i, data in enumerate([left_hand_li, right_hand_li], 1):
        x = np.random.normal(i, 0.04, size=len(data))
        ax4.scatter(x, data, alpha=0.5, color='black', s=20, zorder=3)
    
    ax4.set_ylabel('Lateralization Index', fontsize=11)
    ax4.set_title('Box Plot Comparison', fontsize=12, fontweight='bold')
    ax4.grid(True, alpha=0.3, axis='y')
    
    # -------------------------------------------------------------------------
    # Plot 5: Effect Size Visualization
    # -------------------------------------------------------------------------
    ax5 = axes[1, 1]
    
    # Create effect size bar with confidence interval
    ax5.barh(['Effect'], [results['cohens_d']], color='steelblue', alpha=0.7, height=0.4)
    ax5.errorbar(results['cohens_d'], 0, xerr=[[results['cohens_d'] - results['ci_95_lower']/results['diff_std']], 
                                                [results['ci_95_upper']/results['diff_std'] - results['cohens_d']]], 
                 fmt='none', color='black', capsize=5, capthick=2)
    
    # Add reference lines for effect size interpretation
    ax5.axvline(x=0, color='gray', linestyle='-', linewidth=2)
    ax5.axvline(x=0.2, color='green', linestyle='--', alpha=0.5, label='Small (0.2)')
    ax5.axvline(x=0.5, color='orange', linestyle='--', alpha=0.5, label='Medium (0.5)')
    ax5.axvline(x=0.8, color='red', linestyle='--', alpha=0.5, label='Large (0.8)')
    
    ax5.set_xlabel("Cohen's d", fontsize=11)
    ax5.set_title(f"Effect Size: d = {results['cohens_d']:.3f}", fontsize=12, fontweight='bold')
    ax5.legend(loc='best', fontsize=9)
    ax5.grid(True, alpha=0.3, axis='x')
    ax5.set_xlim(-0.5, max(1.5, results['cohens_d'] + 0.5))
    
    # -------------------------------------------------------------------------
    # Plot 6: Statistical Results Summary
    # -------------------------------------------------------------------------
    ax6 = axes[1, 2]
    ax6.axis('off')
    
    # Create summary text
    normality_status = "✓ Passed" if results['normality_ok'] else "✗ Failed"
    t_sig = "✓ Significant" if results['t_p'] < 0.05 else "✗ Not Significant"
    w_sig = "✓ Significant" if results['wilcoxon_p'] < 0.05 else "✗ Not Significant"
    
    summary_text = f"""
    ══════════════════════════════════════
              STATISTICAL SUMMARY
    ══════════════════════════════════════
    
    Sample Size:              n = {results['n']}
    
    Mean Difference:          {results['diff_mean']:.4f}
    95% CI:                   [{results['ci_95_lower']:.4f}, {results['ci_95_upper']:.4f}]
    
    ──────────────────────────────────────
    NORMALITY (Shapiro-Wilk)
    ──────────────────────────────────────
    W = {results['shapiro_stat']:.4f}, p = {results['shapiro_p']:.4f}
    Status: {normality_status}
    
    ──────────────────────────────────────
    PAIRED T-TEST
    ──────────────────────────────────────
    t({results['n']-1}) = {results['t_stat']:.4f}
    p = {results['t_p']:.4f}
    Cohen's d = {results['cohens_d']:.4f}
    Result: {t_sig}
    
    ──────────────────────────────────────
    WILCOXON SIGNED-RANK
    ──────────────────────────────────────
    W = {results['wilcoxon_stat']:.4f}
    p = {results['wilcoxon_p']:.4f}
    Result: {w_sig}
    ══════════════════════════════════════
    """
    
    ax6.text(0.05, 0.95, summary_text, transform=ax6.transAxes, fontsize=10,
             verticalalignment='top', fontfamily='monospace',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    fig.suptitle(title, fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    
    return fig


def plot_scenario_comparison(n: int = 20, seed: int = 42) -> plt.Figure:
    """
    Generate and compare multiple scenarios side by side.
    """
    scenarios = ['null', 'small', 'medium', 'large']
    
    fig, axes = plt.subplots(2, 4, figsize=(16, 8))
    
    for idx, scenario in enumerate(scenarios):
        right_li, left_li, df, desc = generate_scenario_data(scenario, n=n, seed=seed)
        differences = right_li - left_li
        results = analyze_data(right_li, left_li)
        
        # Top row: Paired observations
        ax_top = axes[0, idx]
        for i in range(n):
            color = 'green' if differences[i] > 0 else 'red' if differences[i] < 0 else 'gray'
            ax_top.plot([0, 1], [left_li[i], right_li[i]], 
                       color=color, linewidth=1, alpha=0.5, marker='o', markersize=3)
        
        ax_top.set_xlim(-0.2, 1.2)
        ax_top.set_xticks([0, 1])
        ax_top.set_xticklabels(['L', 'R'], fontsize=10)
        ax_top.set_title(f'{scenario.upper()}\n(d={results["cohens_d"]:.2f})', 
                        fontsize=11, fontweight='bold')
        ax_top.grid(True, alpha=0.3, axis='y')
        if idx == 0:
            ax_top.set_ylabel('Lateralization Index', fontsize=10)
        
        # Bottom row: Distribution of differences
        ax_bot = axes[1, idx]
        ax_bot.hist(differences, bins='auto', density=True, alpha=0.7, 
                   color='steelblue', edgecolor='black')
        ax_bot.axvline(x=0, color='red', linestyle='--', linewidth=2)
        ax_bot.axvline(x=np.mean(differences), color='green', linestyle='-', linewidth=2)
        
        # Add p-value annotation
        ax_bot.annotate(f'p = {results["t_p"]:.3f}', xy=(0.95, 0.95), 
                       xycoords='axes fraction', ha='right', va='top',
                       fontsize=10, fontweight='bold',
                       bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        ax_bot.set_xlabel('Difference', fontsize=10)
        if idx == 0:
            ax_bot.set_ylabel('Density', fontsize=10)
        ax_bot.grid(True, alpha=0.3)
    
    fig.suptitle(f'Effect Size Comparison (n={n})', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    
    return fig


def plot_power_analysis(effect_sizes: list = [0.2, 0.5, 0.8], 
                        sample_sizes: list = [5, 10, 15, 20, 30, 50],
                        n_simulations: int = 1000,
                        alpha: float = 0.05) -> plt.Figure:
    """
    Simulate statistical power across different effect sizes and sample sizes.
    """
    print("Running power analysis simulations...")
    
    results = {d: [] for d in effect_sizes}
    
    for effect_size in effect_sizes:
        for n in sample_sizes:
            significant_count = 0
            
            for sim in range(n_simulations):
                config = SyntheticDataConfig(
                    n_participants=n,
                    effect_size=effect_size,
                    within_subject_noise=0.1,
                    baseline_li_std=0.3,
                    seed=None  # Different seed each time
                )
                right_li, left_li, _ = generate_paired_li_data(config)
                _, p_value = stats.ttest_rel(right_li, left_li)
                
                if p_value < alpha:
                    significant_count += 1
            
            power = significant_count / n_simulations
            results[effect_size].append(power)
            print(f"  Effect d={effect_size}, n={n}: Power = {power:.3f}")
    
    # Plot
    fig, ax = plt.subplots(figsize=(10, 6))
    
    colors = ['#e74c3c', '#f39c12', '#27ae60']
    markers = ['o', 's', '^']
    
    for (effect_size, powers), color, marker in zip(results.items(), colors, markers):
        ax.plot(sample_sizes, powers, color=color, marker=marker, linewidth=2,
                markersize=8, label=f'd = {effect_size}')
    
    ax.axhline(y=0.8, color='gray', linestyle='--', linewidth=2, label='80% Power')
    ax.axhline(y=0.05, color='lightgray', linestyle=':', linewidth=2, label='α = 0.05')
    
    ax.set_xlabel('Sample Size (n)', fontsize=12)
    ax.set_ylabel('Statistical Power', fontsize=12)
    ax.set_title(f'Power Analysis: Paired T-Test\n({n_simulations} simulations per condition)', 
                 fontsize=13, fontweight='bold')
    ax.legend(loc='lower right')
    ax.grid(True, alpha=0.3)
    ax.set_ylim(0, 1.05)
    ax.set_xlim(0, max(sample_sizes) + 5)
    
    plt.tight_layout()
    
    return fig


# =============================================================================
# Export Functions
# =============================================================================
def export_to_csv(df: pd.DataFrame, filename: str = 'synthetic_fnirs_data.csv'):
    """Export generated data to CSV file."""
    df.to_csv(filename, index=False)
    print(f"Data exported to: {filename}")


# =============================================================================
# Main Execution
# =============================================================================
if __name__ == "__main__":
    
    print("=" * 70)
    print("        SYNTHETIC fNIRS LATERALIZATION DATA GENERATOR")
    print("=" * 70)
    
    # -------------------------------------------------------------------------
    # Example 1: Generate single dataset with custom parameters
    # -------------------------------------------------------------------------
    print("\n[1] Generating custom dataset...")
    
    config = SyntheticDataConfig(
        n_participants=25,
        baseline_li_mean=0.0,
        baseline_li_std=0.3,
        effect_size=0.6,
        within_subject_noise=0.1,
        seed=42
    )
    
    right_hand_li, left_hand_li, df = generate_paired_li_data(config)
    
    print(f"\n    Configuration:")
    print(f"    - Participants: {config.n_participants}")
    print(f"    - Effect size (d): {config.effect_size}")
    print(f"    - Within-subject noise: {config.within_subject_noise}")
    
    # Analyze and display results
    results = analyze_data(right_hand_li, left_hand_li)
    print(f"\n    Generated Data Statistics:")
    print(f"    - Mean difference: {results['diff_mean']:.4f}")
    print(f"    - Observed Cohen's d: {results['cohens_d']:.4f}")
    print(f"    - T-test p-value: {results['t_p']:.4f}")
    
    # Plot
    fig1 = plot_generated_data(right_hand_li, left_hand_li, df, 
                               title="Custom Synthetic Dataset (n=25, d=0.6)")
    fig1.savefig('synthetic_data_custom.png', dpi=150, bbox_inches='tight')
    print("\n    Saved: synthetic_data_custom.png")
    
    # Export to CSV
    export_to_csv(df, 'synthetic_fnirs_data.csv')
    
    # -------------------------------------------------------------------------
    # Example 2: Compare different effect size scenarios
    # -------------------------------------------------------------------------
    print("\n[2] Generating scenario comparison...")
    
    fig2 = plot_scenario_comparison(n=20, seed=42)
    fig2.savefig('synthetic_data_scenarios.png', dpi=150, bbox_inches='tight')
    print("    Saved: synthetic_data_scenarios.png")
    
    # -------------------------------------------------------------------------
    # Example 3: Generate specific scenarios
    # -------------------------------------------------------------------------
    print("\n[3] Generating individual scenarios...")
    
    for scenario in ['null', 'medium', 'large', 'noisy']:
        right_li, left_li, df_scenario, description = generate_scenario_data(
            scenario, n=30, seed=123
        )
        results = analyze_data(right_li, left_li)
        
        print(f"\n    {description}")
        print(f"    Observed d = {results['cohens_d']:.3f}, p = {results['t_p']:.4f}")
        
        fig = plot_generated_data(right_li, left_li, df_scenario, title=description)
        fig.savefig(f'synthetic_data_{scenario}.png', dpi=150, bbox_inches='tight')
        print(f"    Saved: synthetic_data_{scenario}.png")
        plt.close(fig)
    
    # -------------------------------------------------------------------------
    # Example 4: Power Analysis
    # -------------------------------------------------------------------------
    print("\n[4] Running power analysis (this may take a moment)...")
    
    fig4 = plot_power_analysis(
        effect_sizes=[0.2, 0.5, 0.8],
        sample_sizes=[5, 10, 15, 20, 30, 50],
        n_simulations=500  # Reduced for speed; use 1000+ for publication
    )
    fig4.savefig('power_analysis.png', dpi=150, bbox_inches='tight')
    print("    Saved: power_analysis.png")
    
    # -------------------------------------------------------------------------
    # Summary
    # -------------------------------------------------------------------------
    print("\n" + "=" * 70)
    print("                         COMPLETE!")
    print("=" * 70)
    print("\nGenerated files:")
    print("  - synthetic_fnirs_data.csv       (raw data)")
    print("  - synthetic_data_custom.png      (custom dataset visualization)")
    print("  - synthetic_data_scenarios.png   (effect size comparison)")
    print("  - synthetic_data_null.png        (null effect example)")
    print("  - synthetic_data_medium.png      (medium effect example)")
    print("  - synthetic_data_large.png       (large effect example)")
    print("  - synthetic_data_noisy.png       (noisy data example)")
    print("  - power_analysis.png             (power curves)")
    print("\n" + "=" * 70)
    
    plt.show()