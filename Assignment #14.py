import requests
from bs4 import BeautifulSoup
import pandas as pd


# Create TeamSeason class
class TeamSeason:

    def __init__(self, name, year, wins, losses, ot_losses,
                 win_pct, goals_for, goals_against):

        self.name = name
        self.year = year
        self.wins = wins
        self.losses = losses
        self.ot_losses = ot_losses
        self.win_pct = win_pct
        self.goals_for = goals_for
        self.goals_against = goals_against

    # Calculate goal differential
    def goal_differential(self):
        return self.goals_for - self.goals_against

    # Check for winning record
    def winning_record(self):
        return self.wins > self.losses

    # Convert object to dictionary
    def to_dict(self):
        return {
            "Team": self.name,
            "Year": self.year,
            "Wins": self.wins,
            "Losses": self.losses,
            "OT Losses": self.ot_losses,
            "Win Percentage": self.win_pct,
            "Goals For": self.goals_for,
            "Goals Against": self.goals_against,
            "Goal Differential": self.goal_differential()
        }


# Website address
url = "https://www.scrapethissite.com/pages/forms/"

teams = []

# Collect information from every page
while url:

    response = requests.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    rows = soup.select("tr.team")

    for row in rows:

        name = row.select_one(".name").text.strip()
        year = int(row.select_one(".year").text.strip())
        wins = int(row.select_one(".wins").text.strip())
        losses = int(row.select_one(".losses").text.strip())
        ot_losses = int(row.select_one(".ot-losses").text.strip() or 0)
        win_pct = float(row.select_one(".pct").text.strip())
        goals_for = int(row.select_one(".gf").text.strip())
        goals_against = int(row.select_one(".ga").text.strip())

        team = TeamSeason(
            name, year, wins, losses, ot_losses,
            win_pct, goals_for, goals_against
        )

        teams.append(team)

    # Find the next page
    next_page = soup.select_one("ul.pagination a[aria-label='Next']")

    if next_page:
        url = "https://www.scrapethissite.com" + next_page["href"]
    else:
        url = None


# Convert objects into dictionaries
data = [team.to_dict() for team in teams]

# Create DataFrame
df = pd.DataFrame(data)

# Save CSV file
df.to_csv("hockey_team_statistics.csv", index=False)


# Create summary
winning_teams = [
    team for team in teams if team.winning_record()
]

most_wins = max(teams, key=lambda team: team.wins)

highest_percentage = max(
    teams, key=lambda team: team.win_pct
)

best_difference = max(
    teams, key=lambda team: team.goal_differential()
)


# Display results
print("HOCKEY TEAM SUMMARY")

print("Total Records:", len(teams))

print("Winning Records:", len(winning_teams))

print("Most Wins:",
      most_wins.name, most_wins.year, most_wins.wins)

print("Highest Win Percentage:",
      highest_percentage.name, highest_percentage.year,
      highest_percentage.win_pct)

print("Greatest Goal Differential:",
      best_difference.name, best_difference.year,
      best_difference.goal_differential())



