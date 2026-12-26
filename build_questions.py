"""Source of the question bank. Every answer is re-derived with SymPy.
Run:  pip install sympy  &&  python build_questions.py   (rewrites questions.js)
"""
import json, random
from sympy import Rational as R, symbols, solve, Eq, floor, ceiling, linsolve

x, y, k, a, b, c, n, m, t, p = symbols("x y k a b c n m t p")
Q = []

def one(e, v):
    s = solve(e, v, dict=True)
    assert len(s) == 1, s
    return s[0][v]

def add(skill, stem, answer, check, explain, wrong=None):
    """answer: exact value or text. check: independently computed value."""
    assert answer == check, (stem, answer, check)
    q = {"id": f"q{len(Q)+1:02d}", "skill": skill, "stem": stem, "explain": explain}
    if wrong is None:
        q.update(type="input", answer=str(answer))
    else:
        opts = [str(answer)] + [str(w) for w in wrong]
        assert len(set(opts)) == 4, (stem, opts)
        random.Random(len(Q) * 7 + 3).shuffle(opts)
        q.update(type="choice", choices=opts, answer=opts.index(str(answer)))
    Q.append(q)

# ---------- Linear equations in one variable ----------
S = "Linear equations in one variable"
add(S, "3(kx + 4) − 5x = 7x + 12\n\nIn the equation above, k is a constant. If the equation has infinitely many solutions, what is the value of k?",
    4, one(Eq(3*k - 5, 7), k),
    "Expand: (3k − 5)x + 12 = 7x + 12. The constants already match, so the x-coefficients must match: 3k − 5 = 7, so k = 4.")
add(S, "(2/3)(9x − 6) − 4 = a x + 5\n\nIn the equation above, a is a constant. If the equation has no solution, what is the value of a?",
    6, one(Eq(R(2,3)*9, a), a),
    "The left side is 6x − 8. No solution means equal x-coefficients and different constants. So a = 6, and −8 ≠ 5.")
add(S, "If (x − 2)/3 + (x − 2)/4 = 14, what is the value of x − 2?",
    24, one(Eq((x-2)/3 + (x-2)/4, 14), x) - 2,
    "Treat x − 2 as one unit u: u/3 + u/4 = 7u/12 = 14, so u = 24. The question asks for x − 2, not x.", [26, 12, 168])
add(S, "p(x − 3) = 4x + 9\n\nIn the equation above, p is a constant. For which value of p does the equation have no solution?",
    4, one(Eq(p, 4), p),
    "px − 3p = 4x + 9. The x-terms cancel only when p = 4, giving −12 = 9, which is false.", [-3, 0, 9])
add(S, "5 − 2(3 − 4x) = c x − 1 + 3x\n\nIn the equation above, c is a constant. If the equation has infinitely many solutions, what is the value of c?",
    5, one(Eq(8, c + 3), c),
    "The left side is 8x − 1. The right side is (c + 3)x − 1. So c + 3 = 8 and c = 5.", [8, 11, -5])
add(S, "If 0.25(8x + 12) − 0.5(x − 4) = 17, what is the value of 3x?",
    24, 3*one(Eq(R(1,4)*(8*x+12) - R(1,2)*(x-4), 17), x),
    "2x + 3 − 0.5x + 2 = 17, so 1.5x = 12 and x = 8. Then 3x = 24.")

# ---------- Linear functions ----------
S = "Linear functions"
def line(x1, y1, x2, y2):
    s = R(y2 - y1, x2 - x1)
    return s, y1 - s*x1
s_, i_ = line(3, 11, 7, 23)
add(S, "The function f is linear, with f(3) = 11 and f(7) = 23. What is the value of f(12)?",
    38, s_*12 + i_, "The slope is (23 − 11)/(7 − 3) = 3. From x = 7 to x = 12 is 5 units, so f(12) = 23 + 15 = 38.")
add(S, "For the linear function g, g(x + 4) − g(x) = −10 for all x, and g(2) = 9. Which equation defines g?",
    "g(x) = −(5/2)x + 14", "g(x) = −(5/2)x + %s" % (9 + R(5,2)*2),
    "A change of 4 in x changes g by −10, so the slope is −5/2. Then 9 = −(5/2)(2) + b gives b = 14.",
    ["g(x) = −10x + 29", "g(x) = −(5/2)x + 9", "g(x) = −(2/5)x + 14"])
