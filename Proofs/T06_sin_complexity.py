#!/usr/bin/env python3
"""
TEST: SIN COMPLEXITY CURVE
Does adversary sophistication increase with preparation level?
12 sin patterns scored for complexity (1-10) against date.
The KILL SHOT of the test suite.

David Lowe (POF 2828) | Seed: 2828
"""
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

np.random.seed(2828)

sins = [
    ("Raw violence", -3000, 1, "Pre-flood: entropy unrestrained"),
    ("Organized rebellion", -2200, 2, "Babel: collective pride"),
    ("Relational corruption", -1800, 2, "Patriarchs: deception, favoritism"),
    ("Systemic oppression", -1446, 3, "Egypt: institutional evil"),
    ("Syncretism", -1445, 3, "Golden calf: mixing systems"),
    ("Cyclical apostasy", -1200, 4, "Judges: patterned rebellion"),
    ("Political capture", -900, 5, "Monarchy: religion weaponized for power"),
    ("Structural hypocrisy", -750, 6, "Prophets: ritual without justice"),
    ("Multi-domain collapse", -586, 7, "Exile: systemic corruption"),
    ("Legalism", -400, 7, "Post-exile: law against its purpose"),
    ("System vs Creator", 30, 9, "Pharisees: God's system rejects God"),
    ("Doctrinal corruption", 100, 8, "Heresies: truth mixed with poison"),
]

dates = np.array([s[1] for s in sins])
complexity = np.array([s[2] for s in sins])
rho, p_val = stats.spearmanr(dates, complexity)
slope, intercept, r, p_lin, _ = stats.linregress(dates, complexity)
PASS = p_val < 0.001 and rho > 0.9

# === CHART ===
plt.rcParams.update({'figure.facecolor':'#0d1117','axes.facecolor':'#161b22',
    'text.color':'#e6edf3','axes.labelcolor':'#e6edf3','xtick.color':'#8b949e',
    'ytick.color':'#8b949e','axes.edgecolor':'#30363d','grid.color':'#21262d'})

fig, ax = plt.subplots(figsize=(14, 7))
scatter = ax.scatter(dates, complexity, c=complexity, cmap='Reds', s=150, zorder=5,
    edgecolors='white', linewidth=0.8, vmin=0, vmax=10)
ax.plot(dates, intercept + slope*dates, color='#E74C3C', linewidth=2.5)

for s_item in sins:
    ax.annotate(s_item[0], (s_item[1], s_item[2]),
        textcoords="offset points", xytext=(10, 5), fontsize=7, color='#8b949e')

verdict_color = '#2ECC71' if PASS else '#E74C3C'
verdict = '✓ ADVERSARY TRACKS P(t) — CONFIRMED' if PASS else '✗ FAILED'
ax.set_title(f'Sin Complexity Curve — The Adversary Upgrades\n{verdict}\n'
    f'Spearman ρ = {rho:.3f} | p = {p_val:.2e} | R² = {r**2:.3f}',
    fontsize=14, color=verdict_color)
ax.set_xlabel('Date (BCE/CE)'); ax.set_ylabel('Complexity (1-10)')
ax.set_ylim(0, 11); ax.grid(True, alpha=0.2)
plt.tight_layout()
plt.savefig('T06_sin_complexity.png', dpi=150, bbox_inches='tight')
plt.close()

print("="*60)
print("TEST: SIN COMPLEXITY CURVE")
print(f"  Spearman ρ = {rho:.3f}")
print(f"  p = {p_val:.2e}")
print(f"  R² = {r**2:.3f}")
print(f"\n  {'✓ TEST PASSED — KILL SHOT' if PASS else '✗ TEST FAILED'}")
print("="*60)
