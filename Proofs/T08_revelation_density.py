#!/usr/bin/env python3
"""
TEST: REVELATION DENSITY S-CURVE
Do cumulative new theological concepts follow an S-curve?
10 periods scored for novel concept count.
S-curve fit R² must exceed 0.90 or the test FAILS.

David Lowe (POF 2828) | Seed: 2828
"""
import numpy as np
from scipy.optimize import curve_fit
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

np.random.seed(2828)

periods = [
    ("Pre-Abraham", -2500, 3), ("Patriarchs", -1900, 4), ("Mosaic", -1300, 12),
    ("Monarchy/Wisdom", -900, 8), ("Pre-exile Prophets", -730, 10),
    ("Exile/Post-exile", -550, 8), ("Intertestamental", -200, 4),
    ("Jesus' Teaching", 30, 15), ("Apostolic", 60, 18), ("Johannine", 90, 6),
]

dates = np.array([p[1] for p in periods])
concepts = np.array([p[2] for p in periods])
cumulative = np.cumsum(concepts)

def logistic(x, L, k, x0, b):
    return L / (1 + np.exp(-k * (x - x0))) + b

popt, _ = curve_fit(logistic, dates, cumulative, p0=[90, 0.005, -100, 0], maxfev=10000)
fitted = logistic(dates, *popt)
ss_res = np.sum((cumulative - fitted)**2)
ss_tot = np.sum((cumulative - np.mean(cumulative))**2)
r2 = 1 - ss_res / ss_tot
PASS = r2 > 0.90

# === CHART ===
plt.rcParams.update({'figure.facecolor':'#0d1117','axes.facecolor':'#161b22',
    'text.color':'#e6edf3','axes.labelcolor':'#e6edf3','xtick.color':'#8b949e',
    'ytick.color':'#8b949e','axes.edgecolor':'#30363d','grid.color':'#21262d'})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

# Left: per-period bars
bar_colors = ['#E74C3C' if c >= 15 else '#F1C40F' if c >= 10 else '#3498DB' for c in concepts]
ax1.barh(range(len(periods)), concepts, color=bar_colors, edgecolor='white', linewidth=0.3)
ax1.set_yticks(range(len(periods)))
ax1.set_yticklabels([p[0] for p in periods], fontsize=9)
for i, c in enumerate(concepts):
    ax1.text(c + 0.3, i, str(c), va='center', fontsize=9, color='white')
ax1.set_xlabel('New Concepts'); ax1.set_title('Per-Period New Concepts', fontsize=12, color='#F1C40F')
ax1.invert_yaxis(); ax1.grid(True, axis='x', alpha=0.2)

# Right: cumulative S-curve
t_smooth = np.linspace(-2600, 150, 300)
ax2.scatter(dates, cumulative, c='#F1C40F', s=100, zorder=5, edgecolors='white', linewidth=0.8)
ax2.plot(t_smooth, logistic(t_smooth, *popt), color='#2ECC71', linewidth=2.5, label=f'S-curve R²={r2:.3f}')
for i, p_item in enumerate(periods):
    if cumulative[i] in [19, 64, 82, 88]:
        ax2.annotate(p_item[0], (dates[i], cumulative[i]),
            textcoords="offset points", xytext=(10, 5), fontsize=7, color='#8b949e')
ax2.set_xlabel('Date (BCE/CE)'); ax2.set_ylabel('Cumulative Concepts')
ax2.legend(fontsize=10); ax2.grid(True, alpha=0.2)

verdict_color = '#2ECC71' if PASS else '#E74C3C'
verdict = '✓ S-CURVE CONFIRMED' if PASS else '✗ FAILED'
fig.suptitle(f'Revelation Density — {verdict} — R² = {r2:.4f}', fontsize=14, color=verdict_color, y=1.02)
plt.tight_layout()
plt.savefig('T08_revelation_density.png', dpi=150, bbox_inches='tight')
plt.close()

print("="*60)
print("TEST: REVELATION DENSITY S-CURVE")
print(f"  S-curve R² = {r2:.4f}")
print(f"  Total concepts: {cumulative[-1]}")
print(f"  Peak period: Apostolic ({concepts[-2]} new concepts)")
print(f"\n  {'✓ TEST PASSED' if PASS else '✗ TEST FAILED'}")
print("="*60)
