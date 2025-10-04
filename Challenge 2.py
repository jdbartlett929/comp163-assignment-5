n = int(input("Enter a number: "))
if n <= 1:
    print("Please enter an integer greater than 1.")
else:
    print(f"Testing divisors from 2 to {n-1}")
    is_prime = True
    found_divisor = None
    for d in range(2, n):
        if n % d == 0:
            is_prime = False
            found_divisor = d
            break
    if is_prime:
        print(f"{n} is prime!")
    else:
        print(f"{n} is not prime (divisible by {found_divisor})")
