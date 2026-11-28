# Prime Game

Maria and Ben take turns picking a prime from the set `1..n` and removing it
and its multiples. The player who cannot move loses. Maria always starts.

## Approach

Every move removes exactly one prime (its multiples are never prime), so a
round lasts exactly as many moves as there are primes `<= n`. Maria wins a
round when that number is odd, Ben when it is even.

`isWinner(x, nums)` builds one Sieve of Eratosthenes up to `max(nums)`, keeps
a running count of primes, and tallies the winner of each round. It returns
the player with the most wins, or `None` on a tie.

## File

- `0-prime_game.py` - `isWinner(x, nums)`
