"""
Hyundai Glovis Canada -- Freight Cost & Transit Time Analytics
Chart Type: B -- Freight Cost & Transit Time
Seed: 1199 | Run: 34 | Application #: 340
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1199)
months = np.arange(1, 25)

contract = 2300
seasonal = 560 * np.sin(2 * np.pi * (months + 3) / 12)
noise_cost = rng.normal(0, 85, 24)
freight_cost = contract + seasonal + noise_cost
freight_cost = np.clip(freight_cost, 1200, 3200)

base_tt = 24.0
tt_noise = rng.normal(0, 1.1, 24)
transit_time = base_tt + 3.5 * np.sin(2 * np.pi * (months + 3) / 12) + tt_noise
transit_time = np.clip(transit_time, 18, 32)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor("white"); ax2.set_facecolor("white")

xlabels = [f"M{i}" for i in range(1, 25)]

ax1.bar(months, freight_cost, color=TEAL, alpha=0.75, label="Freight Cost (USD)")
ax1.axhline(contract, color=NAVY, linestyle='--', linewidth=1.2, label=f"Contract Rate ${contract:,}")
ax1.set_title("Freight Cost Variance -- Hyundai Glovis Canada", fontsize=10, color=NAVY, fontweight="bold")
ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Cost (USD)", fontsize=8)
ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
ax1.legend(fontsize=7)
peak_idx = np.argmax(freight_cost); trough_idx = np.argmin(freight_cost)
ax1.annotate(f"Peak M{peak_idx+1}\n${freight_cost[peak_idx]:,.0f}",
    xy=(months[peak_idx], freight_cost[peak_idx]),
    xytext=(months[peak_idx]-3, freight_cost[peak_idx]+120),
    fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))
ax1.annotate(f"Trough M{trough_idx+1}\n${freight_cost[trough_idx]:,.0f}",
    xy=(months[trough_idx], freight_cost[trough_idx]),
    xytext=(months[trough_idx]+1, freight_cost[trough_idx]-200),
    fontsize=7, color=AMBER, arrowprops=dict(arrowstyle="-", color=AMBER))

ax2.plot(months, transit_time, color=NAVY, linewidth=2, marker='s', markersize=3, label="Transit Time (days)")
ax2.axhline(base_tt, color=SLATE, linestyle='--', linewidth=1, label=f"Base {base_tt}d")
ax2.set_title("Transit Time Trend -- 24 Months", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("Transit Time (days)", fontsize=8)
ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7)
ax2.legend(fontsize=7)
tt_peak_idx = np.argmax(transit_time)
ax2.annotate(f"Peak M{tt_peak_idx+1}: {transit_time[tt_peak_idx]:.1f}d",
    xy=(months[tt_peak_idx], transit_time[tt_peak_idx]),
    xytext=(months[tt_peak_idx]-4, transit_time[tt_peak_idx]+1.5),
    fontsize=7, color=AMBER, arrowprops=dict(arrowstyle="-", color=AMBER))

fig.tight_layout(pad=1.5)
fig.savefig("chart_p2.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print(f"chart_p2.png saved | contract=${contract} peak_cost=${freight_cost[peak_idx]:,.0f} trough_cost=${freight_cost[trough_idx]:,.0f}")
print(f"Transit time: base={base_tt}d peak_tt={transit_time[tt_peak_idx]:.1f}d at M{tt_peak_idx+1}")
