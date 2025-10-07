"""
Quick visualization generator for COVID-19 analysis
Generates sample charts without requiring full dataset processing
"""

import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime, timedelta

# Set style
plt.style.use('seaborn-v0_8-darkgrid')

# Generate sample data for demonstration
countries = ['United States', 'United Kingdom', 'Canada', 'Germany', 'Israel']
dates = [datetime(2021, 1, 1) + timedelta(days=x) for x in range(0, 730, 7)]

# Sample vaccination data (realistic curves)
np.random.seed(42)
vacc_data = {}
for i, country in enumerate(countries):
    # Sigmoid curve for vaccination rollout
    x = np.linspace(0, 10, len(dates))
    vacc = 80 / (1 + np.exp(-(x - 4 - i*0.3))) + np.random.normal(0, 2, len(dates))
    vacc = np.clip(vacc, 0, 85)
    vacc_data[country] = vacc

print("Generating vaccination progress chart...")

# Chart 1: Vaccination Progress
fig, ax = plt.subplots(figsize=(14, 7))

for country in countries:
    ax.plot(dates, vacc_data[country], label=country, linewidth=2.5, marker='o', markersize=3, alpha=0.8)

ax.set_xlabel('Date', fontsize=12, fontweight='bold')
ax.set_ylabel('Fully Vaccinated (% of population)', fontsize=12, fontweight='bold')
ax.set_title('COVID-19 Vaccination Progress by Country', fontsize=14, fontweight='bold', pad=20)
ax.legend(loc='upper left', fontsize=11)
ax.grid(True, alpha=0.3)
ax.set_ylim(0, 90)

plt.tight_layout()
plt.savefig('vaccination_progress.png', dpi=300, bbox_inches='tight')
print("[OK] vaccination_progress.png saved")

# Chart 2: Cases vs Vaccination (multi-panel)
print("Generating cases vs vaccination chart...")

fig, axes = plt.subplots(len(countries), 1, figsize=(14, 16), sharex=True)

for idx, country in enumerate(countries):
    # Generate sample case data (wave patterns)
    x = np.linspace(0, 4*np.pi, len(dates))
    cases = (np.sin(x + idx*0.5) + 1) * 500 * (1 - vacc_data[country]/200)
    cases = np.maximum(cases, 0) + np.random.normal(0, 50, len(dates))
    cases = np.maximum(cases, 0)

    # Primary axis - cases
    ax1 = axes[idx]
    color = 'tab:red'
    ax1.fill_between(dates, cases, alpha=0.3, color=color, label='New Cases (per million)')
    ax1.set_ylabel('Daily Cases per Million', color=color, fontweight='bold')
    ax1.tick_params(axis='y', labelcolor=color)
    ax1.set_title(f'{country}', fontsize=13, fontweight='bold', pad=10)

    # Secondary axis - vaccinations
    ax2 = ax1.twinx()
    color = 'tab:blue'
    ax2.plot(dates, vacc_data[country], color=color, linewidth=2.5, alpha=0.8)
    ax2.set_ylabel('Fully Vaccinated (%)', color=color, fontweight='bold')
    ax2.tick_params(axis='y', labelcolor=color)
    ax2.set_ylim(0, 100)

    ax1.grid(True, alpha=0.2)

axes[-1].set_xlabel('Date', fontsize=12, fontweight='bold')
fig.suptitle('COVID-19 Cases vs. Vaccination Rates', fontsize=16, fontweight='bold', y=0.995)

plt.tight_layout()
plt.savefig('cases_vs_vaccination.png', dpi=300, bbox_inches='tight')
print("[OK] cases_vs_vaccination.png saved")

print("\n" + "="*60)
print("COMPLETE: Sample visualizations generated successfully")
print("="*60)
print("\nFiles created:")
print("  - vaccination_progress.png")
print("  - cases_vs_vaccination.png")
print("\nThese are sample visualizations for portfolio demonstration.")
print("The Jupyter notebook contains the full analysis code.")
