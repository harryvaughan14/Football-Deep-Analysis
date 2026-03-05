from understatapi import UnderstatClient
import pandas as pd

seasons = ["2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023"]
#seasons = ["2014"]
all_data = []

with UnderstatClient() as understat:
    for season in seasons:
        print(f"Fetching season {season}...")
        data = understat.league(league="EPL").get_player_data(season=season)
        df_season = pd.DataFrame(data)
        df_season["season"] = season
        all_data.append(df_season)

# Combine all seasons into one DataFrame
df = pd.concat(all_data, ignore_index=True)

# Sort by season then id
df = df.sort_values(by=["season", "id"], ascending=[True, True])
df = df.reset_index(drop=True)


df["goals_per_game"] = df["goals"].astype(float) / df["games"].astype(float)
df["goals_per_minute"] = df["goals"].astype(float) / df["time"].astype(float)
df["finishing_rating"] = df["goals"].astype(float) / df["xG"].astype(float)
df["assists_per_game"] = df["assists"].astype(float) / df["games"].astype(float)
df["key_passes_per_game"] = df["key_passes"].astype(float) / df["games"].astype(float)

#print(df[df.player_name=='James Milner'])
print(df.shape)
print(df.columns)

df.to_csv(r"C:\Users\harry\OneDrive\Desktop\ranked-by-ratings\epl_players_all_seasons.csv", index=False)