// Package sieve lists the primes with the sieve of Eratosthenes and factors
// small numbers by trial division, as Chapter 9 of F1 Proofs does by hand.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package sieve

// region sieve

// Primes returns the primes p with 2 <= p <= n, in increasing order.
func Primes(n int) []int {
	crossed := make([]bool, n+1)
	var primes []int
	for p := 2; p <= n; p++ {
		if crossed[p] {
			continue
		}
		primes = append(primes, p)
		for m := p * p; m <= n; m += p {
			crossed[m] = true
		}
	}
	return primes
}

// endregion

// region factor

// Factor returns the prime factors of n >= 2, in increasing order and with
// repeats: Factor(360) is [2 2 2 3 3 5]. It tries the divisors d with
// d*d <= n, since a number with no such divisor is prime.
func Factor(n int) []int {
	var fs []int
	for d := 2; d*d <= n; d++ {
		for n%d == 0 {
			fs = append(fs, d)
			n /= d
		}
	}
	if n > 1 {
		fs = append(fs, n)
	}
	return fs
}

// endregion
