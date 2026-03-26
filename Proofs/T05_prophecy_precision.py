#!/usr/bin/env python3
"""
TEST: PROPHECY PRECISION GROWTH
Does prophetic specificity increase toward the incarnation?
15 messianic prophecies scored for specificity (1-10) against date.
Spearman rank correlation must be significant or the test FAILS.

David Lowe (POF 2828) | Seed: 2828
"""
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

np.random.seed(2828)

prophecies = [
    ("Gen 3:15 — seed crushes serpent", -1400, 1),
    ("Gen 12:3 — nations blessed through Abraham", -2000, 2),
    ("Gen 49:10 — scepter from Judah", -1800, 3),
    ("Deut 18:15 — prophet like Moses", -1400, 3),
    ("2 Sam 7:12-16 — David's throne forever", -1000, 4),
    ("Isa 7:14 — virgin birth", -735, 6),
    ("Micah 5:2 — born in Bethlehem", -735, 7),
    ("Isa 9:6-7 — child born, son given", -735, 7),
    ("Isa 40:3 — voice in wilderness", -700, 6),
    ("Jer 31:15 — weeping in Ramah", -627, 7),
    ("Dan 9:25-26 — 483 years to Messiah", -535, 9),
    ("Zech 9:9 — riding on donkey", -520, 8),
    ("Zech 11:12-13 — 30 silver, potter's field", -520, 9),
    ("Isa 52:13-53:12 — suffering servant", -700, 10),
    ("Psalm 22 — crucifixion details", -1000, 9),
]

dates = np.array([p[1] for p in prophecies])
specs = np.array([p[2] for p in prophecies])
rho, p_val = stats.spearmanr(dates, specs)
slope, intercept, r, p_lin, _ = stats.linregress(dates, specs)
PASS = p_val < 0.05 and rho > 0

# === CHART ===
plt.rcParams.update({'figure.facecolor':'#0d1117','axes.facecolor':'#161b22',
    'text.color':'#e6edf3','axes.labelcolor':'#e6edf3','xtick.color':'#8b949e',
    'ytick.color':'#8b949e','axes.edgecolor':'#30363d','grid.color':'#21262d'})

fig, ax = plt.subplots(figsize=(14, 7))
scatter = ax.scatter(dates, specs, c=specs, cmap='YlOrRd', s=120, zorder=5, edgecolors='white', linewidth=0.8, vmin=0, vmax=10)
ax.plot(dates, intercept + slope*dates, color='#F1C40F', linewidth=2, linestyle='--', alpha=0.7)

for p_item in prophecies:
    if p_item[2] >= 8:
        ax.annotate(p_item[0].split('—')[1].strip()[:25], (p_item[1], p_item[2]),
            textcoords="offset points", xytext=(10, 5), fontsize=7, color='#8b949e')

verdict_color = '#2ECC71' if PASS else '#E74C3C'
verdict = '✓ PROPHECY PRECISION INCREASES — CONFIRMED' if PASS else '✗ FAILED'
ax.set_title(f'Prophecy Precision Growth\n{verdict}\nSpearman ρ = {rho:.3f} | p = {p_val:.4f}',
    fontsize=14, color=verdict_color)
ax.set_xlabel('Date (BCE)'); ax.set_ylabel('Specificity (1-10)')
ax.set_ylim(0, 11); ax.grid(True, alpha=0.2)
plt.colorbar(scatter, label='Specificity')
plt.tight_layout()
plt.savefig('T05_prophecy_precision.png', dpi=150, bbox_inches='tight')
plt.close()

print("="*60)
print("TEST: PROPHECY PRECISION GROWTH")
print(f"  Spearman ρ = {rho:.3f}, p = {p_val:.4f}")
print(f"  Direction: {'INCREASING ↑' if rho > 0 else 'DECREASING ↓'}")
print(f"\n  {'✓ TEST PASSED' if PASS else '✗ TEST FAILED'}")
print("="*60)
