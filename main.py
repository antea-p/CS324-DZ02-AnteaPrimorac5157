def is_prime(n: int) -> bool:
    # int(n ** 0.5) + 1): https:// stackoverflow.com/a/15285602
    if n < 2: # strogo govoreci 1 nije ni prost ni neprost
        return False
    if n == 2:
        return True
    for number in range(2, int(n ** 0.5) + 1):
        if n % number == 0 and n != number:
            return False
    return True

def find_all_primes(start: int, end: int) -> None:
    primes = [num for num in range(start, end + 1) if is_prime(num)]
    if primes:
        print(primes)
    else:
        print(f"No prime numbers in interval [{start}, {end}]")

if __name__ == '__main__':
    find_all_primes(1, 100)
    find_all_primes(1, 2)
    find_all_primes(1, 3)
    find_all_primes(1, 10)
    find_all_primes(11, 11)
    find_all_primes(24, 28)
    find_all_primes(5, 7)
    find_all_primes(-5, 7)


