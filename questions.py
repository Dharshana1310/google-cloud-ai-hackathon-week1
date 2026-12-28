"""
Question bank for the AI & Data Intelligence Baseline Assessment.

Contains beginner-friendly multiple-choice questions organized into three categories:
1. Python Fundamentals
2. Logical Thinking
3. Data Literacy

Each category contains 6 questions (18 total).
"""

# Metadata for the three assessment categories shown on the Home Dashboard and Sidebar.
CATEGORIES = [
    {
        "name": "Python Fundamentals",
        "short_name": "Python",
        "icon": "🐍",
        "color": "#2563EB",
        "bg": "#EFF6FF",
        "description": "Assess your understanding of variables, data types, input/output, and core Python syntax.",
        "topics": ["Variables", "Data Types", "Input & Output", "Basic Syntax"],
    },
    {
        "name": "Logical Thinking",
        "short_name": "Logic",
        "icon": "🧠",
        "color": "#7C3AED",
        "bg": "#F5F3FF",
        "description": "Test your reasoning with conditionals, comparison operators, loops, and step-by-step problem solving.",
        "topics": ["Conditionals", "Comparisons", "For Loops", "While Loops", "Problem-Solving"],
    },
    {
        "name": "Data Literacy",
        "short_name": "Data",
        "icon": "📊",
        "color": "#0D9488",
        "bg": "#F0FDFA",
        "description": "Evaluate your ability to read datasets, distinguish rows and columns, spot missing values, and interpret trends.",
        "topics": ["Datasets", "Rows & Columns", "Data Types", "Missing Values", "Interpretation"],
    },
]

