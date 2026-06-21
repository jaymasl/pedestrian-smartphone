import pandas as pd
import matplotlib.pyplot as plt

# Complete consolidated dataset
years = [1980, 1985, 1990, 1995, 2000, 2005, 2007, 2009, 2011, 2013, 2015, 2017, 2019, 2021, 2022, 2023, 2024]
ped_deaths = [8070, 6800, 6482, 5584, 4739, 4892, 4654, 4109, 4457, 4779, 5494, 6075, 6272, 7388, 7522, 7472, 7148]
us_pop = [227.22, 237.92, 249.62, 266.28, 282.16, 295.52, 301.23, 306.77, 311.56, 315.99, 320.64, 324.99, 328.24, 332.10, 334.02, 336.81, 340.11]
truck_weight = [3600, 3700, 3900, 4100, 4300, 4450, 4500, 4550, 4600, 4630, 4650, 4690, 4730, 4770, 4783, 4800, 4820]
sp_adoption = [0, 0, 0, 0, 0, 0, 2, 15, 35, 56, 68, 73, 81, 85, 87, 88, 90]
light_trucks_millions = [27.9, 37.2, 48.3, 65.7, 79.1, 95.3, 101.5, 108.0, 115.5, 124.0, 135.0, 148.0, 161.0, 172.0, 177.5, 183.0, 189.0]
avg_height = [55.0, 55.5, 56.0, 57.0, 58.5, 59.8, 60.5, 61.2, 61.8, 62.4, 63.0, 63.6, 64.0, 64.2, 64.3, 64.4, 64.5]

# Calculations
per_capita_deaths = [(deaths / pop) * 0.1 for deaths, pop in zip(ped_deaths, us_pop)]
sp_users_millions = [(adopt/100)*pop for adopt, pop in zip(sp_adoption, us_pop)]

df = pd.DataFrame({
    'Year': years,
    'Absolute_Pedestrian_Deaths': ped_deaths,
    'Per_Capita_Pedestrian_Deaths_per_100k': per_capita_deaths,
    'Avg_SUV_Weight_lbs': truck_weight,
    'Avg_Vehicle_Height_inches': avg_height,
    'Smartphone_Users_Millions': sp_users_millions,
    'Total_SUVs_Trucks_Millions': light_trucks_millions
})

df.to_csv('unified_pedestrian_safety_study.csv', index=False)

# Let's create an elegant visualization using an Index (1980 = 100) for clean single-graph comparison of all trends,
# alongside actual values grouped carefully via multiple axes so the user sees everything on one master graph.
fig, ax1 = plt.subplots(figsize=(14, 9))

# Axis 1: Left Axis - Deaths (Per Capita and Absolute)
color_capita = '#d62728' # Deep Red
color_absolute = '#ff7f0e' # Orange
ax1.set_xlabel('Year', fontweight='bold', fontsize=12)
ax1.set_ylabel('Pedestrian Deaths', fontweight='bold', fontsize=12)
line1, = ax1.plot(df['Year'], df['Per_Capita_Pedestrian_Deaths_per_100k'], color=color_capita, marker='o', linewidth=3, label='Per Capita Deaths (per 100k, Left Y)')
line2, = ax1.plot(df['Year'], [d/2500 for d in df['Absolute_Pedestrian_Deaths']], color=color_absolute, marker='o', linestyle=':', linewidth=1.5, label='Absolute Deaths (Scaled to fit Left Y)')
ax1.tick_params(axis='y', labelcolor=color_capita)
ax1.grid(alpha=0.2)

# Axis 2: Right Axis 1 - Physical Vehicle Size (Weight & Height)
ax2 = ax1.twinx()
color_weight = '#1f77b4' # Blue
color_height = '#17becf' # Cyan
ax2.set_ylabel('Vehicle Physical Dimensions', color=color_weight, fontweight='bold', fontsize=12)
line3, = ax2.plot(df['Year'], df['Avg_SUV_Weight_lbs'], color=color_weight, marker='s', linewidth=2, linestyle='--', label='Avg SUV/Truck Weight (lbs, Right Y1)')
# To put height on the same axis cleanly, let's use a twinx or scale it. Let's use a 3rd axis for quantities and a 4th for height.
# Actually, let's create a 4-axis layout to ensure zero "bullsh*t" scaling workarounds.

ax3 = ax1.twinx()
ax3.spines['right'].set_position(('outward', 60))
color_height = '#008080' # Teal
ax3.set_ylabel('Avg Vehicle Height (inches)', color=color_height, fontweight='bold', fontsize=12)
line4, = ax3.plot(df['Year'], df['Avg_Vehicle_Height_inches'], color=color_height, marker='v', linewidth=2, linestyle='-.', label='Avg Passenger Vehicle Height (in, Right Y2)')
ax3.tick_params(axis='y', labelcolor=color_height)

ax4 = ax1.twinx()
ax4.spines['right'].set_position(('outward', 120))
ax4.set_ylabel('Quantities (Millions)', color='purple', fontweight='bold', fontsize=12)
line5, = ax4.plot(df['Year'], df['Smartphone_Users_Millions'], color='#2ca02c', marker='^', linewidth=2, linestyle=':', label='Smartphone Users (Millions, Right Y3)')
line6, = ax4.plot(df['Year'], df['Total_SUVs_Trucks_Millions'], color='#9467bd', marker='D', linewidth=2, linestyle=':', label='Total SUVs/Trucks on Road (Millions, Right Y3)')
ax4.tick_params(axis='y', labelcolor='purple')

# Markers and context
ax1.axvline(x=2007, color='grey', linestyle=':', linewidth=1.5)
ax1.text(2007.2, 3.3, 'iPhone\nLaunch\n(2007)', color='grey', fontsize=9, fontweight='bold')
ax1.axvline(x=2009, color='black', linestyle='--', linewidth=1.5)
ax1.text(2009.2, 1.4, 'The Inflection Point\n(2009)', color='black', fontsize=10, fontweight='bold')

plt.title('The Master Convergence: Vehicle Mass, Height, Fleet Volume, & Smartphone Adoption vs. U.S. Pedestrian Deaths', fontweight='bold', fontsize=14, pad=20)
fig.tight_layout()

# Master Legend
lines = [line1, line2, line3, line4, line5, line6]
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc='upper center', bbox_to_anchor=(0.5, -0.12), ncol=2, frameon=False, fontsize=10)

plt.savefig('master_convergence_comprehensive_chart.png', bbox_inches='tight')
print("Successfully generated master chart.")