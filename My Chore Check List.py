chores = ["Make your bed", "Feed the pet", "Take out the trash", "Wash the dishes"]

original_count = len(chores)

print("You have", original_count, "chores to finish today!")

completed_count = 0

while len(chores) > 0:

    next_chore = chores[0]
    answer = input("Have you completed this chore: " + next_chore + "? (yes/no): ")

    if answer == "yes":
        chores.pop(0)
        completed_count = completed_count + 1
        print("Great job! You have completed all the chores.")
    else:
        print("No worries! You can finish it after lunch")

    print("Chores remaining:", len(chores))
    print("")

print("===== ALL CHORES COMPLETED =====")
print("Great job! You have completed all your chores for today!")

print("")
print("Now lets safley peek at an infinate loop, but don't worry, we will break out of it after 5 seconds!")
test_value = 0
saftey_counter = 0
while test_value <= 0:
    print("This condition never changes, so this would run forever")
    saftey_counter = saftey_counter + 1
    if saftey_counter == 3:
        print("We have reached the saftey limit, so we will break out of this loop now!")
        break

print("")
print("===== CHORE CHECKLIST SUMMARY =====")
print("Chores assigned today:", original_count)
print("Chores completed:", completed_count)
print("Chores remaining:", len(chores))
print("=====================================")