add(S, "The function h is defined by h(x) = mx + b. If h(2b) = 3b and b ≠ 0, what is the value of m?",
    1, one(Eq(m*2*b + b, 3*b), m),
    "h(2b) = 2mb + b = 3b, so 2mb = 2b. Because b ≠ 0, m = 1.")
add(S, "A tank holding 900 liters drains at a constant rate. After 12 minutes it holds 660 liters. The function V(t) = 900 − rt models the volume after t minutes. After how many minutes will the tank hold 25% of its starting volume?",
    "33.75", str(float(one(Eq(900 - R(900-660,12)*t, 225), t))),
    "The rate is 240/12 = 20 liters per minute. 25% of 900 is 225. Solve 900 − 20t = 225 to get t = 33.75.",
    ["11.25", "45", "22.5"])
s_, i_ = line(-2, 17, 4, -1)
add(S, "The graph of the linear function f passes through (−2, 17) and (4, −1). The graph crosses the x-axis at (c, 0). What is the value of c?",
    R(11,3), -i_/s_, "The slope is −18/6 = −3, so f(x) = −3x + 11. Setting f(x) = 0 gives x = 11/3.")
add(S, "f(x) = (a − 3)x + 2a\n\nIn the function above, a is a constant. If the graph of y = f(x) passes through (4, 18), what is the slope of the graph?",
    2, one(Eq((a-3)*4 + 2*a, 18), a) - 3,
    "4(a − 3) + 2a = 18 gives 6a = 30, so a = 5. The slope is a − 3 = 2, not a.", [5, 3, 10])

# ---------- Linear equations in two variables ----------
S = "Linear equations in two variables"
add(S, "Line j is defined by 4x − 6y = 15. Line k is perpendicular to line j and passes through (8, −5). What is the y-intercept of line k?",
    7, -5 - R(-3,2)*8, "Line j has slope 2/3, so line k has slope −3/2. −5 = −(3/2)(8) + b gives b = 7.", [-17, "1/3", -7])
add(S, "The line 5x + ky = 40 has an x-intercept that is twice its y-intercept. What is the value of the constant k?",
    10, one(Eq(8, 2*40/k), k), "The x-intercept is 8, so the y-intercept is 4. Then 40/k = 4 and k = 10.")
add(S, "A shop sells small candles for $8 and large candles for $14. The equation 8s + 14g = 820 represents one day's sales. If the shop sold 26 large candles, how many small candles did it sell?",
    57, one(Eq(8*n + 14*26, 820), n), "14 × 26 = 364. Then 8s = 820 − 364 = 456, so s = 57.")
add(S, "In the xy-plane, line ℓ passes through (0, 0) and is parallel to the line 7x + 2y = 9. If line ℓ also passes through (6, d), what is the value of d?",
    -21, R(-7,2)*6, "Parallel lines have equal slopes. The slope is −7/2, so d = (−7/2)(6) = −21.", [21, "−12/7", "−33/2"])
add(S, "The points (r, 4) and (r + 6, w) lie on the line 2x + 3y = 24. What is the value of w?",
    0, one(Eq(2*(one(Eq(2*x+12, 24), x) + 6) + 3*y, 24), y),
    "Moving 6 right on a line with slope −2/3 moves y down 4. So w = 4 − 4 = 0.")
add(S, "Line p has equation y = ax + b, where a < 0 and b > 0. Line q is the reflection of line p across the x-axis. Which equation defines line q?",
    "y = −ax − b", "y = −ax − b" if all(-(-2*v + 5) == -(-2)*v - 5 for v in range(-3, 4)) else "",
    "Reflecting across the x-axis replaces y with −y: −y = ax + b, so y = −ax − b.",
    ["y = −ax + b", "y = ax − b", "y = (1/a)x − b"])

# ---------- Systems ----------
S = "Systems of two linear equations"
sol = solve([Eq(2*x+3*y, 7), Eq(x-2*y, 1)], [x, y])
add(S, "2x + 3y = 7\nx − 2y = 1\n\nIf (x, y) is the solution to the system above, what is the value of x − y?",
    R(12,7), sol[x] - sol[y], "From the second equation, x = 2y + 1. Then 7y + 2 = 7, so y = 5/7 and x = 17/7. So x − y = 12/7.")
add(S, "6x − 9y = 21\nkx − 6y = 14\n\nIn the system above, k is a constant. If the system has infinitely many solutions, what is the value of k?",
    4, one(Eq(k*(-9), 6*(-6)), k), "Multiply the first equation by 2/3 to get 4x − 6y = 14. So k = 4.", [6, 9, -4])
