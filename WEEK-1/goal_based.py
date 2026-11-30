# Goal Based Vacuum Cleaner
def goal_based_agent(state):

    if state["A"] == "Dirty":

        if location == "A":
            return "Suck"
        else:
            return "Move Right"

    elif state["B"] == "Dirty":

        if location == "B":
            return "Suck"
        else:
            return "Move Left"

    else:
        return "Stop"
rooms = {
    "A": "Dirty",
    "B": "Dirty"
}
location = "A"
print("Initial Environment:",rooms)
print("Initial location:",location)
for i in range(6):

    state = rooms

    action = goal_based_agent(state)

    print("Location:", location,
          "| Status:", rooms[location],
          "| Action:", action)

    if action == "Suck":
        rooms[location] = "Clean"

    elif action == "Move Right":
        location = "B"

    elif action == "Move Left":
        location = "A"

    elif action == "Stop":
        break