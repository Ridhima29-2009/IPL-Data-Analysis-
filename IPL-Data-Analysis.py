import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Player": [
        "Virat", "Rohit", "Gill", "Hardik",
        "KL Rahul", "Surya", "Jaiswal", "Rinku"
    ],
    "Team": [
        "RCB", "MI", "GT", "MI",
        "LSG", "MI", "RR", "KKR"
    ],
    "Matches": [
        14, 14, 13, 12,
        14, 13, 14, 12
    ],
    "Runs": [
        741, 620, 540, 420,
        580, 490, 610, 360
    ],
    "Strike Rate": [
        154.7, 148.3, 145.2, 160.4,
        139.5, 175.8, 151.6, 170.2
    ],
    "Role": [
        "Batsman", "Batsman", "Batsman", "All-rounder",
        "Wicketkeeper", "Batsman", "Batsman", "Finisher"
    ]
}

df = pd.DataFrame(data)

print("IPL Player Statistics Analysis")
print(df)

print("\nHead")
print(df.head())

print("\nTail")
print(df.tail())

print("\nInfo")
df.info()

print("\nDescribe")
print(df.describe())

# Highest and Lowest Runs

Highest_Runs = df["Runs"].max()
print("\nHighest Runs:", Highest_Runs)

Lowest_Runs = df["Runs"].min()
print("\nLowest Runs:", Lowest_Runs)

Highest_Run_Scorer = df.loc[df["Runs"].idxmax()]
print("\nHighest Run Scorer")
print(Highest_Run_Scorer)

Lowest_Run_Scorer = df.loc[df["Runs"].idxmin()]
print("\nLowest Run Scorer")
print(Lowest_Run_Scorer)

# Runs > 500

Players_500 = df[df["Runs"] > 500]
print("\nPlayers with Runs > 500")
print(Players_500)

# MI Players

MI_players = df[df["Team"] == "MI"]
print("\nPlayers from MI")
print(MI_players)

# Groupby

Total_Runs = df.groupby("Team")["Runs"].sum()
print("\nTeam Wise Total Runs")
print(Total_Runs)

Average_Strike_Rate = df.groupby("Team")["Strike Rate"].mean()
print("\nTeam Wise Average Strike Rate")
print(Average_Strike_Rate)

# Value Counts

Total_Players = df["Team"].value_counts()
print("\nPlayers in Each Team")
print(Total_Players)

# Rename

df = df.rename(columns={"Runs": "Total Runs"})

# Insert

df.insert(
    1,
    "Player ID",
    [101,102,103,104,105,106,107,108]
)

# Replace

df["Role"] = df["Role"].replace(
    "Batsman",
    "Top Order Batter"
)

# Unique

print("\nUnique Teams")
print(df["Team"].unique())

# Nunique

print("\nNumber of Unique Roles")
print(df["Role"].nunique())

# Query

print("\nPlayers with Total Runs > 550")
print(df.query("`Total Runs` > 550"))

# Apply

df["Total Runs"] = df["Total Runs"].apply(
    lambda x: x + 10
)

# Map

df["Country"] = df["Player"].map({
    "Virat":"India",
    "Rohit":"India",
    "Gill":"India",
    "Hardik":"India",
    "KL Rahul":"India",
    "Surya":"India",
    "Jaiswal":"India",
    "Rinku":"India"
})

print("\nData After Apply and Map")
print(df)

# Nlargest

print("\nTop 3 Run Scorers")
print(df.nlargest(3, "Total Runs"))

# Nsmallest

print("\nLowest 3 Run Scorers")
print(df.nsmallest(3, "Total Runs"))

# Percentage Contribution

df["Percentage Contribution"] = (
    df["Total Runs"] /
    df["Total Runs"].sum()
) * 100

print("\nPercentage Contribution")
print(df[["Player", "Percentage Contribution"]])

# Sort

df = df.sort_values(
    "Total Runs",
    ascending=False
)

print("\nSorted Data")
print(df)

# Filtering

Players = df[
    (df["Strike Rate"] > 150) &
    (df["Total Runs"] > 500)
]

print("\nPlayers with Strike Rate > 150 AND Total Runs > 500")
print(Players)

# Chart 1

plt.bar(df["Player"], df["Total Runs"])
plt.title("Player VS Total Runs")
plt.xlabel("Player")
plt.ylabel("Total Runs")
plt.show()

# Chart 2

Team_Total_Runs = df.groupby("Team")["Total Runs"].sum()

plt.bar(Team_Total_Runs.index, Team_Total_Runs.values)
plt.title("Team VS Total Runs")
plt.xlabel("Team")
plt.ylabel("Total Runs")
plt.show()