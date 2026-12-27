# Python Foundations: A Study Book

This is Book 1 of a five-book series. It covers the Python you need before data structures, algorithms and AI, and ends with five small projects and Git.

## How to use this book

Read one chapter, type its code yourself, then do the exercises before checking the answer key. The topics follow four Tech With Tim videos. The explanations, examples and exercises were written for this book.

| Video | Length | Chapters |
| --- | --- | --- |
| [Python As Fast as Possible](https://www.youtube.com/watch?v=VchuKL44s6E) | 1 h 20 min | 1 to 6 |
| [Object Oriented Programming](https://www.youtube.com/watch?v=JeznW_7DlB0) | 53 min | 7 |
| [5 Mini Python Projects](https://www.youtube.com/watch?v=DLn3jOsNRVE) | 1 h 41 min | 8 |
| [Git Tutorial for Beginners](https://www.youtube.com/watch?v=DVRQoVRzMIY) | 43 min | 9 |

Install Python 3.10 or later from [python.org](https://www.python.org/downloads/) and any code editor. Save each example in a file ending in `.py` and run it with `python filename.py`.

## Chapter 1: Values, variables and input

Video: [3:03](https://www.youtube.com/watch?v=VchuKL44s6E&t=183s)

Every value in Python has a type, and the type decides what you can do with it.

| Type | Example | Used for |
| --- | --- | --- |
| `int` | `42` | Whole numbers |
| `float` | `36.7` | Decimal numbers |
| `str` | `"Siti"` | Text |
| `bool` | `True` | Yes or no |

A variable is a name for a value. Use lowercase words joined by underscores.

```python
name = "Siti"
temperature = 36.7
print(f"{name}: {temperature} C")   # Siti: 36.7 C
print(type(temperature).__name__)   # float
```

The `f` before the quotes makes an f-string. Anything inside `{}` is replaced by its value.

### Arithmetic

```python
print(17 / 5)    # 3.4
print(17 // 5)   # 3
print(17 % 5)    # 2
print(2 ** 5)    # 32
```

`//` divides and rounds down, `%` gives the remainder, and `**` raises to a power. A remainder of zero is how you test whether one number divides another.

### Input is always text

`input()` returns a string, even when the user types digits. Convert it before doing arithmetic.

```python
typed = "5"               # what input() would return
print(typed + typed)      # 55
print(int(typed) * 2)     # 10
```

### Exercises

1. What are `23 // 4` and `23 % 4`?
2. Why does `input("Age: ") + 1` cause an error?
3. Write an f-string that prints `Total: 30` from `a = 10` and `b = 20`.

## Chapter 2: Decisions and loops

Video: [22:19](https://www.youtube.com/watch?v=VchuKL44s6E&t=1339s)

Comparisons such as `==`, `!=`, `<` and `>=` give `True` or `False`. Combine them with `and`, `or` and `not`. Python uses indentation to show which lines belong together.

```python
def fever_level(temp):
    if temp >= 39:
        return "high fever"
    elif temp >= 37.5:
        return "fever"
    else:
        return "normal"

print(fever_level(38.2))   # fever
```

Python checks the conditions from top to bottom and runs only the first one that is true, so put the strictest test first.

### Repeating work

Use `for` when you know what to go through, and `while` when you are waiting for something to change.

```python
for number in range(1, 4):
    print(number * 10)
# 10
# 20
# 30

countdown = 3
while countdown > 0:
    countdown -= 1
print(countdown)   # 0
```

`range(1, 4)` stops before 4. `break` leaves a loop early, and `continue` skips to the next round.

### Exercises

1. What does `range(2, 10, 3)` produce?
2. In `fever_level`, what goes wrong if you test `temp >= 37.5` first?
3. Write a loop that adds the numbers 1 to 100. What is the total?

## Chapter 3: Strings, lists and slices

Video: [35:41](https://www.youtube.com/watch?v=VchuKL44s6E&t=2141s)

A list holds items in order and can change. A tuple also holds items in order but cannot change. Counting starts at 0.

```python
queue = ["Ali", "Mei", "Siva"]
queue.append("Farah")
print(queue[0])       # Ali
print(queue[-1])      # Farah
print(len(queue))     # 4
```

A slice takes part of a sequence. It is written `[start:stop:step]`, and the stop position is left out.

```python
letters = "ABCDEF"
print(letters[1:4])    # BCD
print(letters[:2])     # AB
print(letters[::-1])   # FEDCBA
```

Strings cannot be changed in place. Their methods return a new string, so keep the result.

```python
raw = "  Kuala Lumpur "
clean = raw.strip().upper()
print(clean)                      # KUALA LUMPUR
print("a,b,c".split(","))         # ['a', 'b', 'c']
print("-".join(["2026", "12"]))   # 2026-12
```

### Two names, one list

Assigning a list does not copy it. Both names point to the same list.

```python
a = [1, 2]
b = a
c = a.copy()
b.append(3)
print(a)   # [1, 2, 3]
print(c)   # [1, 2]
```

### Exercises

1. For `x = [5, 6, 7, 8, 9]`, what is `x[1:4]`?
2. How do you reverse the string `"python"`?
3. After `p = [0]`, `q = p`, `q[0] = 9`, what is `p`?

## Chapter 4: Sets, dictionaries and comprehensions

Video: [50:46](https://www.youtube.com/watch?v=VchuKL44s6E&t=3046s)

A set keeps unique items and has no order. It is ideal for removing duplicates and for asking "is this in the group?".

```python
seen = {"A1", "B2"}
seen.add("A1")
print(len(seen))        # 2
print("B2" in seen)     # True
```

A dictionary maps a key to a value, like a phone book.

```python
stock = {"gloves": 40, "masks": 12}
stock["syringes"] = 100
print(stock["masks"])            # 12
print(stock.get("gauze", 0))     # 0
for item, count in stock.items():
    if count < 20:
        print(f"Reorder {item}")   # Reorder masks
```

`stock["gauze"]` would raise a `KeyError`. `get` lets you supply a default instead.

### Comprehensions

A comprehension builds a collection in one line. Read it as "give me this, for each of these, if this is true".

```python
squares = [n * n for n in range(5)]
even = [n for n in range(10) if n % 2 == 0]
lengths = {word: len(word) for word in ["hi", "hello"]}
print(squares)   # [0, 1, 4, 9, 16]
print(even)      # [0, 2, 4, 6, 8]
print(lengths)   # {'hi': 2, 'hello': 5}
```

If a comprehension is hard to read aloud, use an ordinary loop.

### Exercises

1. Write one line that removes duplicates from `[3, 3, 5, 7, 7]`.
2. Count how often each letter appears in `"banana"` using a dictionary.
3. Write a comprehension for the numbers from 1 to 20 that divide by 3.

## Chapter 5: Functions

Video: [1:00:33](https://www.youtube.com/watch?v=VchuKL44s6E&t=3633s)

A function packages work under a name so that you can reuse and test it. It takes parameters and gives back a value with `return`.

```python
def bmi(weight_kg, height_m, digits=1):
    return round(weight_kg / height_m ** 2, digits)

print(bmi(70, 1.75))             # 22.9
print(bmi(70, 1.75, digits=2))   # 22.86
```

`digits=1` is a default, used when the caller leaves it out. A function without `return` gives back `None`.

### Any number of arguments

`*args` collects extra positional arguments into a tuple. `**kwargs` collects extra named ones into a dictionary.

```python
def report(title, *scores, **details):
    return title, sum(scores), details

print(report("Quiz", 8, 9, group="A"))   # ('Quiz', 17, {'group': 'A'})
```

### Scope

A variable created inside a function exists only there. Pass values in and return results out. Avoid `global`, because it makes a function's effects hard to follow.

### Small functions as values

A `lambda` is a tiny unnamed function, handy as a sort key.

```python
people = [("Ali", 31), ("Mei", 24), ("Siva", 45)]
print(sorted(people, key=lambda p: p[1])[0])       # ('Mei', 24)
print(list(map(lambda p: p[0], people)))           # ['Ali', 'Mei', 'Siva']
```

**Watch out.** Never use a list as a default value. It is created once and shared by every call.

```python
def add_wrong(item, items=[]):
    items.append(item)
    return items

def add_right(item, items=None):
    items = [] if items is None else items
    items.append(item)
    return items

add_wrong(1)
print(add_wrong(2))   # [1, 2]
add_right(1)
print(add_right(2))   # [2]
```

### Exercises

1. What does a function return if it has no `return` line?
2. Write `average(*numbers)` that returns 0 when it is given nothing.
3. Sort `["fig", "banana", "kiwi"]` by length, longest first.

## Chapter 6: Errors and files

Video: [1:10:42](https://www.youtube.com/watch?v=VchuKL44s6E&t=4242s)

When something goes wrong, Python raises an exception. Catch the ones you expect and can handle.

```python
def read_age(text):
    try:
        age = int(text)
    except ValueError:
        return None
    return age if 0 <= age <= 130 else None

print(read_age("42"))    # 42
print(read_age("abc"))   # None
```

Name the exception type. A bare `except:` also hides your own mistakes.

Open files with `with`, which closes them even if an error occurs. Files are not in the video, but the projects need them.

```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("first\nsecond\n")

with open("notes.txt", encoding="utf-8") as f:
    lines = [line.strip() for line in f]
print(lines)   # ['first', 'second']
```

Mode `"w"` replaces the file, `"a"` adds to the end, and the default `"r"` reads.

### Exercises

1. Which exception does `int("ten")` raise?
2. What is the difference between opening with `"w"` and with `"a"`?
3. Why is `except:` with no type a bad habit?

## Chapter 7: Classes and objects

Video: [Object Oriented Programming](https://www.youtube.com/watch?v=JeznW_7DlB0)

A class is a blueprint that keeps data and the functions that use it together. An object is one thing built from the blueprint.

```python
class Patient:
    clinic = "Klinik Harapan"            # shared by every patient

    def __init__(self, name, age):
        self.name = name                 # belongs to this patient
        self.age = age
        self.visits = []

    def add_visit(self, reason):
        self.visits.append(reason)

    def summary(self):
        return f"{self.name}, {self.age}, {len(self.visits)} visit(s)"

siti = Patient("Siti", 34)
siti.add_visit("cough")
print(siti.summary())   # Siti, 34, 1 visit(s)
```

`__init__` runs when an object is created. `self` is the object itself, and Python passes it for you.

### Inheritance

A child class reuses its parent and changes only what differs. `super()` calls the parent's version.

```python
class ChildPatient(Patient):
    def __init__(self, name, age, guardian):
        super().__init__(name, age)
        self.guardian = guardian

    def summary(self):
        return super().summary() + f", guardian {self.guardian}"

adam = ChildPatient("Adam", 5, "Siti")
print(adam.summary())              # Adam, 5, 0 visit(s), guardian Siti
print(isinstance(adam, Patient))   # True
```

Use inheritance only when "is a" is true. A child patient is a patient. A clinic is not a patient, it has patients, so it should hold a list of them.

### Class methods and static methods

| Kind | First parameter | Use it when the method needs |
| --- | --- | --- |
| Ordinary | `self` | One object's data |
| `@classmethod` | `cls` | The class, for example another way to create objects |
| `@staticmethod` | None | Neither |

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):
        return cls(round((f - 32) * 5 / 9, 1))

    @staticmethod
    def is_valid(celsius):
        return celsius >= -273.15

print(Temperature.from_fahrenheit(98.6).celsius)   # 37.0
print(Temperature.is_valid(-300))                  # False
```

### Exercises

1. What is `self`?
2. Should `Car` inherit from `Engine`? Why?
3. Write a `BankAccount` class whose `withdraw` refuses to go below zero.

## Chapter 8: Five small projects

Video: [4:51](https://www.youtube.com/watch?v=DLn3jOsNRVE&t=291s)

The video builds these in full. Try each one yourself first, using the plan below, then compare.

| Project | New idea | Video |
| --- | --- | --- |
| Quiz game | Comparing text, counting a score | [4:51](https://www.youtube.com/watch?v=DLn3jOsNRVE&t=291s) |
| Number guessing | `random`, `while`, checking input | [25:05](https://www.youtube.com/watch?v=DLn3jOsNRVE&t=1505s) |
| Rock, paper, scissors | Lists and game rules | [42:53](https://www.youtube.com/watch?v=DLn3jOsNRVE&t=2573s) |
| Choose your own adventure | Nested decisions | [57:44](https://www.youtube.com/watch?v=DLn3jOsNRVE&t=3464s) |
| Password manager | Files and encryption | [1:09:53](https://www.youtube.com/watch?v=DLn3jOsNRVE&t=4193s) |

### Better than copying and pasting

A quiz written as one `if` block per question repeats itself. Put the questions in a list and the code stays the same length however many you add.

```python
def run_quiz(questions, ask=input):
    score = 0
    for question, answer in questions:
        if ask(question + " ").strip().lower() == answer:
            score += 1
    return score, round(100 * score / len(questions))

questions = [
    ("What does CPU stand for?", "central processing unit"),
    ("What does RAM stand for?", "random access memory"),
]
replies = iter(["Central Processing Unit", "no idea"])
print(run_quiz(questions, ask=lambda q: next(replies)))   # (1, 50)
```

Passing `ask` in lets you test the quiz without typing.

The same idea shortens rock, paper, scissors to one dictionary.

```python
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

def result(you, computer):
    if you == computer:
        return "draw"
    return "win" if BEATS[you] == computer else "lose"

print(result("rock", "scissors"))   # win
print(result("rock", "rock"))       # draw
```

**Code note.** In the video's downloadable version, a draw is counted as a loss. The version above handles it.

**Security note.** The password manager is a good lesson in files and encryption, but do not store real passwords in it. It keeps the key in a file beside the data, so anyone who copies the folder can read everything. Use an established password manager.

### Exercises

1. Guess a number from 1 to 100, always choosing the middle. What is the most guesses you need?
2. Add "try again" to the quiz so that each question allows two attempts.
3. Why does `run_quiz` use `.strip().lower()`?

## Chapter 9: Git and GitHub

Video: [1:22](https://www.youtube.com/watch?v=DVRQoVRzMIY&t=82s)

Git records snapshots of your project on your computer. GitHub is a website that stores a copy online so that others can work on it too.

A change moves through three places:

```
working folder  --git add-->  staging area  --git commit-->  history  --git push-->  GitHub
```

| Command | What it does |
| --- | --- |
| `git init` | Start tracking this folder |
| `git status` | Show what has changed |
| `git add file.py` | Choose a change for the next snapshot |
| `git commit -m "Add quiz"` | Save the snapshot with a message |
| `git log --oneline` | List past snapshots |
| `git pull` | Bring in changes from GitHub |
| `git push` | Send your commits to GitHub |

### Branches

A branch is a separate line of work. Build a feature on its own branch, then merge it when it works.

```bash
git switch -c add-scoreboard     # create a branch and move to it
git add .
git commit -m "Add scoreboard"
git switch main                  # go back
git merge add-scoreboard         # bring the work in
```

The video uses `git checkout`, which still works. `git switch` is a newer command for changing branches.

A merge conflict means two branches changed the same lines. Git marks both versions in the file. Keep what you want, delete the markers, then add and commit.

**Never commit secrets.** Put passwords and API keys in a `.env` file and list `.env` in `.gitignore` before your first commit. Deleting a key later does not remove it from the history, so replace any key that was pushed.

### Exercises

1. What is the difference between `git add` and `git commit`?
2. What is the difference between Git and GitHub?
3. You pushed an API key by accident and then deleted it. Are you safe?

## Final quiz

1. What does `7 // 2` give?
2. Which type does `input()` return?
3. What is `"python"[1:3]`?
4. List or tuple: which can change after it is created?
5. How do you read a dictionary key safely when it may be missing?
6. What does `[n for n in range(6) if n % 2]` produce?
7. Why is `def f(items=[])` risky?
8. What does `super()` do?
9. Which keyword makes sure a file is closed?
10. Put these in order: push, add, commit.

## Answer key

### Chapter exercises

**Chapter 1**

1. 5 and 3.
2. `input()` returns text, and text cannot be added to a number. Use `int(input("Age: ")) + 1`.
3. `f"Total: {a + b}"`.

**Chapter 2**

1. 2, 5 and 8.
2. Every temperature from 37.5 up would return "fever", so "high fever" would never appear.
3. 5050. One way is `total = 0`, then `for n in range(1, 101): total += n`.

**Chapter 3**

1. [6, 7, 8].
2. `"python"[::-1]`.
3. [9], because both names point to the same list.

**Chapter 4**

1. `list(set([3, 3, 5, 7, 7]))`. Use `sorted(...)` if the order matters.
2. Start with `counts = {}`, then `for ch in "banana": counts[ch] = counts.get(ch, 0) + 1`. The result is b 1, a 3, n 2.
3. `[n for n in range(1, 21) if n % 3 == 0]`.

**Chapter 5**

1. `None`.
2. `return sum(numbers) / len(numbers) if numbers else 0`.
3. `sorted(words, key=len, reverse=True)`, which gives banana, kiwi, fig.

**Chapter 6**

1. `ValueError`.
2. `"w"` erases the file first, and `"a"` adds to the end.
3. It hides unexpected errors, including typing mistakes in your own code.

**Chapter 7**

1. The object the method was called on.
2. No. A car has an engine. It is not an engine.
3. In `withdraw`, check `if amount > self.balance: return False`, otherwise subtract and return `True`.

**Chapter 8**

1. Seven, because 2^7 = 128 covers 100 numbers. This is binary search, which Book 3 explains.
2. Wrap the question in `for attempt in range(2):` and `break` when the answer is right.
3. So that extra spaces and capital letters do not make a correct answer wrong.

**Chapter 9**

1. `add` chooses the changes, and `commit` saves them as a snapshot.
2. Git is the tool on your computer. GitHub is an online host for Git projects.
3. No. It stays in the history. Cancel the key and create a new one.

### Final quiz

1. 3.
2. `str`.
3. `yt`.
4. A list.
5. `d.get(key, default)`.
6. [1, 3, 5].
7. All calls share the same list.
8. It calls the parent class's version of a method.
9. `with`.
10. add, commit, push.

Next: Book 2, Data Structures: A Study Book.
