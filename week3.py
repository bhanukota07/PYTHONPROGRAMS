
patterns = ["select", "drop", "insert", "delete",
            "union", "--", ";", "' or", "1=1"]

def maliciousscan(user):
    lowcase = user.lower()
    found = []

    for p in patterns:
        if p in lowcase:
            found.append(p)

    return found

user = input("Enter username: ")
result = maliciousscan(user)

if result:
    print("BLOCKED: suspicious pattern(s):", result)
elif len(user) == 0:
    print("Input cannot be empty")
else:
    print("Input looks safe")
