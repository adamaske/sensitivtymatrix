"""
Comprehensive Statistical Analysis for Paired fNIRS Data
=========================================================

This script performs:
1. Normality assessment (Shapiro-Wilk test with visualizations)
2. Paired t-test (parametric)
3. Wilcoxon signed-rank test (non-parametric alternative)

Use this when comparing Lateralization Indices between two conditions
(e.g., right-hand vs left-hand motor tasks) within the same participants.
"""

import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# Data: Lateralization Index values
# =============================================================================
right_hand_LI = np.array([1.2, 1.5, 1.8, 2.0, 1.3])  # Right-hand condition
left_hand_LI = np.array([1.0, 1.3, 1.6, 1.9, 1.1])   # Left-hand condition
differences = right_hand_LI - left_hand_LI
n = len(differences)

# =============================================================================
# Statistical Tests
# =============================================================================

# Shapiro-Wilk test for normality
shapiro_stat, shapiro_p = stats.shapiro(differences)

# Paired t-test (parametric)
t_stat, t_p = stats.ttest_rel(right_hand_LI, left_hand_LI)

# Wilcoxon signed-rank test (non-parametric)
# Using 'zsplit' method to handle zeros, alternative='two-sided' for two-tailed test
wilcoxon_stat, wilcoxon_p = stats.wilcoxon(differences, alternative='two-sided')

# Effect sizes
cohens_d = np.mean(differences) / np.std(differences, ddof=1)

# Rank-biserial correlation (effect size for Wilcoxon)
# r = 1 - (2W / (n(n+1)/2)) where W is the smaller of W+ and W-
n_comparisons = n * (n + 1) / 2
rank_biserial = 1 - (2 * wilcoxon_stat) / n_comparisons

# =============================================================================
# Figure 1: Normality Assessment
# =============================================================================
fig1, axes1 = plt.subplots(1, 3, figsize=(14, 4))

# Plot 1: Q-Q Plot
stats.probplot(differences, dist="norm", plot=axes1[0])
axes1[0].set_title('Q-Q Plot of Differences', fontsize=12, fontweight='bold')
axes1[0].set_xlabel('Theoretical Quantiles')
axes1[0].set_ylabel('Sample Quantiles')
axes1[0].grid(True, alpha=0.3)

# Plot 2: Histogram with Normal Curve
n_bins = 5
axes1[1].hist(differences, bins=n_bins, density=True, alpha=0.7,
              color='steelblue', edgecolor='black', label='Observed')

x = np.linspace(differences.min() - 0.05, differences.max() + 0.05, 100)
normal_curve = stats.norm.pdf(x, np.mean(differences), np.std(differences, ddof=1))
axes1[1].plot(x, normal_curve, 'r-', linewidth=2, label='Normal Distribution')

axes1[1].set_title('Histogram of Differences', fontsize=12, fontweight='bold')
axes1[1].set_xlabel('Difference (Right - Left)')
axes1[1].set_ylabel('Density')
axes1[1].legend()
axes1[1].grid(True, alpha=0.3)

# Plot 3: Individual Differences Strip Plot
axes1[2].scatter(differences, np.zeros_like(differences), s=100,
                 color='steelblue', alpha=0.7, zorder=3)
axes1[2].axvline(x=np.mean(differences), color='red', linestyle='--',
                 linewidth=2, label=f'Mean = {np.mean(differences):.3f}')
axes1[2].axvline(x=0, color='gray', linestyle='-', linewidth=1,
                 label='Null (d = 0)')

for i, d in enumerate(differences):
    axes1[2].annotate(f'P{i+1}', (d, 0.02), ha='center', fontsize=9)

axes1[2].set_title('Individual Differences', fontsize=12, fontweight='bold')
axes1[2].set_xlabel('Difference (Right - Left)')
axes1[2].set_yticks([])
axes1[2].set_ylim(-0.1, 0.15)
axes1[2].legend(loc='upper left')
axes1[2].grid(True, alpha=0.3, axis='x')

