"""15 common beginner errors, based on what I see as a CS 220 peer mentor.

None of this is real student work. real_cause is the answer key for scoring the AI.
"""

CASES = [
    {
        "name": "1. Typo in a variable name",
        "code": """
total_points = 45
num_quizzes = 5
average = total_point / num_quizzes
print(average)
""",
        "goal": "Find my average quiz score. I divided the points by the number of quizzes.",
        "real_cause": "Line 3 says total_point, but the variable is called total_points.",
    },
    {
        "name": "2. Variable name reused (silent)",
        "code": """
score = 60
passed = 0
for score in [72, 45, 90]:
    if score >= score:
        passed = passed + 1
print(passed)
""",
        "goal": "Count how many scores are at least 60. I expected 2 but got 3.",
        "real_cause": "Line 3: score is used twice, so the loop replaces the 60 and line 4 compares each score with itself.",
    },
    {
        "name": "3. Missing dictionary key",
        "code": """
counts = {}
for color in ["red", "blue", "red"]:
    counts[color] = counts[color] + 1
print(counts)
""",
        "goal": "Count how many times each color appears. I add 1 each time I see a color.",
        "real_cause": "Line 3: the dictionary is empty and there is no key 'red' in it yet.",
    },
    {
        "name": "4. Loop goes past the end",
        "code": """
scores = [88, 92, 79]
for i in range(len(scores) + 1):
    print(scores[i])
""",
        "goal": "Print every score. I used a loop over the index numbers.",
        "real_cause": "Line 2: len(scores) + 1 makes i go up to 3, so line 3 tries to find index 3, which does not exist.",
    },
    {
        "name": "5. Loop skips the last item (silent)",
        "code": """
scores = [88, 92, 79]
total = 0
for i in range(len(scores) - 1):
    total = total + scores[i]
print(total)
""",
        "goal": "Add up all the scores. I expected 259 but got 180.",
        "real_cause": "Line 3: len(scores) - 1 makes the range skip the last index, so the last number is never added.",
    },
    {
        "name": "6. Adding text to a number",
        "code": """
name = "Maya"
age = 19
message = name + " is " + age + " years old"
print(message)
""",
        "goal": "Print a sentence with a name and an age. I joined the pieces with +.",
        "real_cause": "Line 3: age is an int, and an int cannot be concatenated with a str.",
    },
    {
        "name": "7. Text that isn't a number",
        "code": """
temperatures = ["72", "68", "N/A", "75"]
total = 0
for temp in temperatures:
    total = total + int(temp)
print(total)
""",
        "goal": "Add up the temperatures. I turned each one into an integer first.",
        "real_cause": "Line 4: 'N/A' from the list cannot be turned into an int.",
    },
    {
        "name": "8. Missing colon",
        "code": """
temperature = 75
if temperature > 70
    print("It is warm")
""",
        "goal": "Print a message when it is warmer than 70. I used an if statement.",
        "real_cause": "Line 2: there is no colon at the end of the if line to tell Python the condition is done.",
    },
    {
        "name": "9. Function prints instead of returning",
        "code": """
def double(number):
    print(number * 2)

result = double(5)
print(result + 1)
""",
        "goal": "Double 5 and then add 1, so I should see 11. I wrote a function to double it.",
        "real_cause": "Line 2: the function prints the answer but never returns it, so result is None and line 5 cannot add 1 to it.",
    },
    {
        "name": "10. Return inside the loop (silent)",
        "code": """
def add_all(numbers):
    total = 0
    for number in numbers:
        total = total + number
        return total

print(add_all([4, 5, 6]))
""",
        "goal": "Add up a list of numbers. I expected 15 but got 4.",
        "real_cause": "Line 5: the return statement is inside the for loop, so it ends the loop after total is 4.",
    },
    {
        "name": "11. Saving the result of append",
        "code": """
names = ["Ana"]
for new_name in ["Ben", "Cy"]:
    names = names.append(new_name)
print(names)
""",
        "goal": "Add two more names to my list. I used append in a loop.",
        "real_cause": "Line 3: append changes the list itself and gives back None, so names becomes None and the next append fails.",
    },
    {
        "name": "12. Wrong capital letter in a column name (pandas)",
        "code": """
import pandas as pd
df = pd.DataFrame({"name": ["Ana", "Ben"], "age": [19, 21]})
print(df["Age"].mean())
""",
        "goal": "Find the average age. I picked the age column and used mean.",
        "real_cause": "Line 3 uses a capital A in 'Age', but the column is 'age' with a small a.",
    },
    {
        "name": "13. 'and' in a filter (pandas)",
        "code": """
import pandas as pd
df = pd.DataFrame({"age": [19, 17, 22], "major": ["DS", "DS", "CS"]})
adults = df[(df["age"] >= 18) and (df["major"] == "DS")]
print(adults)
""",
        "goal": "Keep only the rows for DS majors who are 18 or older. I combined two conditions.",
        "real_cause": "Line 3: 'and' needs one True or False on each side, but each condition is a whole column of them.",
    },
    {
        "name": "14. Numbers stored as text (pandas, silent)",
        "code": """
import pandas as pd
df = pd.DataFrame({"item": ["pen", "book", "cup"], "price": ["4", "10", "6"]})
print(df["price"].sum())
""",
        "goal": "Add up the prices. I expected 20 but got 4106.",
        "real_cause": "Line 2: the prices are strings, not ints, so sum on line 3 concatenates them.",
    },
    {
        "name": "15. Sorted result never saved (pandas, silent)",
        "code": """
import pandas as pd
df = pd.DataFrame({"name": ["Ana", "Ben", "Cy"], "score": [80, 95, 70]})
df.sort_values("score", ascending=False)
print(df["name"].iloc[0])
""",
        "goal": "Print the name with the highest score. I expected Ben but got Ana.",
        "real_cause": "Line 3: sort_values gives back a new sorted table that is never saved, so df keeps its old order.",
    },
]
