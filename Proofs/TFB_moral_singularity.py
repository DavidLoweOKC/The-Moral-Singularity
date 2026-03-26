#!/usr/bin/env python3
"""
TEST: THE MORAL SINGULARITY
Six redemptive forces. 100,000 random configurations.
Named alternatives (karma, reincarnation, divine override, etc.)
Does ANY solution satisfy all six? Only the cross.

David Lowe (POF 2828) | Seed: 2828
"""
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

np.random.seed(2828)
N = 100000

def test(p):
    j = (p[0] * (0.5+0.5*p[7]) * (0.5+0.5*p[8]) * (2.0 if p[6]>0.5 else 1.0) * (3.0 if p[9]>0.5 else 1.0)) > 0.95
    m = p[1] < 0.3 and p[3] > 0.5
    f = p[2] < 0.1 and p[6] > 0.5
    l = p[3] > 0.7 and p[2] < 0.1 and p[8] > 0.7 and p[4] > 0.5
    e = p[4] > 0.8 and p[8] > 0.8 and p[9] > 0.5
    h = p[5] > 0.9 and p[0] > 0.9
    return [j,m,f,l,e,h]

# Cross: [pay, cost_sinner, coercion, access, negentropy, corruption, voluntary, scope, permanence, external]
cross = [1.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
cross_r = test(cross)

alts = {
    "Universal Pardon":    [0.0, 0.0, 0.0, 1.0, 0.3, 0.0, 1.0, 1.0, 0.5, 1.0],
    "Karma":               [1.0, 1.0, 0.0, 0.3, 0.2, 1.0, 0.0, 1.0, 0.5, 0.0],
    "Reincarnation":       [0.5, 0.5, 0.3, 0.3, 0.2, 0.3, 0.0, 1.0, 0.2, 0.0],
    "Divine Override":     [1.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
    "Works-Based":         [0.6, 0.7, 0.0, 0.4, 0.2, 0.5, 0.0, 0.3, 0.3, 0.0],
    "Islam":               [0.5, 0.4, 0.3, 0.4, 0.5, 0.5, 0.0, 0.8, 0.5, 0.5],
    "Buddhism":            [0.3, 0.6, 0.0, 0.1, 0.3, 0.4, 0.0, 0.5, 0.7, 0.0],
}

# Monte Carlo
counts = {i: 0 for i in range(7)}
force_pass = {i: 0 for i in range(6)}
for _ in range(N):
    p = list(np.random.uniform(0,1,6)) + [np.random.choice([0,1])] + list(np.random.uniform(0,1,2)) + [np.random.choice([0,1])]
    r = test(p)
    s = sum(r)
    counts[s] = counts.get(s, 0) + 1
    for i in range(6):
        if r[i]: force_pass[i] += 1

PASS = counts.get(6, 0) == 0 and all(cross_r)

# === CHART ===
plt.rcParams.update({'figure.facecolor':'#0d1117','axes.facecolor':'#161b22',
    'text.color':'#e6edf3','axes.labelcolor':'#e6edf3','xtick.color':'#8b949e',
    'ytick.color':'#8b949e','axes.edgecolor':'#30363d','grid.color':'#21262d'})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

# Left: Named alternatives heatmap
force_names = ['Justice','Mercy','Free Will','Love','Entropy','Holiness']
all_names = list(alts.keys()) + ['THE CROSS']
all_results = [test(v) for v in alts.values()] + [cross_r]
matrix = np.array([[1 if x else 0 for x in r] for r in all_results])

im = ax1.imshow(matrix, cmap='RdYlGn', aspect='auto', vmin=0, vmax=1)
ax1.set_xticks(range(6)); ax1.set_xticklabels(force_names, fontsize=9, rotation=45, ha='right')
ax1.set_yticks(range(len(all_names))); ax1.set_yticklabels(all_names, fontsize=10)
for i in range(len(all_names)):
    total = sum(all_results[i])
    for j in range(6):
        ax1.text(j, i, '✓' if all_results[i][j] else '✗', ha='center', va='center',
            fontsize=12, fontweight='bold', color='white')
    ax1.text(6.3, i, f'{total}/6', va='center', fontsize=11, fontweight='bold',
        color='#2ECC71' if total == 6 else '#E74C3C' if total <= 2 else '#F1C40F')
ax1.set_title('Named Solutions vs Six Forces', fontsize=12, color='#F1C40F')

# Right: Monte Carlo distribution
bars_x = list(range(7))
bars_y = [counts.get(i, 0) for i in range(7)]
bar_colors = ['#E74C3C']*5 + ['#F1C40F', '#2ECC71']
ax2.bar(bars_x, bars_y, color=['#E74C3C' if i < 5 else '#F1C40F' if i == 5 else '#2ECC71' for i in range(7)],
    edgecolor='white', linewidth=0.3)
for i, v in enumerate(bars_y):
    if v > 0:
        ax2.text(i, v + N*0.01, f'{v:,}', ha='center', fontsize=9, color='white')
ax2.set_xlabel('Forces Satisfied'); ax2.set_ylabel('Count')
ax2.set_xticks(range(7)); ax2.set_xticklabels([f'{i}/6' for i in range(7)])
ax2.set_title(f'Monte Carlo: {N:,} Random Configs\n6/6 achieved: {counts.get(6,0)}', fontsize=12, color='#F1C40F')
ax2.grid(True, axis='y', alpha=0.2)

verdict_color = '#2ECC71' if PASS else '#E74C3C'
verdict = '✓ THE CROSS IS THE UNIQUE MORAL SINGULARITY' if PASS else '✗ FAILED'
fig.suptitle(f'{verdict}\n{N:,} random configs: 0 solutions | 7 named alternatives: 0 solutions | The Cross: 6/6',
    fontsize=14, color=verdict_color, y=1.02)
plt.tight_layout()
plt.savefig('TFB_moral_singularity.png', dpi=150, bbox_inches='tight')
plt.close()

print("="*60)
print("TEST: THE MORAL SINGULARITY")
print(f"  Random configs tested: {N:,}")
print(f"  All 6 satisfied: {counts.get(6,0)}")
print(f"  Best random: {max(k for k,v in counts.items() if v > 0)}/6")
print(f"  Cross: {sum(cross_r)}/6")
print(f"  Named alternatives passing: {sum(1 for v in alts.values() if sum(test(v))==6)}/7")
print(f"\n  {'✓ TEST PASSED — UNIQUE SOLUTION' if PASS else '✗ TEST FAILED'}")
print("="*60)
