# Bilingual Python assignments

The dataset contains three assignments, each with 15 synthetic student solutions. Every solution has an English and a Traditional Chinese edition: **45 distinct solutions in 90 files**. Each pair uses the same logic, sample ID, test inputs and expected outputs. The assignment, rubric, comments and instructor notes are translated. [繁中說明](README.md)

| Assignment | What the student must do | Example |
|---|---|---|
| [Score summary](en/01_scores/assignment.md) | Print the count, mean and number of passing scores. | A score of 60 passes. Empty input should produce `0 0.00 0`. |
| [Parking fee](en/02_parking/assignment.md) | Round up partial hours and add the charges for each tier. | A 61-minute stay costs 60. |
| [Most frequent word](en/03_words/assignment.md) | Ignore case and choose the alphabetically first word in a tie. | For `zoo ant`, the answer is `ant 1`. |

## Try a sample

The [S03 score solution](en/01_scores/submissions/S03.py) prints `3 80.00 3` for the input `80 70 90`. With empty input it divides by zero. After the [project setup](../README.md), run this command from the project root to see how the agent grades it:

```sh
python3 grade.py --lang en --task 01_scores --sample S03
```

Each assignment folder contains the instructions (`assignment.md`), rubric, student solutions and a teacher reference program. Ten official tests are worth six points each. Three diagnostic tests can help explain a failure. The grading tool normalizes line endings and ignores at most one trailing newline per output. Other whitespace, capitalization and field order matter. After grading, use the matching record in `teacher_only/` to check results.

## What was tested?

During dataset verification, Python 3.12 ran all 13 cases on each of the 90 student programs, for 1,170 executions. Both members of every language pair behaved alike, and each reference program passed its 13 cases. Dataset verification used a one-second timeout per execution. The grading agent allows two seconds per student process.

The HW3 experiment selected 10 solutions and graded each in two languages with two agent versions. This produced 40 grading reports, each with 10 official test results. See the [experiment design](../experiment/protocol.md) for the sample list and scoring method.
