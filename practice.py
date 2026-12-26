# List: items in order
skills = ["python", "git", "fastapi"]
skills.append("sql")          # add an item
print(skills[0])              # first item (counting starts at 0)
print(len(skills))            # how many items

# Dictionary: key -> value
scores = {"python": 3, "git": 2}
scores["sql"] = 1             # add a new pair
scores["git"] = scores["git"] + 1   # update a value
print(scores["git"])

# Loop through both
for skill in skills:
    print(skill)

for name, score in scores.items():
    print(name, score)