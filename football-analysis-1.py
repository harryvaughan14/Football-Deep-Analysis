
from statsbombpy import sb

# Browse free competitions
sb.competitions()
comps=sb.competitions()
compseng=comps[comps['country_name']=='England']
# Get matches for a competition
matches = sb.matches(competition_id=11, season_id=90)  # La Liga

# Get full event data for a match
events = sb.events(match_id=3788741)
print(comps.season_name.unique)
