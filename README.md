# comp163-assignment-5
Three small Python programs to practice while, for, and loops.
Files
- Challenge 1.py — Challenge 1 (Collatz sequence, while loop)
- Challenge 2.py — Challenge 2 (prime checker, for loop)
- Challenge3 .py — Challenge 3 (multiplication table, nested loops)
- README.md — notes

Challenge 1: Collatz
Why while?
We don’t know how many steps it takes to reach 1.

Steps
- Read a start number.
- While the number isn’t 1:
  - Print the number.
  - If even: n = n // 2
  - If odd: n = 3*n + 1
  - Count each step
- Print 1 and total steps.

Example
Enter starting number: 13
Sequence: 13 40 20 10 5 16 8 4 2 1
Steps: 9


Challenge 2: Prime checker
Why for?  
We know the test range (2.n-1).

Steps
- Read n (> 1).
- Loop d from 2 to n-1:
  - If n % d == 0, not prime.
- If none divide it, it’s prime.

Examples
Enter a number: 17
Testing divisors from 2 to 16
17 is prime


Challenge 3: Multiplication table
Why nested? 
Tables are rows × columns.

Steps
- Print header 1-10.
- For each row in 1-10:
  - Print row label.
  - For each colunm in 1-10, print row * col.
- Use small width formatting to line up cells.

Output
Multiplication Table:
1 2 3 4 5 6 7 8 9 10
1 1 2 3 4 5 6 7 8 9 10
...
10 10 20 30 40 50 60 70 80 90 100

