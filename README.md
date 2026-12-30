# A rounded gradebook number is an interval, not an exact input

An independent, executable teaching example by Leon Reed, the operator of GradeClarity. The examples are fabricated arithmetic, not student records. AI assisted drafting; the exact fraction checks in this repository were executed separately. No private application source is included.

## The hidden input

A gradebook might display **80.0%** without exposing its internal precision. If it rounds to one decimal place, values near 79.95 through 80.05 can share that display. The exact endpoint convention depends on its rounding rule. This example deliberately uses the closed conservative interval [79.95, 80.05]; it does not claim both endpoints belong to every rounding bin.

Do not infer this interval if the gradebook truncates, uses an unexpected rounding rule, includes a zero final, or displays only a category subtotal. First identify what the current percentage means. Here it is the completed-work average normalized to 100%, with the final excluded. Final weight is the final's share of the whole course, also entered in percentage units.

## A perfect exam does not resolve every ambiguous input

Let the final weight be 25% and its score 100%. A midpoint calculation gives 80 × 0.75 + 100 × 0.25 = 85. But using the conservative current-grade bounds gives **84.9625 to 85.0375**. An exact threshold of85 is reached by some values in that interval and missed by others. Displaying the midpoint as85.0 does not make the lower outcome pass.

| Assumed target | Conclusion at a perfect final |
| --- | --- |
| 84.9 | Every value in the assumed interval reaches it |
| 85 | Depends on the hidden current grade |
| 85.1 | No value in the assumed interval reaches it |

These are arithmetic comparisons before course-grade rounding. If an instructor applies a documented final rounding rule, model that as a separate policy. Do not invent a tolerance or silently replace the threshold comparison with rounded display text.

## Run the standalone reference

Requires Python3.10 or newer and only the standard library. From the downloaded directory:

```sh
python grade_bounds.py 79.95 80.05 25 100 85
python -m unittest -v
```

The command prints rational endpoints, retaining exact decimal inputs rather than converting them through binary floats. Enter decimals or rational strings such as4/5; the CLI rejects reversed current bounds, percentage weights outside0–100 and final scores outside0–100. A weight of0 preserves the current interval, while100 collapses it to the final score. Those endpoints are mathematically meaningful even if a particular course does not use them.

## Why the bounds work

The course result is linear in the current grade. With a permitted weight, its current-grade coefficient1−w/100 cannot be negative. Evaluating the lower and upper current endpoints therefore encloses every intermediate result. The output interval width equals the input width times1−w/100. A larger final weight reduces uncertainty from the hidden current percentage, while increasing the impact of uncertainty about the final score. This helper holds the final score fixed; it does not estimate exam performance or probabilities.

The test suite checks303 direct projections across all integer weights0–100,101 width identities, the worked threshold case, and four invalid inputs. These are properties of this separate helper; they are not a claim that every production UI path was audited.

## Compare a browser scenario carefully

My [GradeClarity final grade calculator](https://gradeclarity.com/) is a separate browser calculator for weighted final scenarios. If you compare it with this exercise, enter one current value at a time and keep the weight, final score and target consistent. The site does not accept an uncertainty interval through this helper. The school syllabus and actual gradebook precision remain authoritative; this repository cannot determine an instructor's curve, dropped grades, extra credit, minimum-exam rule or rounding policy.

License: the new standalone code and this README are MIT, as included here. This license covers these new educational files only and does not change GradeClarity application licensing.
