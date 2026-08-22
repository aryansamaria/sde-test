# Interview Instructions

Welcome! This round has 6 questions, ordered from easy to more involved.
You'll be evaluated on both your solution **and** your ability to use Git/GitHub,
so please follow the workflow below exactly.

## Setup

1. Clone this repository (you've been added as a collaborator):
   ```bash
   git clone <REPO_URL>
   cd <REPO_NAME>
   ```
2. Make sure you have Python 3.9+ installed. Install test dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a branch with your name (optional but preferred):
   ```bash
   git checkout -b solutions/<your-name>
   ```

## Workflow for each question

Each question lives in its own folder under `questions/`:

```
questions/
  01_fizzbuzz/
    problem.md          <- read this first
    solution.py          <- write your code here (only edit this file)
    test_solution.py      <- test cases, do not edit
  02_triangle_pattern/
  03_binary_search/
  04_two_sum/
  05_merge_two_sorted_lists/
  06_valid_parentheses/
```

For each question:

1. Open `problem.md` in that folder and read the problem statement.
2. Open `solution.py` and implement the function. There's a `TODO` marking
   where your code goes — everything else (imports, helper classes like
   `ListNode`) is already set up for you, just like on LeetCode.
3. Run the tests locally to check your work:
   ```bash
   pytest questions/01_fizzbuzz/test_solution.py -v
   ```
   (swap the folder name for whichever question you're on)
4. Once it passes, commit:
   ```bash
   git add questions/01_fizzbuzz/solution.py
   git commit -m "Solve fizzbuzz"
   ```
5. Move to the next question and repeat.

## Submitting

When you're done with as many questions as you can solve, push your branch:

```bash
git push origin solutions/<your-name>
```

(or `git push origin main` if you committed directly to main — either is fine)

## Notes

- Please attempt questions in order — they roughly increase in difficulty.
- It's completely fine if you don't finish all 6. Partial, working solutions
  with clean commits are valued over rushed, broken ones.
- Feel free to add comments in `solution.py` explaining your thought process.
- Do not edit `test_solution.py` — that's how we verify your solution.
- If you get a solution working, we'll also discuss time/space complexity and
  whether a more optimized approach exists — so think about that as you go.