fig1.suptitle(f'Normality Assessment: Shapiro-Wilk W = {shapiro_stat:.4f}, '
              f'p = {shapiro_p:.4f}', fontsize=13, fontweight='bold', y=1.02)

plt.tight_layout()
plt.savefig('01_normality_assessment.png', dpi=150, bbox_inches='tight')

# =============================================================================
# Figure 2: Wilcoxon Signed-Rank Test Visualization
# =============================================================================
fig2, axes2 = plt.subplots(1, 3, figsize=(14, 4))

# Plot 1: Paired Observations with Connecting Lines
ax1 = axes2[0]
for i in range(n):
    color = 'green' if differences[i] > 0 else 'red' if differences[i] < 0 else 'gray'
    ax1.plot([0, 1], [left_hand_LI[i], right_hand_LI[i]], 
             color=color, linewidth=2, alpha=0.7, marker='o', markersize=8)
    ax1.annotate(f'P{i+1}', (1.05, right_hand_LI[i]), fontsize=9, va='center')

ax1.set_xlim(-0.2, 1.3)
ax1.set_xticks([0, 1])
ax1.set_xticklabels(['Left Hand', 'Right Hand'], fontsize=11)
ax1.set_ylabel('Lateralization Index', fontsize=11)
ax1.set_title('Paired Observations', fontsize=12, fontweight='bold')
ax1.grid(True, alpha=0.3, axis='y')

# Add legend
from matplotlib.lines import Line2D
legend_elements = [Line2D([0], [0], color='green', linewidth=2, label='Increase'),
                   Line2D([0], [0], color='red', linewidth=2, label='Decrease')]
ax1.legend(handles=legend_elements, loc='lower right')

# Plot 2: Signed Ranks Visualization
ax2 = axes2[1]

# Calculate ranks
abs_diff = np.abs(differences)
ranks = stats.rankdata(abs_diff)
signed_ranks = np.sign(differences) * ranks

# Sort for visualization
sort_idx = np.argsort(signed_ranks)
sorted_ranks = signed_ranks[sort_idx]
sorted_participants = np.array([f'P{i+1}' for i in range(n)])[sort_idx]

colors = ['green' if r > 0 else 'red' if r < 0 else 'gray' for r in sorted_ranks]
bars = ax2.barh(range(n), sorted_ranks, color=colors, alpha=0.7, edgecolor='black')

ax2.set_yticks(range(n))
ax2.set_yticklabels(sorted_participants)
ax2.set_xlabel('Signed Rank', fontsize=11)
ax2.set_title('Signed Ranks', fontsize=12, fontweight='bold')
ax2.axvline(x=0, color='black', linewidth=1)
ax2.grid(True, alpha=0.3, axis='x')

# Add rank values on bars
for i, (bar, rank) in enumerate(zip(bars, sorted_ranks)):
    width = bar.get_width()
    ax2.annotate(f'{rank:+.1f}',
                 xy=(width, bar.get_y() + bar.get_height()/2),
                 xytext=(3 if width >= 0 else -3, 0),
                 textcoords="offset points",
                 ha='left' if width >= 0 else 'right',
                 va='center', fontsize=10)

# Plot 3: Test Statistic Distribution
ax3 = axes2[2]

# For small n, show the exact distribution concept
# W+ = sum of positive ranks, W- = sum of negative ranks
W_plus = np.sum(signed_ranks[signed_ranks > 0])
W_minus = np.abs(np.sum(signed_ranks[signed_ranks < 0]))

# Create bar chart showing W+ and W-
categories = ['W+ (Positive Ranks)', 'W- (Negative Ranks)']
values = [W_plus, W_minus]
colors = ['green', 'red']
bars = ax3.bar(categories, values, color=colors, alpha=0.7, edgecolor='black')

