"""Conservative bounds for a weighted final; standalone teaching example."""
from fractions import Fraction
import argparse

def course_bounds(current_low, current_high, weight, final_score):
    low, high, w, score = map(Fraction, (current_low, current_high, weight, final_score))
    if not (0 <= low <= high <= 100 and 0 <= w <= 100 and 0 <= score <= 100):
        raise ValueError("Use ordered percentage bounds and scores in [0,100]")
    p = w / 100
    return low * (1-p) + score*p, high * (1-p) + score*p

def classify(bounds, target):
    low, high = bounds
    target = Fraction(target)
    if low >= target:
        return "all values in the assumed interval reach target"
    if high < target:
        return "no value in the assumed interval reaches target"
    return "depends on the hidden current grade"

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("low"); p.add_argument("high"); p.add_argument("weight")
    p.add_argument("final"); p.add_argument("target")
    a=p.parse_args()
    b=course_bounds(a.low,a.high,a.weight,a.final)
    print("Exact course-grade interval:", *map(str,b))
    print(classify(b,a.target))
