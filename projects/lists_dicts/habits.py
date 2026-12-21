# Lesson 0002 exercise. Fill in each TODO, then run:  python3 projects/lists_dicts/habits.py
# Before you run, write a guess for each print in a comment.

habits = ["run", "read", "code"]

# TODO 1: add "sleep" to the end, then print the list.
habits.append("sleep")

# TODO 2: print the first habit, the last habit and how many habits there are.
print(habits[0],habits[-1],len(habits))
# TODO 3: make b = habits, then b.append("nap"). Print habits. Is "nap" in it? Why?
# b=habits
# b.append("nap")
print(habits);
# nap in habit because it is not a copy, they are just reference to 1 memory address
# TODO 4: make a real copy with habits.copy(), add "swim" to the copy, print both lists.
b=habits.copy()
b.append("nap")
print(habits,b)

# TODO 5: make a dict  habit = {"name": "run", "streak": 3}
#         set streak to 4, add a key "done" with True, then print the dict.
habit = {"name": "run", "streak": 3}
habit["streak"]=4
habit["done"]=True
print(habit);


# TODO 6: print habit.get("missing", 0). Then (break it on purpose) print habit["missing"]
#         and read the error. Delete that line after.
print(habit.get("missing", 0))

# TODO 7: loop over habit.items() and print each key and value.
for k,v in habit.items():
    print(k,v)
