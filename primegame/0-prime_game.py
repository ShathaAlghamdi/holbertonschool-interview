#!/usr/bin/python3
"""Prime Game: determine the winner of several rounds."""


def isWinner(x, nums):
    """Return the name of the player who won the most rounds.

    Each round removes primes (and their multiples) from 1..n, so the
    number of moves equals the number of primes <= n. Maria moves first,
    so she wins a round when that count is odd.
    """
    if not isinstance(x, int) or x < 1 or not nums:
        return None
    rounds = nums[:x]
    max_n = max(rounds)
    if max_n < 2:
        return "Ben"

    sieve = [True] * (max_n + 1)
    sieve[0] = sieve[1] = False
    i = 2
    while i * i <= max_n:
        if sieve[i]:
            for j in range(i * i, max_n + 1, i):
                sieve[j] = False
        i += 1

    prime_count = [0] * (max_n + 1)
    for k in range(1, max_n + 1):
        prime_count[k] = prime_count[k - 1] + (1 if sieve[k] else 0)

    maria = 0
    ben = 0
    for n in rounds:
        if n > 0 and prime_count[n] % 2 == 1:
            maria += 1
        else:
            ben += 1

    if maria > ben:
        return "Maria"
    if ben > maria:
        return "Ben"
    return None
