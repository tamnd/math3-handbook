// Package pnt has the programs of Chapter 3 of T3, the prime number theorem:
// the number of primes up to x without a list of them, the logarithmic
// integral, and the sums over primes whose limits the chapter proves.
package pnt

import "math"

// region phi

// Phi returns how many of the numbers 1..v have no divisor in the list
// primes. This is the recursion of Legendre: remove the last prime p of the
// list, and then take away the multiples of p.
func Phi(v int, primes []int) int {
	if len(primes) == 0 || v == 0 {
		return v
	}
	last := len(primes) - 1
	return Phi(v, primes[:last]) - Phi(v/primes[last], primes[:last])
}

// endregion

// region count

// PrimeCount returns the number of primes up to x >= 1, and the number of
// subtractions that it needed. It uses about 2 sqrt(x) numbers of memory.
func PrimeCount(x int) (count, steps int) {
	r := isqrt(x)
	small := make([]int, r+1) // small[v] is the count for v
	large := make([]int, r+1) // large[k] is the count for x/k
	for i := 1; i <= r; i++ {
		small[i], large[i] = i-1, x/i-1
	}
	for p := 2; p <= r; p++ {
		if small[p] == small[p-1] {
			continue // p is not a prime
		}
		before := small[p-1] // the number of primes below p
		for k := 1; k <= r && x/k >= p*p; k++ {
			if k*p <= r {
				large[k] -= large[k*p] - before
			} else {
				large[k] -= small[x/(k*p)] - before
			}
			steps++
		}
		for v := r; v >= p*p; v-- {
			small[v] -= small[v/p] - before
			steps++
		}
	}
	return large[1], steps
}

// endregion

// isqrt returns the integer part of the square root of n >= 0.
func isqrt(n int) int {
	r := int(math.Sqrt(float64(n)))
	for r*r > n {
		r--
	}
	for (r+1)*(r+1) <= n {
		r++
	}
	return r
}
