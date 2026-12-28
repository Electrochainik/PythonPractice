numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12,13, 14, 15]
primes = []
not_primes = []

for number in numbers:
    if number == 1:
       continue

    is_prime = True

    for divisor in range(2, number):
        if number % divisor == 0:
            is_prime = False

    if is_prime:
        primes += [number]
    else:
        not_primes += [number]

print("Primes: " + str(primes))
print("Not primes: " + str(not_primes))
