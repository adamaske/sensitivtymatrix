"""
Synthetic fNIRS Lateralization Data Generator - Hemisphere Scenarios
=====================================================================

This script generates synthetic Lateralization Index (LI) data with 
hemisphere-specific scenarios for fNIRS motor studies.

Scenarios include:
- Heavily left hemisphere lateralized
- Medium left lateralization
- Bilateral (symmetric)
- Medium right lateralization  
- Heavily right hemisphere lateralized

And compares statistical tests across all scenarios.

LI Interpretation:
    LI = +1: Exclusively left hemisphere
    LI > 0:  Left hemisphere dominant
    LI = 0:  Bilateral/symmetric
    LI < 0:  Right hemisphere dominant
    LI = -1: Exclusively right hemisphere

Author: fNIRS Analysis Tutorial
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats
from dataclasses import dataclass
from typing import Tuple, Optional, Dict, List
import warnings
warnings.filterwarnings('ignore')


# =============================================================================
# Configuration Classes
# =============================================================================
@dataclass
class HemisphereScenarioConfig:
    """Configuration for hemisphere-specific lateralization scenarios."""
    name: str
    description: str
    
    # Left-hand condition parameters (baseline)
    left_hand_li_mean: float      # Mean LI during left-hand movement
    left_hand_li_std: float       # Between-subject variability
    
    # Right-hand condition parameters
    right_hand_li_mean: float     # Mean LI during right-hand movement
    right_hand_li_std: float      # Between-subject variability
    
    # Noise
    within_subject_noise: float   # Measurement noise
    
    # Color for plotting
    color: str


# =============================================================================
# Predefined Hemisphere Scenarios
# =============================================================================
HEMISPHERE_SCENARIOS: Dict[str, HemisphereScenarioConfig] = {
    
    # Heavily Left Lateralized
    # During right-hand movement: strong left hemisphere activation (contralateral)
    # During left-hand movement: moderate left hemisphere activation
    'heavy_left': HemisphereScenarioConfig(
        name='Heavy Left Lateralization',
        description='Strong left hemisphere dominance during right-hand movement\n(Typical contralateral motor response)',
        left_hand_li_mean=-0.3,      # Slight right hemisphere during left-hand
        left_hand_li_std=0.15,
        right_hand_li_mean=0.7,      # Strong left hemisphere during right-hand
        right_hand_li_std=0.15,
        within_subject_noise=0.08,
        color='#2ecc71'  # Green
    ),
    
    # Medium Left Lateralized
    'medium_left': HemisphereScenarioConfig(
        name='Medium Left Lateralization',
        description='Moderate left hemisphere dominance during right-hand movement',
        left_hand_li_mean=-0.15,
        left_hand_li_std=0.15,
        right_hand_li_mean=0.35,
        right_hand_li_std=0.15,
        within_subject_noise=0.1,
        color='#27ae60'  # Dark green
    ),
    
    # Slight Left Lateralized
    'slight_left': HemisphereScenarioConfig(
        name='Slight Left Lateralization',
        description='Subtle left hemisphere preference during right-hand movement',
        left_hand_li_mean=-0.05,
        left_hand_li_std=0.12,
        right_hand_li_mean=0.15,
        right_hand_li_std=0.12,
        within_subject_noise=0.1,
        color='#a8e6cf'  # Light green
    ),
    
    # Bilateral (No Lateralization)
    'bilateral': HemisphereScenarioConfig(
        name='Bilateral (Symmetric)',
        description='No significant lateralization difference between conditions\n(Null effect scenario)',
        left_hand_li_mean=0.0,
        left_hand_li_std=0.2,
        right_hand_li_mean=0.0,
        right_hand_li_std=0.2,
        within_subject_noise=0.12,
        color='#95a5a6'  # Gray
    ),
    
    # Slight Right Lateralized
    'slight_right': HemisphereScenarioConfig(
        name='Slight Right Lateralization',
        description='Subtle right hemisphere preference during right-hand movement\n(Atypical ipsilateral response)',
        left_hand_li_mean=0.05,
        left_hand_li_std=0.12,
        right_hand_li_mean=-0.15,
        right_hand_li_std=0.12,
        within_subject_noise=0.1,
        color='#fab1a0'  # Light red
    ),
    
    # Medium Right Lateralized  
    'medium_right': HemisphereScenarioConfig(
        name='Medium Right Lateralization',
        description='Moderate right hemisphere dominance during right-hand movement\n(Atypical motor organization)',
        left_hand_li_mean=0.15,
        left_hand_li_std=0.15,
        right_hand_li_mean=-0.35,
        right_hand_li_std=0.15,
        within_subject_noise=0.1,
        color='#e74c3c'  # Red
    ),
    
    # Heavily Right Lateralized
    'heavy_right': HemisphereScenarioConfig(
        name='Heavy Right Lateralization',
        description='Strong right hemisphere dominance during right-hand movement\n(Highly atypical - e.g., post-stroke reorganization)',
        left_hand_li_mean=0.3,
        left_hand_li_std=0.15,
        right_hand_li_mean=-0.7,
        right_hand_li_std=0.15,
        within_subject_noise=0.08,
        color='#c0392b'  # Dark red
    ),
    
    # Mixed/Variable
    'mixed': HemisphereScenarioConfig(
        name='Mixed/High Variability',
        description='High inter-subject variability in lateralization\n(Heterogeneous population)',
        left_hand_li_mean=0.0,
        left_hand_li_std=0.4,
        right_hand_li_mean=0.2,
        right_hand_li_std=0.4,
        within_subject_noise=0.15,
        color='#9b59b6'  # Purple
    ),
}


# =============================================================================
# Data Generation Functions
# =============================================================================
def generate_hemisphere_scenario_data(
    scenario: str,
    n_participants: int = 20,
    seed: Optional[int] = None
) -> Tuple[np.ndarray, np.ndarray, pd.DataFrame, HemisphereScenarioConfig]:
    """
    Generate synthetic data for a specific hemisphere lateralization scenario.
    
    Parameters
    ----------
    scenario : str
        Scenario key from HEMISPHERE_SCENARIOS
    n_participants : int
        Number of participants to simulate
    seed : int, optional
        Random seed for reproducibility
        
    Returns
    -------
    right_hand_li : np.ndarray
        LI values during right-hand movement
    left_hand_li : np.ndarray
        LI values during left-hand movement
    df : pd.DataFrame
        Full dataset with metadata
    config : HemisphereScenarioConfig
        Scenario configuration used
    """
    if scenario not in HEMISPHERE_SCENARIOS:
        available = list(HEMISPHERE_SCENARIOS.keys())
        raise ValueError(f"Unknown scenario: '{scenario}'. Available: {available}")
    
    if seed is not None:
        np.random.seed(seed)
    
    config = HEMISPHERE_SCENARIOS[scenario]
    n = n_participants
    
    # Generate individual "true" LI values for each condition
    # These represent individual differences in lateralization
    true_left_hand_li = np.random.normal(config.left_hand_li_mean, config.left_hand_li_std, n)
    true_right_hand_li = np.random.normal(config.right_hand_li_mean, config.right_hand_li_std, n)
    
    # Add measurement noise
    left_noise = np.random.normal(0, config.within_subject_noise, n)
    right_noise = np.random.normal(0, config.within_subject_noise, n)
    
    left_hand_li = true_left_hand_li + left_noise
    right_hand_li = true_right_hand_li + right_noise
    
    # Clip to valid LI range [-1, 1]
    left_hand_li = np.clip(left_hand_li, -1, 1)
    right_hand_li = np.clip(right_hand_li, -1, 1)
    
    # Create DataFrame
    df = pd.DataFrame({
        'participant_id': [f'P{i+1:02d}' for i in range(n)],
        'scenario': scenario,
        'left_hand_li': left_hand_li,
        'right_hand_li': right_hand_li,
        'difference': right_hand_li - left_hand_li,
        'true_left_li': true_left_hand_li,
        'true_right_li': true_right_hand_li,
        'expected_diff': config.right_hand_li_mean - config.left_hand_li_mean
    })
    
    return right_hand_li, left_hand_li, df, config


def generate_all_scenarios(
    n_participants: int = 20,
    seed: int = 42,
    scenarios: Optional[List[str]] = None
) -> Dict[str, dict]:
    """
    Generate data for multiple scenarios.
    
    Returns dictionary with data and results for each scenario.
    """
    if scenarios is None:
        scenarios = list(HEMISPHERE_SCENARIOS.keys())
    
    all_data = {}
    
    for i, scenario in enumerate(scenarios):
        # Use different seed for each scenario but reproducible
        scenario_seed = seed + i * 100
        
        right_li, left_li, df, config = generate_hemisphere_scenario_data(
            scenario, n_participants, scenario_seed
        )
        
        results = analyze_scenario(right_li, left_li)
        
        all_data[scenario] = {
            'right_hand_li': right_li,
            'left_hand_li': left_li,
            'df': df,
            'config': config,
            'results': results
        }
    
    return all_data


# =============================================================================
# Statistical Analysis Functions
# =============================================================================
def analyze_scenario(right_hand_li: np.ndarray, left_hand_li: np.ndarray) -> dict:
    """
    Comprehensive statistical analysis for a single scenario.
    """
    differences = right_hand_li - left_hand_li
    n = len(differences)
    
    # Descriptive statistics
    results = {
        'n': n,
        'right_mean': np.mean(right_hand_li),
        'right_std': np.std(right_hand_li, ddof=1),
        'left_mean': np.mean(left_hand_li),
        'left_std': np.std(left_hand_li, ddof=1),
        'diff_mean': np.mean(differences),
        'diff_std': np.std(differences, ddof=1),
        'diff_se': np.std(differences, ddof=1) / np.sqrt(n),
        'diff_median': np.median(differences)
    }
    
    # Normality test (Shapiro-Wilk)
    shapiro_stat, shapiro_p = stats.shapiro(differences)
    results['shapiro_stat'] = shapiro_stat
    results['shapiro_p'] = shapiro_p
    results['normality_ok'] = shapiro_p > 0.05
    
    # Paired t-test
    t_stat, t_p = stats.ttest_rel(right_hand_li, left_hand_li)
    results['t_stat'] = t_stat
    results['t_p'] = t_p
    results['t_significant'] = t_p < 0.05
    
    # Effect size (Cohen's d)
    if results['diff_std'] > 0:
        results['cohens_d'] = results['diff_mean'] / results['diff_std']
    else:
        results['cohens_d'] = np.inf if results['diff_mean'] != 0 else 0
    
    # Wilcoxon signed-rank test
    try:
        wilcoxon_stat, wilcoxon_p = stats.wilcoxon(differences, alternative='two-sided')
        results['wilcoxon_stat'] = wilcoxon_stat
        results['wilcoxon_p'] = wilcoxon_p
        results['wilcoxon_significant'] = wilcoxon_p < 0.05
    except ValueError:
        results['wilcoxon_stat'] = np.nan
        results['wilcoxon_p'] = 1.0
        results['wilcoxon_significant'] = False
    
    # One-sample t-test against 0
    onesample_t, onesample_p = stats.ttest_1samp(differences, 0)
    results['onesample_t'] = onesample_t
    results['onesample_p'] = onesample_p
    
    # 95% Confidence Interval
    ci_margin = stats.t.ppf(0.975, df=n-1) * results['diff_se']
    results['ci_95_lower'] = results['diff_mean'] - ci_margin
    results['ci_95_upper'] = results['diff_mean'] + ci_margin
    
    # Effect size interpretation
    d = abs(results['cohens_d'])
    if d < 0.2:
        results['effect_interpretation'] = 'Negligible'
    elif d < 0.5:
        results['effect_interpretation'] = 'Small'
    elif d < 0.8:
        results['effect_interpretation'] = 'Medium'
    elif d < 1.2:
        results['effect_interpretation'] = 'Large'
    else:
        results['effect_interpretation'] = 'Very Large'
    
    return results


# =============================================================================
# Visualization Functions
# =============================================================================
def plot_scenario_overview(
    all_data: Dict[str, dict],
    figsize: Tuple[int, int] = (16, 10)
) -> plt.Figure:
    """
    Create overview visualization of all hemisphere scenarios.
    """
    scenarios = list(all_data.keys())
    n_scenarios = len(scenarios)
    
    fig, axes = plt.subplots(2, n_scenarios, figsize=figsize)
    
    for idx, scenario in enumerate(scenarios):
        data = all_data[scenario]
        config = data['config']
        results = data['results']
        right_li = data['right_hand_li']
        left_li = data['left_hand_li']
        differences = right_li - left_li
        n = len(differences)
        
        # Top row: Paired observations
        ax_top = axes[0, idx]
        
        for i in range(n):
            if differences[i] > 0.05:
                color = '#2ecc71'  # Green - left lateralized shift
            elif differences[i] < -0.05:
                color = '#e74c3c'  # Red - right lateralized shift
            else:
                color = '#95a5a6'  # Gray - minimal change
            
            ax_top.plot([0, 1], [left_li[i], right_li[i]], 
                       color=color, linewidth=1.2, alpha=0.6, 
                       marker='o', markersize=4)
        
        # Add means
        ax_top.scatter([0], [np.mean(left_li)], color='blue', s=100, 
                      zorder=5, marker='D', edgecolor='black', linewidth=1.5)
        ax_top.scatter([1], [np.mean(right_li)], color='blue', s=100, 
                      zorder=5, marker='D', edgecolor='black', linewidth=1.5)
        
        # Add horizontal reference lines
        ax_top.axhline(y=0, color='black', linestyle='-', linewidth=0.5, alpha=0.3)
        ax_top.axhline(y=0.5, color='green', linestyle='--', linewidth=0.5, alpha=0.3)
        ax_top.axhline(y=-0.5, color='red', linestyle='--', linewidth=0.5, alpha=0.3)
        
        ax_top.set_xlim(-0.3, 1.3)
        ax_top.set_ylim(-1.1, 1.1)
        ax_top.set_xticks([0, 1])
        ax_top.set_xticklabels(['Left\nHand', 'Right\nHand'], fontsize=9)
        ax_top.set_title(f"{config.name}", fontsize=10, fontweight='bold', 
                        color=config.color)
        
        if idx == 0:
            ax_top.set_ylabel('Lateralization Index\n← Right Hem | Left Hem →', fontsize=9)
        
        ax_top.grid(True, alpha=0.3, axis='y')
        
        # Bottom row: Distribution of differences with stats
        ax_bot = axes[1, idx]
        
        # Histogram
        ax_bot.hist(differences, bins='auto', density=True, alpha=0.7,
                   color=config.color, edgecolor='black')
        
        # Reference lines
        ax_bot.axvline(x=0, color='black', linestyle='-', linewidth=2, alpha=0.5)
        ax_bot.axvline(x=results['diff_mean'], color='blue', linestyle='--', 
                      linewidth=2, label=f"Mean={results['diff_mean']:.2f}")
        
        # Add statistics annotation
        sig_marker = '***' if results['t_p'] < 0.001 else '**' if results['t_p'] < 0.01 else '*' if results['t_p'] < 0.05 else 'ns'
        
        stats_text = f"t={results['t_stat']:.2f}\np={results['t_p']:.3f} {sig_marker}\nd={results['cohens_d']:.2f}"
        ax_bot.annotate(stats_text, xy=(0.95, 0.95), xycoords='axes fraction',
                       ha='right', va='top', fontsize=8,
                       bbox=dict(boxstyle='round', facecolor='white', alpha=0.8),
                       fontfamily='monospace')
        
        ax_bot.set_xlabel('Δ LI (Right - Left Hand)', fontsize=9)
        if idx == 0:
            ax_bot.set_ylabel('Density', fontsize=9)
        ax_bot.grid(True, alpha=0.3)
    
    # Add legend
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], color='#2ecc71', linewidth=2, label='Shift toward Left Hem'),
        Line2D([0], [0], color='#e74c3c', linewidth=2, label='Shift toward Right Hem'),
        Line2D([0], [0], color='#95a5a6', linewidth=2, label='Minimal change'),
        Line2D([0], [0], marker='D', color='blue', linewidth=0, markersize=8, label='Group Mean')
    ]
    fig.legend(handles=legend_elements, loc='upper center', ncol=4, 
              bbox_to_anchor=(0.5, 0.02), fontsize=9)
    
    fig.suptitle('Hemisphere Lateralization Scenarios: fNIRS Motor Task Comparison',
                fontsize=14, fontweight='bold', y=1.02)
    
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.08)
    
    return fig


def plot_statistical_comparison(
    all_data: Dict[str, dict],
    figsize: Tuple[int, int] = (16, 12)
) -> plt.Figure:
    """
    Create comprehensive statistical comparison across all scenarios.
    """
    scenarios = list(all_data.keys())
    n_scenarios = len(scenarios)
    
    # Extract data for plotting
    names = [all_data[s]['config'].name for s in scenarios]
    short_names = [s.replace('_', '\n') for s in scenarios]
    colors = [all_data[s]['config'].color for s in scenarios]
    
    t_stats = [all_data[s]['results']['t_stat'] for s in scenarios]
    t_pvals = [all_data[s]['results']['t_p'] for s in scenarios]
    cohens_ds = [all_data[s]['results']['cohens_d'] for s in scenarios]
    diff_means = [all_data[s]['results']['diff_mean'] for s in scenarios]
    ci_lowers = [all_data[s]['results']['ci_95_lower'] for s in scenarios]
    ci_uppers = [all_data[s]['results']['ci_95_upper'] for s in scenarios]
    wilcoxon_pvals = [all_data[s]['results']['wilcoxon_p'] for s in scenarios]
    
    fig, axes = plt.subplots(2, 3, figsize=figsize)
    
    x = np.arange(n_scenarios)
    
    # -------------------------------------------------------------------------
    # Plot 1: T-Statistics
    # -------------------------------------------------------------------------
    ax1 = axes[0, 0]
    bars = ax1.bar(x, t_stats, color=colors, alpha=0.7, edgecolor='black')
    ax1.axhline(y=0, color='black', linewidth=1)
    ax1.axhline(y=2, color='red', linestyle='--', alpha=0.5, label='t=±2 (approx α=0.05)')
    ax1.axhline(y=-2, color='red', linestyle='--', alpha=0.5)
    
    # Add value labels
    for bar, val in zip(bars, t_stats):
        height = bar.get_height()
        ax1.annotate(f'{val:.2f}',
                    xy=(bar.get_x() + bar.get_width()/2, height),
                    xytext=(0, 3 if height >= 0 else -12),
                    textcoords="offset points",
                    ha='center', va='bottom' if height >= 0 else 'top',
                    fontsize=8, fontweight='bold')
    
    ax1.set_xticks(x)
    ax1.set_xticklabels(short_names, fontsize=8)
    ax1.set_ylabel('T-Statistic', fontsize=10)
    ax1.set_title('Paired T-Test Statistics', fontsize=11, fontweight='bold')
    ax1.legend(loc='best', fontsize=8)
    ax1.grid(True, alpha=0.3, axis='y')
    
    # -------------------------------------------------------------------------
    # Plot 2: P-Values (log scale)
    # -------------------------------------------------------------------------
    ax2 = axes[0, 1]
    
    # Use -log10(p) for better visualization
    neg_log_p = [-np.log10(p) if p > 0 else 10 for p in t_pvals]
    bars = ax2.bar(x, neg_log_p, color=colors, alpha=0.7, edgecolor='black')
    
    # Significance thresholds
    ax2.axhline(y=-np.log10(0.05), color='orange', linestyle='--', 
               linewidth=2, label='p=0.05')
    ax2.axhline(y=-np.log10(0.01), color='red', linestyle='--', 
               linewidth=2, label='p=0.01')
    ax2.axhline(y=-np.log10(0.001), color='darkred', linestyle='--', 
               linewidth=2, label='p=0.001')
    
    # Add actual p-value labels
    for bar, p in zip(bars, t_pvals):
        height = bar.get_height()
        label = f'{p:.3f}' if p >= 0.001 else f'{p:.1e}'
        ax2.annotate(label,
                    xy=(bar.get_x() + bar.get_width()/2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=7, rotation=45)
    
    ax2.set_xticks(x)
    ax2.set_xticklabels(short_names, fontsize=8)
    ax2.set_ylabel('-log₁₀(p-value)', fontsize=10)
    ax2.set_title('Statistical Significance (T-Test)', fontsize=11, fontweight='bold')
    ax2.legend(loc='best', fontsize=8)
    ax2.grid(True, alpha=0.3, axis='y')
    
    # -------------------------------------------------------------------------
    # Plot 3: Effect Sizes (Cohen's d)
    # -------------------------------------------------------------------------
    ax3 = axes[0, 2]
    bars = ax3.bar(x, cohens_ds, color=colors, alpha=0.7, edgecolor='black')
    
    # Effect size benchmarks
    ax3.axhline(y=0, color='black', linewidth=1)
    ax3.axhline(y=0.2, color='green', linestyle=':', alpha=0.7, label='Small (0.2)')
    ax3.axhline(y=0.5, color='orange', linestyle=':', alpha=0.7, label='Medium (0.5)')
    ax3.axhline(y=0.8, color='red', linestyle=':', alpha=0.7, label='Large (0.8)')
    ax3.axhline(y=-0.2, color='green', linestyle=':', alpha=0.7)
    ax3.axhline(y=-0.5, color='orange', linestyle=':', alpha=0.7)
    ax3.axhline(y=-0.8, color='red', linestyle=':', alpha=0.7)
    
    for bar, val in zip(bars, cohens_ds):
        height = bar.get_height()
        ax3.annotate(f'{val:.2f}',
                    xy=(bar.get_x() + bar.get_width()/2, height),
                    xytext=(0, 3 if height >= 0 else -12),
                    textcoords="offset points",
                    ha='center', va='bottom' if height >= 0 else 'top',
                    fontsize=8, fontweight='bold')
    
    ax3.set_xticks(x)
    ax3.set_xticklabels(short_names, fontsize=8)
    ax3.set_ylabel("Cohen's d", fontsize=10)
    ax3.set_title('Effect Sizes', fontsize=11, fontweight='bold')
    ax3.legend(loc='best', fontsize=8)
    ax3.grid(True, alpha=0.3, axis='y')
    
    # -------------------------------------------------------------------------
    # Plot 4: Mean Differences with 95% CI
    # -------------------------------------------------------------------------
    ax4 = axes[1, 0]
    
    ax4.errorbar(x, diff_means, 
                yerr=[np.array(diff_means) - np.array(ci_lowers), 
                      np.array(ci_uppers) - np.array(diff_means)],
                fmt='o', markersize=10, capsize=5, capthick=2,
                color='black', ecolor='gray', elinewidth=2)
    
    # Color the points
    for i, (xi, yi, c) in enumerate(zip(x, diff_means, colors)):
        ax4.scatter([xi], [yi], color=c, s=150, zorder=5, edgecolor='black', linewidth=1.5)
    
    ax4.axhline(y=0, color='red', linestyle='--', linewidth=2, label='Null (no difference)')
    
    ax4.set_xticks(x)
    ax4.set_xticklabels(short_names, fontsize=8)
    ax4.set_ylabel('Mean Δ LI (Right - Left Hand)', fontsize=10)
    ax4.set_title('Mean Differences with 95% CI', fontsize=11, fontweight='bold')
    ax4.legend(loc='best', fontsize=8)
    ax4.grid(True, alpha=0.3)
    
    # -------------------------------------------------------------------------
    # Plot 5: Parametric vs Non-Parametric Comparison
    # -------------------------------------------------------------------------
    ax5 = axes[1, 1]
    
    width = 0.35
    ax5.bar(x - width/2, t_pvals, width, label='Paired T-Test', color='steelblue', alpha=0.7)
    ax5.bar(x + width/2, wilcoxon_pvals, width, label='Wilcoxon', color='coral', alpha=0.7)
    
    ax5.axhline(y=0.05, color='red', linestyle='--', linewidth=2, label='α = 0.05')
    
    ax5.set_xticks(x)
    ax5.set_xticklabels(short_names, fontsize=8)
    ax5.set_ylabel('P-Value', fontsize=10)
    ax5.set_title('T-Test vs Wilcoxon P-Values', fontsize=11, fontweight='bold')
    ax5.legend(loc='best', fontsize=8)
    ax5.grid(True, alpha=0.3, axis='y')
    ax5.set_ylim(0, min(1.0, max(max(t_pvals), max(wilcoxon_pvals)) * 1.2))
    
    # -------------------------------------------------------------------------
    # Plot 6: Summary Table
    # -------------------------------------------------------------------------
    ax6 = axes[1, 2]
    ax6.axis('off')
    
    # Create summary table
    table_data = []
    for s in scenarios:
        r = all_data[s]['results']
        sig = '✓' if r['t_significant'] else '✗'
        table_data.append([
            s.replace('_', ' ').title(),
            f"{r['diff_mean']:.3f}",
            f"{r['t_stat']:.2f}",
            f"{r['t_p']:.4f}",
            f"{r['cohens_d']:.2f}",
            sig
        ])
    
    table = ax6.table(
        cellText=table_data,
        colLabels=['Scenario', 'Mean Δ', 't-stat', 'p-value', "Cohen's d", 'Sig?'],
        cellLoc='center',
        loc='center',
        colWidths=[0.25, 0.12, 0.12, 0.15, 0.15, 0.08]
    )
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1.2, 1.8)
    
    # Color code rows
    for i, s in enumerate(scenarios):
        color = all_data[s]['config'].color
        for j in range(6):
            table[(i+1, j)].set_facecolor(color)
            table[(i+1, j)].set_alpha(0.3)
    
    ax6.set_title('Statistical Summary Table', fontsize=11, fontweight='bold', y=0.95)
    
    fig.suptitle('Cross-Scenario Statistical Comparison',
                fontsize=14, fontweight='bold', y=1.02)
    
    plt.tight_layout()
    
    return fig


def plot_detailed_scenario(
    scenario: str,
    all_data: Dict[str, dict],
    figsize: Tuple[int, int] = (14, 10)
) -> plt.Figure:
    """
    Create detailed visualization for a single scenario.
    """
    data = all_data[scenario]
    config = data['config']
    results = data['results']
    right_li = data['right_hand_li']
    left_li = data['left_hand_li']
    differences = right_li - left_li
    n = len(differences)
    
    fig, axes = plt.subplots(2, 3, figsize=figsize)
    
    # Plot 1: Paired observations
    ax1 = axes[0, 0]
    for i in range(n):
        if differences[i] > 0.05:
            color = '#2ecc71'
        elif differences[i] < -0.05:
            color = '#e74c3c'
        else:
            color = '#95a5a6'
        ax1.plot([0, 1], [left_li[i], right_li[i]], 
                color=color, linewidth=1.5, alpha=0.6, marker='o', markersize=6)
    
    ax1.scatter([0], [np.mean(left_li)], color='blue', s=150, zorder=5, 
               marker='D', edgecolor='black', linewidth=2)
    ax1.scatter([1], [np.mean(right_li)], color='blue', s=150, zorder=5, 
               marker='D', edgecolor='black', linewidth=2)
    
    ax1.axhline(y=0, color='black', linestyle='-', linewidth=1, alpha=0.3)
    ax1.set_xlim(-0.3, 1.3)
    ax1.set_ylim(-1.1, 1.1)
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(['Left Hand', 'Right Hand'], fontsize=11)
    ax1.set_ylabel('Lateralization Index', fontsize=11)
    ax1.set_title('Paired Observations', fontsize=12, fontweight='bold')
    ax1.grid(True, alpha=0.3, axis='y')
    
    # Plot 2: Histogram of differences
    ax2 = axes[0, 1]
    ax2.hist(differences, bins='auto', density=True, alpha=0.7,
            color=config.color, edgecolor='black')
    
    x_range = np.linspace(min(differences) - 0.2, max(differences) + 0.2, 100)
    normal_curve = stats.norm.pdf(x_range, results['diff_mean'], results['diff_std'])
    ax2.plot(x_range, normal_curve, 'r-', linewidth=2, label='Normal fit')
    
    ax2.axvline(x=0, color='black', linestyle='--', linewidth=2, label='Null')
    ax2.axvline(x=results['diff_mean'], color='blue', linestyle='-', linewidth=2,
               label=f'Mean = {results["diff_mean"]:.3f}')
    
    ax2.set_xlabel('Δ LI (Right - Left Hand)', fontsize=11)
    ax2.set_ylabel('Density', fontsize=11)
    ax2.set_title('Distribution of Differences', fontsize=12, fontweight='bold')
    ax2.legend(loc='best')
    ax2.grid(True, alpha=0.3)
    
    # Plot 3: Q-Q Plot
    ax3 = axes[0, 2]
    stats.probplot(differences, dist="norm", plot=ax3)
    ax3.set_title('Q-Q Plot (Normality)', fontsize=12, fontweight='bold')
    ax3.grid(True, alpha=0.3)
    
    # Plot 4: Box plots
    ax4 = axes[1, 0]
    bp = ax4.boxplot([left_li, right_li], labels=['Left Hand', 'Right Hand'],
                    patch_artist=True, widths=0.6)
    
    bp['boxes'][0].set_facecolor('#ff9999')
    bp['boxes'][1].set_facecolor('#99ccff')
    
    for i, y_data in enumerate([left_li, right_li], 1):
        x_jitter = np.random.normal(i, 0.04, size=len(y_data))
        ax4.scatter(x_jitter, y_data, alpha=0.5, color='black', s=20, zorder=3)
    
    ax4.axhline(y=0, color='black', linestyle='--', linewidth=1, alpha=0.5)
    ax4.set_ylabel('Lateralization Index', fontsize=11)
    ax4.set_title('Condition Comparison', fontsize=12, fontweight='bold')
    ax4.grid(True, alpha=0.3, axis='y')
    
    # Plot 5: Effect size visualization
    ax5 = axes[1, 1]
    ax5.barh(['Effect'], [results['cohens_d']], color=config.color, alpha=0.7, height=0.4)
    
    ax5.axvline(x=0, color='black', linewidth=2)
    ax5.axvline(x=0.2, color='green', linestyle='--', alpha=0.5)
    ax5.axvline(x=0.5, color='orange', linestyle='--', alpha=0.5)
    ax5.axvline(x=0.8, color='red', linestyle='--', alpha=0.5)
    ax5.axvline(x=-0.2, color='green', linestyle='--', alpha=0.5)
    ax5.axvline(x=-0.5, color='orange', linestyle='--', alpha=0.5)
    ax5.axvline(x=-0.8, color='red', linestyle='--', alpha=0.5)
    
    ax5.set_xlabel("Cohen's d", fontsize=11)
    ax5.set_title(f"Effect Size: d = {results['cohens_d']:.3f} ({results['effect_interpretation']})",
                 fontsize=12, fontweight='bold')
    ax5.grid(True, alpha=0.3, axis='x')
    
    # Plot 6: Summary statistics
    ax6 = axes[1, 2]
    ax6.axis('off')
    
    sig_t = '✓ Significant' if results['t_significant'] else '✗ Not Significant'
    sig_w = '✓ Significant' if results['wilcoxon_significant'] else '✗ Not Significant'
    norm_status = '✓ Normal' if results['normality_ok'] else '✗ Non-normal'
    
    summary = f"""