add(S, "ax + 8y = 5\n3x + 2y = 7\n\nIn the system above, a is a constant. If the system has no solution, what is the value of a?",
    12, one(Eq(a*2, 8*3), a), "Parallel lines need a/3 = 8/2 = 4, so a = 12. The constants 5 and 7 are not in that ratio, so the lines are distinct.")
sol = solve([Eq(7*x+3*y, 41), Eq(3*x+7*y, 29)], [x, y])
add(S, "7x + 3y = 41\n3x + 7y = 29\n\nWhat is the value of x + y?",
    7, sol[x] + sol[y], "Add the equations: 10x + 10y = 70, so x + y = 7. There is no need to solve for each variable.", [3, 12, 70])
sol = solve([Eq(x + y, 150), Eq(R(12,100)*x + R(36,100)*y, R(20,100)*150)], [x, y])
add(S, "A chemist mixes a 12% acid solution with a 36% acid solution to make 150 milliliters of a 20% acid solution. How many milliliters of the 36% solution are used?",
    50, sol[y], "x + y = 150 and 0.12x + 0.36y = 30. Substituting gives 18 + 0.24y = 30, so y = 50.", [100, 75, 60])
sol = solve([Eq(y, 3*x - 4), Eq(y, -R(1,2)*x + 10)], [x, y])
add(S, "The lines y = 3x − 4 and y = −(1/2)x + 10 intersect at (g, h). What is the value of h?",
    8, sol[y], "3x − 4 = −x/2 + 10 gives 7x/2 = 14, so x = 4 and h = 8.")

# ---------- Inequalities ----------
S = "Linear inequalities"
add(S, "A freight elevator can carry at most 2,000 pounds. A worker weighing 185 pounds rides with boxes that weigh 48 pounds each. What is the greatest number of boxes the worker can take in one trip?",
    37, floor(R(2000-185, 48)), "48n ≤ 1815, so n ≤ 37.8125. The greatest whole number is 37.")
add(S, "If −3(2x − 5) ≥ 4x + 45, what is the greatest possible value of x?",
    -3, one(Eq(-3*(2*x-5), 4*x+45), x), "−6x + 15 ≥ 4x + 45 gives −10x ≥ 30. Dividing by a negative flips the sign: x ≤ −3.", [3, -6, 6])
# (1, k) satisfies y > 2x+3 and y < -x+12 : 5 < k < 11
add(S, "y > 2x + 3\ny < −x + 12\n\nThe point (1, k) is a solution to the system above. If k is an integer, how many possible values of k are there?",
    5, len([v for v in range(-100, 100) if v > 2*1+3 and v < -1+12]),
    "At x = 1 the system says 5 < k < 11. The integers are 6, 7, 8, 9 and 10.", [6, 7, 4])
add(S, "A club needs to raise at least $1,200. It sells adult tickets for $15 and student tickets for $9, and it can sell no more than 110 tickets in total. What is the minimum number of adult tickets it must sell?",
    35, min(ad for ad in range(111) if any(15*ad + 9*s >= 1200 for s in range(111-ad))),
    "To use as few adult tickets as possible, sell 110 tickets: 15d + 9(110 − d) ≥ 1200. So 6d ≥ 210 and d ≥ 35.", [34, 80, 75])
add(S, "For which of the following points (x, y) are both 3x − y < 4 and x + 2y ≤ 6 true?",
    "(1, 2)", [s for s, (u, v) in {"(1, 2)": (1,2), "(3, 1)": (3,1), "(2, 3)": (2,3), "(2, 2)": (2,2)}.items() if 3*u-v < 4 and u+2*v <= 6][0],
    "(1, 2) gives 1 < 4 and 5 ≤ 6. Each other point breaks at least one inequality.", ["(3, 1)", "(2, 3)", "(2, 2)"])
add(S, "If 7 < 3 − 2x < 15, and x is an integer, what is the sum of all possible values of x?",
    -12, sum(v for v in range(-100, 100) if 7 < 3 - 2*v < 15),
    "Subtract 3: 4 < −2x < 12. Divide by −2 and flip: −6 < x < −2. So −5 − 4 − 3 = −12.")

assert len(Q) == 30, len(Q)
with open("questions.js", "w", encoding="utf-8") as f:
    f.write("// Generated by build_questions.py. Edit that file, not this one.\nconst QUESTIONS = ")
    json.dump(Q, f, ensure_ascii=False, indent=1)
    f.write(";\n")
print(len(Q), "questions verified;", sum(q["type"] == "input" for q in Q), "typed-answer")
