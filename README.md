# 🧩 Ceres Search (Advent of Code - Day 4)

Efficient and elegant Python solution for the **"Ceres Search"** puzzle (Advent of Code – Day 4).  
This program counts all occurrences of the word **"XMAS"** in a given grid, in **all 8 possible directions** — horizontally, vertically, and diagonally — including overlapping cases.

---

## 🧠 Problem Overview

Given a grid of uppercase letters, the task is to find **every occurrence** of the word `XMAS`.  
The word can appear:

- Horizontally (left → right, right → left)
- Vertically (top → bottom, bottom → top)
- Diagonally (all four diagonal directions)
- Overlapping with other occurrences

### Example Input

MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX

### Expected Output

18

---

## ⚙️ Approach

The algorithm scans every cell in the grid and, when it finds an `'X'`, checks in all **8 directions** for the sequence `"XMAS"`.

### ✅ Key Design Choices

- **Direction vectors:** Predefined 8 `(dx, dy)` pairs for all directions.
- **Bounds checking:** Prevents out-of-range access during word traversal.
- **Early exit:** Stops checking a direction as soon as a mismatch is found.
- **Time complexity:** `O(R * C * 8 * L)` where `L` = length of `"XMAS"`.  
  Since `L` is constant (4), this runs efficiently even on large grids.

---

## 🚀 How to Run

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/HetP1742431/advent-of-code.git
cd advent-of-code
```

### 2️⃣ Run the Program

```bash
python3 ceres_search.py < example_input.txt
```

### 3️⃣ Or, Provide Input Manually

```
python3 ceres_search.py
```

Then paste your grid, followed by Ctrl+D (Linux/macOS) or Ctrl+Z (Windows) to end input.

---

## 🧰 Implementation Highlights

- Fully type-annotated and readable.
- Follows Python best practices (PEP 8).
- Modular structure with helper functions.
- Validates grid consistency (rectangular shape).
- Works for arbitrary word searches (can replace "XMAS" with any word).