# Full list of multiple-choice questions.
QUESTIONS = [
    # ------------------------------------------------------------------
    # Category 1: Python Fundamentals (6 questions)
    # ------------------------------------------------------------------
    {
        "id": "py_1",
        "category": "Python Fundamentals",
        "topic": "Variables",
        "difficulty": "Beginner",
        "question": "Which of the following is a valid variable name in Python?",
        "code": None,
        "options": [
            "2nd_score",
            "user-name",
            "total_score",
            "class",
        ],
        "answer": "total_score",
        "explanation": (
            "Python variable names must start with a letter or underscore, contain only letters, "
            "numbers, or underscores, and cannot be reserved keywords like 'class'. "
            "Hyphens (-) and leading digits are not allowed."
        ),
    },
    {
        "id": "py_2",
        "category": "Python Fundamentals",
        "topic": "Data Types",
        "difficulty": "Beginner",
        "question": "What is the data type of the value stored in the variable `result`?",
        "code": 'result = "42"\nprint(type(result))',
        "options": [
            "int",
            "str",
            "float",
            "bool",
        ],
        "answer": "str",
        "explanation": (
            "Anything enclosed in single or double quotes in Python is treated as a string (`str`), "
            "even if the characters inside are digits."
        ),
    },
    {
        "id": "py_3",
        "category": "Python Fundamentals",
        "topic": "Input & Output",
        "difficulty": "Beginner",
        "question": "What data type does the built-in `input()` function always return in Python?",
        "code": 'age = input("Enter your age: ")',
        "options": [
            "int",
            "float",
            "str",
            "It depends on what the user types",
        ],
        "answer": "str",
        "explanation": (
            "`input()` always returns a string (`str`). To use the value in arithmetic, "
            "you must convert it explicitly using `int(age)` or `float(age)`."
        ),
    },
    {
        "id": "py_4",
        "category": "Python Fundamentals",
        "topic": "Basic Syntax",
        "difficulty": "Beginner",
        "question": "What will be printed when the following code runs?",
        "code": 'name = "Asha"\nprint("Hello", name, sep="-")',
        "options": [
            "Hello Asha",
            "Hello-Asha",
            "Hello,Asha",
            "Hello - Asha",
        ],
        "answer": "Hello-Asha",
        "explanation": (
            "The `sep` parameter in `print()` controls what separator is placed between items. "
            "Setting `sep=\"-\"` joins \"Hello\" and \"Asha\" with a hyphen."
        ),
    },
    {
        "id": "py_5",
        "category": "Python Fundamentals",
        "topic": "Data Types",
        "difficulty": "Foundational",
        "question": "Which Python data type stores an ordered, changeable collection of items in square brackets `[]`?",
        "code": 'scores = [85, 90, 78, 92]',
        "options": [
            "tuple",
            "dict",
            "list",
            "set",
        ],
        "answer": "list",
        "explanation": (
            "A `list` uses square brackets `[]`, keeps elements in order, allows duplicates, "
            "and can be modified after creation."
        ),
    },
    {
        "id": "py_6",
        "category": "Python Fundamentals",
        "topic": "Basic Syntax",
        "difficulty": "Foundational",
        "question": "Which symbol is used to write a single-line comment in Python?",
        "code": None,
        "options": [
            "//",
            "/*",
            "#",
            "--",
        ],
        "answer": "#",
        "explanation": (
            "Python uses the hash symbol (`#`) for single-line comments. "
            "Everything after `#` on that line is ignored by the Python interpreter."
        ),
    },
    # ------------------------------------------------------------------
    # Category 2: Logical Thinking (6 questions)
    # ------------------------------------------------------------------
    {
        "id": "lg_1",
        "category": "Logical Thinking",
        "topic": "Comparison Operators",
        "difficulty": "Beginner",
        "question": "What does the expression below evaluate to?",
        "code": "x = 10\ny = 7\nprint(x != y and y > 10)",
        "options": [
            "True",
            "False",
            "10",
            "Error",
        ],
        "answer": "False",
        "explanation": (
            "`x != y` is `True` (10 is not equal to 7), while `y > 10` is `False` (7 is not greater than 10). "
            "With `and`, both sides must be `True`, so the result is `False`."
        ),
    },
    {
        "id": "lg_2",
        "category": "Logical Thinking",
        "topic": "Conditional Statements",
        "difficulty": "Beginner",
        "question": "What will this conditional block print?",
        "code": (
            "score = 72\n"
            "if score >= 85:\n"
            '    print("A")\n'
            "elif score >= 65:\n"
            '    print("B")\n'
            "else:\n"
            '    print("C")'
        ),
        "options": [
            "A",
            "B",
            "C",
            "B and C",
        ],
        "answer": "B",
        "explanation": (
            "`72 >= 85` is False, so Python checks the next condition: `72 >= 65` is True. "
            "It prints \"B\" and skips the remaining `else` branch."
        ),
    },
    {
        "id": "lg_3",
        "category": "Logical Thinking",
        "topic": "For Loops",
        "difficulty": "Beginner",
        "question": "How many times will the message \"Step\" be printed?",
        "code": 'for i in range(4):\n    print("Step")',
        "options": [
            "3 times",
            "4 times",
            "5 times",
            "Infinite times",
        ],
        "answer": "4 times",
        "explanation": (
            "`range(4)` generates the sequence `0, 1, 2, 3`, which contains exactly 4 numbers, "
            "so the loop body executes 4 times."
        ),
    },
    {
        "id": "lg_4",
        "category": "Logical Thinking",
        "topic": "While Loops",
        "difficulty": "Foundational",
        "question": "What is the final value printed by this `while` loop?",
        "code": (
            "count = 1\n"
            "total = 0\n"
            "while count <= 3:\n"
            "    total += count\n"
            "    count += 1\n"
            "print(total)"
        ),
        "options": [
            "3",
            "5",
            "6",
            "7",
        ],
        "answer": "6",
        "explanation": (
            "The loop adds 1, then 2, then 3 to `total`: `0 + 1 + 2 + 3 = 6`. "
            "Once `count` becomes 4, the condition `count <= 3` is False and the loop stops."
        ),
    },
    {
        "id": "lg_5",
        "category": "Logical Thinking",
        "topic": "Problem-Solving",
        "difficulty": "Foundational",
        "question": "You want to find the largest number in a list using a loop. What should you do before starting the loop?",
        "code": "nums = [-12, -5, -20, -3]",
        "options": [
            "Set `max_val = 0`",
            "Set `max_val = nums[0]`",
            "Set `max_val = len(nums)`",
            "Sort the list and delete the last item",
        ],
        "answer": "Set `max_val = nums[0]`",
        "explanation": (
            "Initializing `max_val = 0` fails when all numbers are negative (it would wrongly return 0). "
            "Starting with the first element (`nums[0]`) works for both positive and negative lists."
        ),
    },
    {
        "id": "lg_6",
        "category": "Logical Thinking",
        "topic": "Problem-Solving",
        "difficulty": "Applied",
        "question": "What does the `break` statement do inside a loop?",
        "code": (
            "for n in [2, 4, 7, 8]:\n"
            "    if n == 7:\n"
            "        break\n"
            "    print(n)"
        ),
        "options": [
            "Skips only the current iteration and continues the loop",
            "Stops the loop immediately and exits it",
            "Restarts the loop from the beginning",
            "Pauses the program for 1 second",
        ],
        "answer": "Stops the loop immediately and exits it",
        "explanation": (
            "`break` terminates the nearest enclosing loop right away. Here, it prints `2` and `4`, "
            "then exits as soon as `n == 7`."
        ),
    },
    # ------------------------------------------------------------------
    # Category 3: Data Literacy (6 questions)
    # ------------------------------------------------------------------
    {
        "id": "dl_1",
        "category": "Data Literacy",
        "topic": "Rows & Columns",
        "difficulty": "Beginner",
        "question": "In a tabular dataset of student records, what does each **row** typically represent?",
        "code": None,
        "dataset_preview": True,
        "options": [
            "A single variable or feature (like Age or Score)",
            "A single record or observation (one student)",
            "The title of the spreadsheet",
            "The total number of missing values",
        ],
        "answer": "A single record or observation (one student)",
        "explanation": (
            "In standard tidy datasets, each row represents one observation/record (e.g., one student), "
            "while each column represents one feature/attribute (e.g., City, Age, Score)."
        ),
    },
    {
        "id": "dl_2",
        "category": "Data Literacy",
        "topic": "Understanding Datasets",
        "difficulty": "Beginner",
        "question": "A CSV dataset has 1,000 rows and 8 columns (excluding the header). How many data points (cells) does it contain?",
        "code": None,
        "options": [
            "1,008",
            "8,000",
            "125",
            "800",
        ],
        "answer": "8,000",
        "explanation": (
            "The number of cells in a rectangular table equals rows × columns: `1,000 × 8 = 8,000` data points."
        ),
    },
    {
        "id": "dl_3",
        "category": "Data Literacy",
        "topic": "Data Types",
        "difficulty": "Beginner",
        "question": "Which column in a customer survey is an example of **categorical** data?",
        "code": None,
        "options": [
            "Monthly income in rupees",
            "Customer age in years",
            "Preferred city (Mumbai, Delhi, Bengaluru)",
            "Order delivery time in minutes",
        ],
        "answer": "Preferred city (Mumbai, Delhi, Bengaluru)",
        "explanation": (
            "Categorical data places records into discrete groups or labels (like city names). "
            "Income, age, and delivery time are numerical (quantitative) data."
        ),
    },
    {
        "id": "dl_4",
        "category": "Data Literacy",
        "topic": "Missing Values",
        "difficulty": "Foundational",
        "question": "In Pandas, what does `NaN` (or a blank cell) indicate inside a numerical column?",
        "code": None,
        "dataset_preview": True,
        "options": [
            "The exact value is zero",
            "The data value is missing or unavailable",
            "The column contains only text",
            "The row is a duplicate header",
        ],
        "answer": "The data value is missing or unavailable",
        "explanation": (
            "`NaN` stands for 'Not a Number' and represents missing data. "
            "Treating a missing value as zero can distort averages and lead to incorrect insights."
        ),
    },
    {
        "id": "dl_5",
        "category": "Data Literacy",
        "topic": "Data Interpretation",
        "difficulty": "Foundational",
        "question": "Five team members scored `[60, 62, 65, 68, 200]` on a bonus metric. Which measure best represents a 'typical' score?",
        "code": None,
        "options": [
            "Mean (average), because it uses every value equally",
            "Median (middle value), because it is less affected by the outlier 200",
            "Maximum value, because it shows the best performance",
            "Range, because it subtracts the smallest from the largest",
        ],
        "answer": "Median (middle value), because it is less affected by the outlier 200",
        "explanation": (
            "The outlier `200` pulls the mean up to `91`, which does not reflect most team members. "
            "The median is `65`, making it a much more robust measure of a typical score."
        ),
    },
    {
        "id": "dl_6",
        "category": "Data Literacy",
        "topic": "Missing Values",
        "difficulty": "Applied",
        "question": "A column called `Age` has 2 missing values out of 500 rows. Which is generally the most sensible first step before dropping all rows?",
        "code": None,
        "options": [
            "Delete the entire dataset and start over",
            "Replace missing values with 999 so they stand out",
            "Inspect why the values are missing and consider imputing (e.g., median) or dropping only those 2 rows",
            "Ignore them and assume they equal the customer's ID",
        ],
        "answer": "Inspect why the values are missing and consider imputing (e.g., median) or dropping only those 2 rows",
        "explanation": (
            "Always investigate why data is missing before acting. Because only 2 out of 500 rows (0.4%) "
            "are missing, carefully imputing with the median or removing just those 2 rows preserves data quality."
        ),
    },
]

# Sample dataset used purely as a visual learning aid inside Data Literacy questions.
SAMPLE_DATASET = [
    {"Student_ID": "S01", "Name": "Riya", "City": "Bengaluru", "Python_Score": 88, "Attendance_%": 94},
    {"Student_ID": "S02", "Name": "Kabir", "City": "Delhi", "Python_Score": 74, "Attendance_%": 86},
    {"Student_ID": "S03", "Name": "Meera", "City": "Mumbai", "Python_Score": None, "Attendance_%": 91},
    {"Student_ID": "S04", "Name": "Arjun", "City": "Chennai", "Python_Score": 92, "Attendance_%": 97},
    {"Student_ID": "S05", "Name": "Neha", "City": "Pune", "Python_Score": 81, "Attendance_%": None},
]


def get_questions_by_category(category_name: str) -> list[dict]:
    """Return all questions belonging to the specified category."""
    return [q for q in QUESTIONS if q["category"] == category_name]


def get_category_meta(category_name: str) -> dict:
    """Return metadata dictionary for a category name."""
    for cat in CATEGORIES:
        if cat["name"] == category_name:
            return cat
    return {}
