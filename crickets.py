data = {
    "name":     ["Aryan Mehta", "Rohan Verma", "Kabir Singh", "Vikram Patel", "Imran Sheikh",
                 "Suresh Nair", "Dev Sharma", "Nikhil Rao", "Harsh Joshi", "Arjun Reddy",
                 "Manish Kulkarni", "Sameer Khan", "Tarun Gupta", "Yash Pandey", "Pranav Iyer"],
    "team":     ["Mumbai", "Delhi", "Chennai", "Mumbai", "Delhi",
                 "Chennai", "Kolkata", "Kolkata", "Mumbai", "Delhi",
                 "Mumbai", "Chennai", "Kolkata", "Chennai", "Kolkata"],
    "role":     ["Batsman", "Batsman", "All-rounder", "All-rounder", "Bowler",
                 "Batsman", "Wicketkeeper", "Bowler", "Bowler", "Batsman",
                 "Wicketkeeper", "Bowler", "Batsman", "All-rounder", "All-rounder"],
    "innings":  [115, 96, 140, 70, 60, 125, 78, 50, 40, 132, 80, 55, 108, 100, 85],
    "not_outs": [15, 10, 25, 20, 18, 8, 12, 15, 10, 20, 10, 20, 14, 22, 16],
    "runs":     [5400, 4200, 6100, 1800, 900, 4800, 3300, 600, 700, 5900, 2900, 500, 4500, 3600, 3100],
    "balls":    [5800, 4100, 6900, 2200, 1400, 5600, 3000, 900, 850, 6000, 3100, 800, 4800, 3900, 3300],
    "fours":    [520, 410, 580, 160, 70, 450, 300, 40, 50, 560, 260, 30, 430, 310, 270],
    "sixes":    [140, 120, 160, 60, 30, 90, 110, 20, 25, 170, 70, 15, 115, 95, 80],
    "wickets":  [2, 0, 45, 120, 210, 5, 0, 160, 98, 30, 0, 185, 3, 110, 105],
}

names = data["name"]
teams = data["team"]
roles = data["role"]
innings = data["innings"]
not_outs = data["not_outs"]
runs = data["runs"]
balls = data["balls"]
fours = data["fours"]
sixes = data["sixes"]
wickets = data["wickets"]


print("===== CRICKET PLAYER STATS - 15 ANALYSIS =====")

# 1. Total players
print("\n1. Total players:", len(names))

# 2. Total runs
total_runs = sum(runs)
print("2. Total runs:", total_runs)

# 3. Average runs per player
print("3. Average runs per player:", round(total_runs / len(names), 2))

# 4. Top scorer
top_runs = max(runs)
top_name = names[runs.index(top_runs)]
print("4. Top scorer:", top_name, "-", top_runs, "runs")

# 5. Batting average of every player (the only for loop)
# batting average = runs / (innings - not_outs)
averages = []
for i in range(len(names)):
    times_out = innings[i] - not_outs[i]
    averages.append(round(runs[i] / times_out, 2))
print("5. Batting averages:", averages)

# 6. Best batting average
best_avg = max(averages)
print("6. Best batting average:", names[averages.index(best_avg)], "-", best_avg)

# 7. Strike rate of the top scorer (runs / balls * 100)
idx = runs.index(top_runs)
strike_rate = runs[idx] / balls[idx] * 100
print("7. Top scorer's strike rate:", top_name, "-", round(strike_rate, 2))

# 8. Top bowler (most wickets)
top_wk = max(wickets)
print("8. Top bowler:", names[wickets.index(top_wk)], "-", top_wk, "wickets")

# 9. Most sixes
most_sixes = max(sixes)
six_name = names[sixes.index(most_sixes)]
print(f"9. Most sixes: {six_name} - {most_sixes}")

# 10. Top 3 scorers (list of tuples)
pairs = list(zip(runs, names))
pairs.sort(reverse=True)
top3 = pairs[:3]
print("10. Top 3 scorers (runs, name):", top3)

# 11. Players per team
team_count = {
    "Mumbai": teams.count("Mumbai"),
    "Delhi": teams.count("Delhi"),
    "Chennai": teams.count("Chennai"),
    "Kolkata": teams.count("Kolkata"),
}
print("11. Players per team:", team_count)

# 12. Players per role
role_count = {
    "Batsman": roles.count("Batsman"),
    "Bowler": roles.count("Bowler"),
    "All-rounder": roles.count("All-rounder"),
    "Wicketkeeper": roles.count("Wicketkeeper"),
}
print("12. Roles:", list(role_count.keys()), "| Count:", list(role_count.values()))

# 13. Total runs of the top 3 scorers
top3_total = top3[0][0] + top3[1][0] + top3[2][0]
print("13. Total runs of top 3 scorers:", top3_total)

# 14. Runs book (name -> runs)
runs_book = dict(zip(names, runs))
print("14. Dev Sharma's runs:", runs_book.get("Dev Sharma"))
print("    Unknown player:", runs_book.get("Rahul Das", "Player not found"))
runs_book.update({"Rahul Das": 1000})
print("    Players after update:", len(runs_book))
removed = runs_book.pop("Rahul Das")
print("    Players after pop:", len(runs_book), "| Removed runs:", removed)

# 15. Category of the top scorer
best_runs, best_name = pairs[0]
if best_runs >= 6000:
    kind = "Legend"
elif best_runs >= 5000:
    kind = "Star"
elif best_runs >= 4000:
    kind = "Good"
else:
    kind = "Normal"
print("15.", best_name, "- category:", kind)
