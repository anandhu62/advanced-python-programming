import sys, random, math, datetime
from collections import defaultdict
from itertools import combinations
from functools import reduce

students = [("Anita", "CSE", 85), ("Rahul", "CSE", 78), ("Priya", "CSE", 92), ("Kiran", "CSE", 74),
            ("Meera", "Data Science", 88), ("Arjun", "Data Science", 81), ("Sneha", "Data Science", 90),
            ("Vikram", "AI", 79), ("Divya", "AI", 94), ("Rohan", "AI", 83),
            ("Neha", "Cyber Security", 87), ("Aditya", "Cyber Security", 76)]

# 7. Team size from the command line, e.g.  python allocation.py 3
try:
    team_size = int(sys.argv[1])
except (IndexError, ValueError):
    print("Usage: python allocation.py <team_size>   (using 3)")
    team_size = 3

# 1. Group students by department
by_dept = defaultdict(list)
for name, dept, marks in students:
    by_dept[dept].append((name, marks))

eligible = [d for d, members in by_dept.items() if len(members) >= team_size]
if not eligible:
    sys.exit(f"No department has {team_size} students.")
dept = random.choice(eligible)

# 2. All possible teams in that department, 3. pick one at random
teams = list(combinations(by_dept[dept], team_size))
team = random.sample(teams, 1)[0]

# 4. Total with reduce, 5. average with math
total = reduce(lambda acc, member: acc + member[1], team, 0)
average = math.fsum(m for _, m in team) / team_size

# 6. Allocation date
print("===== PROJECT TEAM ALLOCATION =====")
print("Team Size:", team_size)
print("Allocation Date:", datetime.date.today().strftime("%d-%m-%Y"))
print("Department:", dept)
print(f"Possible teams in this department: {len(teams)}")
print("Selected Team:")
for i, (name, marks) in enumerate(team, 1):
    print(f"{i}. {name} - {marks}")
print("Total Marks:", total)
print(f"Average Marks: {average:.2f}")
