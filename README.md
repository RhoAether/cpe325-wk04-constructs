# CPE325.23 Week 4 Lab - Programming Constructs
## Team
- Name: Noetzki Antolijao (role: recorder)
- Name: Rhoder Bornea (role: coder)
- Name: Gwen Vincent Nicole Tecson (role: tester)
## Environment (exact versions)
- Python: 3.14.2 (run: python --version)
- Editor: Github Codespace
- OS: Windows 10
## How to run
```bash
python --version
python src/clinic_report.py
```
## Plan (before coding)
- Problem: return total, average, and zero-day count for 7 daily clinic counts.
- Functions: total_patients(days), average_patients(days), zero_days(days)
- Chosen style: procedural / functional-style (pick one)
- Reason (tied to a limit/requirement): ...
## Justification (5-8 sentences)
- Which style did you use, and how is it different from the other style? <br>
Answer: We used the procedural programming style for this task. It solves the problem step-by-step using explicit `for` loops, counter variables, and `if` statements. In contrast, the functional style describes the desired result using built-in functions like `sum()` and compact expressions. Procedural code focuses on telling the computer *how* to do each step in sequence. Functional code focuses more on *what* value to compute without manually tracking loop variables.

- What was easier to read, test, or change? <br>
Answer: The step-by-step loops were much easier for every team member to read and trace line by line. Splitting the program into three small functions also made testing much simpler. We could verify `total_patients`, `average_patients`, and `zero_days` independently without interference. Changing a single calculation rule is straightforward because each function handles only one specific job. The main trade-off is that procedural loops require slightly more lines of code than functional one-liners.

- One limit that mattered (laptop, time, no internet, basic Python, etc.). <br>
Answer: A major limit that mattered was working completely offline on a school laptop. We could only use the Python standard library with no external packages or `pip` installs allowed. We also had a strict three-hour lab time limit to plan, code, test, and document everything. Using basic procedural constructs avoided syntax errors and kept our workflow fast within that time frame. Everyone on the team already understood basic loops, so we did not waste time learning complex library tools.

- One thing you have not tested yet, and how you would test it. <br>
Answer: One important edge case we have not tested yet is passing an empty list `[]` into the program. We also have not tested invalid inputs such as negative numbers or non-integer values. To test the empty list, we would add a fourth test case row in `tests/test_cases.md`. We would run `average_patients([])` to verify that our `if len(days) == 0:` check safely returns `0`. This confirms the script will not crash with a `ZeroDivisionError` when no clinic data is recorded.

## Evidence
- Test cases: tests/test_cases.md
- Actual run output: evidence/run_output.txt
