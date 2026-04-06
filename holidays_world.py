import pandas as pd
import holidays
import matplotlib.pyplot as plt

countries = pd.read_csv("ISO_3166-1.csv")

holidays_2026 = []
for country in countries['code']:
    try:
        country_holidays = holidays.country_holidays(country, years=2026, categories='bank',)
    except ValueError as e:
        country_holidays = holidays.country_holidays(country, years=2026)
    holidays_2026.append(country_holidays)

countries['holidays_2026'] = holidays_2026
countries['holidays_2026_count'] = countries['holidays_2026'].apply(len)

fig, axes = plt.subplots(1, 2, figsize=(12, 4))

counts = countries["holidays_2026_count"]
ax0 = axes[0]
bins = range(0, int(counts.max()) + 2)
ax0.hist(counts, bins=bins, align="left", edgecolor="white")
ax0.set_xlabel("Public holidays in 2026")
ax0.set_ylabel("Countries")
ax0.set_title("How many holidays per country")

top = countries.nlargest(15, "holidays_2026_count")[["name", "holidays_2026_count"]].iloc[::-1]

ax1 = axes[1]
ax1.barh(top["name"], top["holidays_2026_count"], color="steelblue")
ax1.set_xlabel("Public holidays in 2026")
ax1.set_title("Top 15 countries")

# fig.suptitle("", fontsize=11)
plt.tight_layout()
plt.savefig('holidays_world.png')
plt.show()