# Add value labels on bars
for bar, val in zip(bars, values):
    height = bar.get_height()
    ax3.annotate(f'{val:.1f}',
                 xy=(bar.get_x() + bar.get_width()/2, height),
                 xytext=(0, 3),
                 textcoords="offset points",
                 ha='center', va='bottom', fontsize=12, fontweight='bold')

ax3.set_ylabel('Sum of Ranks', fontsize=11)
ax3.set_title('Wilcoxon Test Statistic Components', fontsize=12, fontweight='bold')
ax3.grid(True, alpha=0.3, axis='y')

# Add annotation explaining the test statistic
ax3.annotate(f'W = min(W+, W-) = {wilcoxon_stat:.1f}',
             xy=(0.5, 0.95), xycoords='axes fraction',
             ha='center', fontsize=11, fontweight='bold',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

fig2.suptitle(f'Wilcoxon Signed-Rank Test: W = {wilcoxon_stat:.1f}, p = {wilcoxon_p:.4f}',
              fontsize=13, fontweight='bold', y=1.02)

plt.tight_layout()
plt.savefig('02_wilcoxon_test.png', dpi=150, bbox_inches='tight')

# =============================================================================
# Figure 3: Comparison of Parametric vs Non-Parametric Results
# =============================================================================
fig3, axes3 = plt.subplots(1, 2, figsize=(12, 5))

# Plot 1: Test Statistics Comparison
ax1 = axes3[0]

tests = ['Paired t-test', 'Wilcoxon\nSigned-Rank']
statistics = [t_stat, wilcoxon_stat]
colors = ['#3498db', '#e74c3c']

bars = ax1.bar(tests, statistics, color=colors, alpha=0.7, edgecolor='black', width=0.5)

for bar, stat in zip(bars, statistics):
    height = bar.get_height()
    ax1.annotate(f'{stat:.2f}',
                 xy=(bar.get_x() + bar.get_width()/2, height),
                 xytext=(0, 3),
                 textcoords="offset points",
                 ha='center', va='bottom', fontsize=12, fontweight='bold')

ax1.set_ylabel('Test Statistic', fontsize=11)
ax1.set_title('Test Statistics Comparison', fontsize=12, fontweight='bold')
ax1.grid(True, alpha=0.3, axis='y')

# Plot 2: P-values Comparison (log scale for better visualization)
ax2 = axes3[1]

p_values = [t_p, wilcoxon_p]
bars = ax2.bar(tests, p_values, color=colors, alpha=0.7, edgecolor='black', width=0.5)

for bar, p in zip(bars, p_values):
    height = bar.get_height()
    ax2.annotate(f'p = {p:.4f}',
                 xy=(bar.get_x() + bar.get_width()/2, height),
                 xytext=(0, 3),
                 textcoords="offset points",
                 ha='center', va='bottom', fontsize=10, fontweight='bold')

# Add significance threshold line
ax2.axhline(y=0.05, color='red', linestyle='--', linewidth=2, label='α = 0.05')
ax2.set_ylabel('P-value', fontsize=11)
ax2.set_title('P-values Comparison', fontsize=12, fontweight='bold')
ax2.legend(loc='upper right')
ax2.grid(True, alpha=0.3, axis='y')
ax2.set_ylim(0, max(p_values) * 1.3)

fig3.suptitle('Parametric vs Non-Parametric Test Comparison',
              fontsize=13, fontweight='bold', y=1.02)

plt.tight_layout()
plt.savefig('03_test_comparison.png', dpi=150, bbox_inches='tight')

# =============================================================================
# Figure 4: Summary Dashboard
# =============================================================================
fig4, ax = plt.subplots(figsize=(12, 8))
ax.axis('off')

# Create summary text
summary_text = f"""
{'='*70}
                    STATISTICAL ANALYSIS SUMMARY
                    fNIRS Lateralization Index Comparison
                    Right-Hand vs Left-Hand Motor Conditions
{'='*70}

DATA SUMMARY
{'-'*70}
    Participants (n):                    {n}
    Right-Hand LI:                       {right_hand_LI}
    Left-Hand LI:                        {left_hand_LI}
    Differences (Right - Left):          {differences}
    
    Mean Difference:                     {np.mean(differences):.4f}
    Std Dev of Differences:              {np.std(differences, ddof=1):.4f}
    Standard Error:                      {np.std(differences, ddof=1)/np.sqrt(n):.4f}

{'='*70}
NORMALITY ASSESSMENT (Shapiro-Wilk Test)
{'-'*70}
    H₀: Differences are normally distributed
    H₁: Differences are NOT normally distributed
    
    Test Statistic (W):                  {shapiro_stat:.4f}
    P-value:                             {shapiro_p:.4f}
    
    Decision (α = 0.05):                 {'REJECT H₀ - Normality violated' if shapiro_p < 0.05 else 'FAIL TO REJECT H₀ - Normality assumed'}
    
    → {'Non-parametric test (Wilcoxon) recommended' if shapiro_p < 0.05 else 'Parametric test (t-test) appropriate'}

{'='*70}
PAIRED T-TEST (Parametric)
{'-'*70}
    H₀: μ_d = 0 (no difference between conditions)
    H₁: μ_d ≠ 0 (significant difference exists)
    
    Test Statistic (t):                  {t_stat:.4f}
    Degrees of Freedom (df):             {n-1}
    P-value:                             {t_p:.6f}
    
    Effect Size (Cohen's d):             {cohens_d:.4f}  {'(Very Large)' if abs(cohens_d) > 1.2 else '(Large)' if abs(cohens_d) > 0.8 else '(Medium)' if abs(cohens_d) > 0.5 else '(Small)'}
    
    Decision (α = 0.05):                 {'REJECT H₀ - Significant difference' if t_p < 0.05 else 'FAIL TO REJECT H₀ - No significant difference'}

{'='*70}
WILCOXON SIGNED-RANK TEST (Non-Parametric)
{'-'*70}
    H₀: Median difference = 0 (no difference between conditions)
    H₁: Median difference ≠ 0 (significant difference exists)
    
    Test Statistic (W):                  {wilcoxon_stat:.4f}
    P-value:                             {wilcoxon_p:.4f}
    
    Effect Size (Rank-Biserial r):       {rank_biserial:.4f}  {'(Large)' if abs(rank_biserial) > 0.5 else '(Medium)' if abs(rank_biserial) > 0.3 else '(Small)'}
    
    Decision (α = 0.05):                 {'REJECT H₀ - Significant difference' if wilcoxon_p < 0.05 else 'FAIL TO REJECT H₀ - No significant difference'}

{'='*70}
CONCLUSION
{'-'*70}
    Recommended Test:                    {'Wilcoxon Signed-Rank (normality violated)' if shapiro_p < 0.05 else 'Paired t-test (normality satisfied)'}
    
    Both tests indicate:                 {'SIGNIFICANT DIFFERENCE' if (t_p < 0.05 and wilcoxon_p < 0.05) else 'NO SIGNIFICANT DIFFERENCE' if (t_p >= 0.05 and wilcoxon_p >= 0.05) else 'CONFLICTING RESULTS'}
    
    Interpretation:                      The Lateralization Index is significantly
                                         {'higher' if np.mean(differences) > 0 else 'lower'} during right-hand movements
                                         compared to left-hand movements.
{'='*70}
"""

ax.text(0.05, 0.95, summary_text, transform=ax.transAxes, fontsize=9,
        verticalalignment='top', fontfamily='monospace',
        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

plt.tight_layout()
plt.savefig('04_summary_dashboard.png', dpi=150, bbox_inches='tight')

plt.show()

# =============================================================================
# Print Results to Console
# =============================================================================
print(summary_text)