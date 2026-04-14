# Completing the Square Solver

A Python script that takes the coefficients of a quadratic equation and rewrites it in completed square form, showing the working and identifying the turning point.

---

## Description

This program prompts the user to enter the coefficients `a`, `b`, and `c` of a quadratic equation in the form `ax² + bx + c = 0`. It then completes the square, displays the intermediate step, outputs the final completed square form, and states whether the turning point is a minimum or maximum based on the sign of `a`.

---

## Requirements

- Python 3.x
- `math` module (built-in)

---

## How to Run

```bash
python completing_square.py
```

The program will prompt you interactively:

1. **Value of a** — coefficient of x²
2. **Value of b** — coefficient of x
3. **Value of c** — constant term

---

## Example Usage

```
Value of a: 1
Value of b: 4
Value of c: 1
```

**Output:**
```
This is the middle of the equations check for errors:
1.0(xx +4.0x +4.0)+ 1.0+-4.0

This is the final answer
1.0(x+2.0)^2+-3.0

Minimum value is -2.0 because a is greater than 0
```

---

## Output Explained

| Output | Description |
|--------|-------------|
| Middle step | Shows the equation before the constant is simplified, for error checking |
| Final answer | The equation rewritten in completed square form `a(x ± h)² + k` |
| Turning point | States whether the vertex is a minimum (a > 0) or maximum (a < 0) |

---

## Known Limitations

- Does not handle `b = 0` (no sign is assigned, which will cause an error)
- Does not validate that `a ≠ 0` (would cause a division by zero error)
- Formatting of the output can show double signs e.g. `+-3.0` instead of `-3.0`

---

## Author

Udorilwela Ratshikhopha