══════════════════════════════════════════
           {config.name.upper()}
══════════════════════════════════════════

{config.description}

──────────────────────────────────────────
DESCRIPTIVE STATISTICS
──────────────────────────────────────────
Sample Size:              n = {results['n']}
Mean Difference:          {results['diff_mean']:.4f}
SD of Differences:        {results['diff_std']:.4f}
95% CI:                   [{results['ci_95_lower']:.4f}, {results['ci_95_upper']:.4f}]

──────────────────────────────────────────
NORMALITY (Shapiro-Wilk)
──────────────────────────────────────────
W = {results['shapiro_stat']:.4f}, p = {results['shapiro_p']:.4f}
Status: {norm_status}

──────────────────────────────────────────
PAIRED T-TEST
──────────────────────────────────────────
t({results['n']-1}) = {results['t_stat']:.4f}
p = {results['t_p']:.6f}
Cohen's d = {results['cohens_d']:.4f} ({results['effect_interpretation']})
Result: {sig_t}

──────────────────────────────────────────
WILCOXON SIGNED-RANK TEST
──────────────────────────────────────────
W = {results['wilcoxon_stat']:.4f}
p = {results['wilcoxon_p']:.4f}
Result: {sig_w}
══════════════════════════════════════════
"""
    
    ax6.text(0.02, 0.98, summary, transform=ax6.transAxes, fontsize=9,
            verticalalignment='top', fontfamily='monospace',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    fig.suptitle(f'Detailed Analysis: {config.name}', 
                fontsize=14, fontweight='bold', color=config.color, y=1.02)
    
    plt.tight_layout()
    
    return fig


def print_cross_scenario_summary(all_data: Dict[str, dict]):
    """Print a formatted summary table of all scenarios."""
    
    print("\n" + "=" * 100)
    print("                         CROSS-SCENARIO STATISTICAL COMPARISON")
    print("=" * 100)
    print(f"\n{'Scenario':<20} {'Mean Δ':>10} {'t-stat':>10} {'p-value':>12} {'Cohen d':>10} {'Wilcox p':>12} {'Sig?':>8}")
    print("-" * 100)
    
    for scenario, data in all_data.items():
        r = data['results']
        sig = '✓ Yes' if r['t_significant'] else '✗ No'
        
        print(f"{scenario:<20} {r['diff_mean']:>10.4f} {r['t_stat']:>10.2f} {r['t_p']:>12.6f} "
              f"{r['cohens_d']:>10.2f} {r['wilcoxon_p']:>12.4f} {sig:>8}")
    
    print("=" * 100)
    
    # Summary statistics
    significant_scenarios = sum(1 for d in all_data.values() if d['results']['t_significant'])
    print(f"\nSignificant scenarios (p < 0.05): {significant_scenarios}/{len(all_data)}")
    
    # Effect size summary
    effect_sizes = [d['results']['cohens_d'] for d in all_data.values()]
    print(f"Effect size range: d = {min(effect_sizes):.2f} to {max(effect_sizes):.2f}")
    print("=" * 100 + "\n")


# =============================================================================
# Main Execution
# =============================================================================
if __name__ == "__main__":
    
    print("=" * 80)
    print("     HEMISPHERE LATERALIZATION SCENARIO GENERATOR & STATISTICAL COMPARISON")
    print("=" * 80)
    
    # Parameters
    N_PARTICIPANTS = 25
    SEED = 42
    
    # Select scenarios to compare
    scenarios_to_test = [
        'heavy_left',
        'medium_left',
        'slight_left',
        'bilateral',
        'slight_right',
        'medium_right',
        'heavy_right'
    ]
    
    print(f"\nGenerating data for {len(scenarios_to_test)} scenarios...")
    print(f"Participants per scenario: {N_PARTICIPANTS}")
    print(f"Random seed: {SEED}")
    
    # Generate all scenario data
    all_data = generate_all_scenarios(
        n_participants=N_PARTICIPANTS,
        seed=SEED,
        scenarios=scenarios_to_test
    )
    
    # Print summary
    print_cross_scenario_summary(all_data)
    
    # -------------------------------------------------------------------------
    # Create Visualizations
    # -------------------------------------------------------------------------
    
    print("\nGenerating visualizations...")
    
    # 1. Overview of all scenarios
    fig1 = plot_scenario_overview(all_data, figsize=(18, 8))
    fig1.savefig('hemisphere_scenarios_overview.png', dpi=150, bbox_inches='tight')
    print("  ✓ Saved: hemisphere_scenarios_overview.png")
    
    # 2. Statistical comparison
    fig2 = plot_statistical_comparison(all_data, figsize=(16, 12))
    fig2.savefig('hemisphere_statistical_comparison.png', dpi=150, bbox_inches='tight')
    print("  ✓ Saved: hemisphere_statistical_comparison.png")
    
    # 3. Detailed plots for specific scenarios
    detailed_scenarios = ['heavy_left', 'bilateral', 'heavy_right']
    for scenario in detailed_scenarios:
        fig = plot_detailed_scenario(scenario, all_data)
        filename = f'hemisphere_detailed_{scenario}.png'
        fig.savefig(filename, dpi=150, bbox_inches='tight')
        print(f"  ✓ Saved: {filename}")
        plt.close(fig)
    
    # -------------------------------------------------------------------------
    # Export Data
    # -------------------------------------------------------------------------
    
    print("\nExporting data...")
    
    # Combine all DataFrames
    all_dfs = []
    for scenario, data in all_data.items():
        all_dfs.append(data['df'])
    
    combined_df = pd.concat(all_dfs, ignore_index=True)
    combined_df.to_csv('hemisphere_scenarios_data.csv', index=False)
    print("  ✓ Saved: hemisphere_scenarios_data.csv")
    
    # Export statistical results
    results_data = []
    for scenario, data in all_data.items():
        r = data['results']
        results_data.append({
            'scenario': scenario,
            'n': r['n'],
            'mean_difference': r['diff_mean'],
            'std_difference': r['diff_std'],
            'ci_95_lower': r['ci_95_lower'],
            'ci_95_upper': r['ci_95_upper'],
            't_statistic': r['t_stat'],
            't_p_value': r['t_p'],
            'cohens_d': r['cohens_d'],
            'effect_interpretation': r['effect_interpretation'],
            'wilcoxon_statistic': r['wilcoxon_stat'],
            'wilcoxon_p_value': r['wilcoxon_p'],
            'shapiro_w': r['shapiro_stat'],
            'shapiro_p': r['shapiro_p'],
            'normality_ok': r['normality_ok'],
            't_significant': r['t_significant'],
            'wilcoxon_significant': r['wilcoxon_significant']
        })
    
    results_df = pd.DataFrame(results_data)
    results_df.to_csv('hemisphere_statistical_results.csv', index=False)
    print("  ✓ Saved: hemisphere_statistical_results.csv")
    
    # -------------------------------------------------------------------------
    # Summary
    # -------------------------------------------------------------------------
    
    print("\n" + "=" * 80)
    print("                              COMPLETE!")
    print("=" * 80)
    print("\nGenerated files:")
    print("  Visualizations:")
    print("    - hemisphere_scenarios_overview.png")
    print("    - hemisphere_statistical_comparison.png")
    print("    - hemisphere_detailed_heavy_left.png")
    print("    - hemisphere_detailed_bilateral.png")
    print("    - hemisphere_detailed_heavy_right.png")
    print("  Data:")
    print("    - hemisphere_scenarios_data.csv")
    print("    - hemisphere_statistical_results.csv")
    print("=" * 80)
    
    plt.show()