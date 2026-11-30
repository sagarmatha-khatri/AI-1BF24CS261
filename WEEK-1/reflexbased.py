def SimpleReflex_VacuumCleaner(location,status):
 if status=="Dirty":
    return "Suck"
 if location=="A":
     return "Move right"
 else:
    return "Move left"
rooms={"A":"Dirty","B":"Dirty"}
location="A"
print("Initial Environment:",rooms)
print("Initial location:",location)
for i in range(6):
    status=rooms[location]
    action=SimpleReflex_VacuumCleaner(location,status)
    print("Location:",location,"|Status:",status,"|Action:",action)
    if action=="Suck":
        rooms[location]="Clean"
    elif action=="Move right":
        location="B"
    elif action=="Move left":
        location="A"
print("Final Environment:",rooms)