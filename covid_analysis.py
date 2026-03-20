import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

import seaborn as sns

sns.set_style("darkgrid")

df = pd.read_csv("owid-covid-data.csv")


# Select columns
df = df[['date', 'country',
         'new_cases_smoothed',
         'new_deaths_smoothed',
         'total_cases',
         'total_deaths']]

# Fill missing smoothed values
df['new_cases_smoothed'] = df['new_cases_smoothed'].fillna(0)
df['new_deaths_smoothed'] = df['new_deaths_smoothed'].fillna(0)

# Remove rows only where total_cases missing
df = df.dropna(subset=['total_cases'])

# Forward fill cumulative deaths (NEW PANDAS WAY)
df['total_deaths'] = df['total_deaths'].ffill()

# Convert date
df['date'] = pd.to_datetime(df['date'])

# Sort
df = df.sort_values('date')

print(df['date'].min())
print(df['date'].max())
print(len(df))

# Dynamic country input
country_name = input("Enter country name: ").strip().lower()

country = df[df['country'].str.lower() == country_name].copy()

if country.empty:
    print("Country not found. Please check spelling.")
    exit()

# CASES GRAPH
plt.figure(figsize=(12,6))
plt.plot(country['date'], country['total_cases'], color='purple')
plt.title(f"Total COVID Cases Growth in {country_name}")
plt.xlabel("Date")
plt.ylabel("Total Cases")

plt.gca().xaxis.set_major_locator(mdates.YearLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y'))


plt.xticks(rotation=45)
plt.tight_layout()
plt.grid(alpha=0.3)
plt.show()

# DEATHS GRAPH
plt.figure(figsize=(12,6))
plt.plot(country['date'], country['new_deaths_smoothed'], color='red')
plt.title(f"Daily COVID Death Trend in {country_name}")
plt.xlabel("Date")
plt.ylabel("Deaths")

plt.gca().xaxis.set_major_locator(mdates.YearLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y'))

plt.xticks(rotation=45)
plt.tight_layout()
plt.grid(alpha=0.3)
plt.show()

# RECOVERY GRAPH (approx)
country['recovered'] = country['total_cases'] - country['total_deaths']

plt.figure(figsize=(12,6))
plt.plot(country['date'], country['recovered'], color='green')
plt.title(f"COVID Recovery Trend in {country_name}")
plt.xlabel("Date")
plt.ylabel("Recovered")

plt.gca().xaxis.set_major_locator(mdates.YearLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%Y'))

plt.xticks(rotation=45)
plt.tight_layout()
plt.grid(alpha=0.3)
plt.show()