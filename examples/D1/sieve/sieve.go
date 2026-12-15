// Package sieve counts with inclusion and exclusion: the sieve of Eratosthenes, Euler's totient by a sieve and by
// the product formula, the count of the numbers up to N that no number of a list divides, and derangements.
package sieve

// Primes returns the primes up to n, by the sieve of Eratosthenes.
func Primes(n int) []int {
	// region eratosthenes
	composite := make([]bool, n+1)
	var primes []int
	for p := 2; p <= n; p++ {
		if composite[p] {
			continue // a smaller prime divides p
		}
		primes = append(primes, p)
		for m := p * p; m <= n; m += p { // the multiples below p*p are already crossed out
			composite[m] = true
		}
	}
	return primes
	// endregion
}

// Totients returns phi[0..n], where phi[m] is Euler's totient of m, by the totient sieve.
func Totients(n int) []int {
	// region totient
	phi := make([]int, n+1)
	for m := range phi {
		phi[m] = m
	}
	for p := 2; p <= n; p++ {
		if phi[p] != p {
			continue // p is not prime: a prime below p has already changed phi[p]
		}
		for m := p; m <= n; m += p {
			phi[m] -= phi[m] / p // multiply phi[m] by (1 - 1/p), exactly
		}
	}
	return phi
	// endregion
}

// Totient returns Euler's totient of n >= 1 by the product formula n (1 - 1/p) ... over the primes p dividing n.
func Totient(n int) int {
	t := n
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			t -= t / p
			for n%p == 0 {
				n /= p
			}
		}
	}
	if n > 1 {
		t -= t / n
	}
	return t
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// NoneDivides counts the numbers m in 1..n that no element of d divides, by inclusion and exclusion over the
// subsets of d: the numbers up to n that all elements of a subset J divide are the multiples of lcm(J).
func NoneDivides(n int, d []int) int {
	// region none
	count := 0
	for mask := 0; mask < 1<<len(d); mask++ {
		l, sign := 1, 1
		for i, x := range d {
			if mask>>i&1 == 1 {
				l = l / gcd(l, x) * x // the least common multiple of the chosen numbers
				sign = -sign
			}
		}
		count += sign * (n / l) // n / l multiples of l in 1..n
	}
	return count
	// endregion
}

// Derangements returns D[0..n], the numbers of permutations of [m] with no fixed point, by D_m = m D_{m-1} + (-1)^m.
// The values fit in an int for n <= 20.
func Derangements(n int) []int {
	D := make([]int, n+1)
	D[0] = 1
	for m := 1; m <= n; m++ {
		if m%2 == 0 {
			D[m] = m*D[m-1] + 1
		} else {
			D[m] = m*D[m-1] - 1
		}
	}
	return D
}

// Surjections returns the number of surjections from an n-set onto a k-set by the formula of inclusion and
// exclusion, the sum over j of (-1)^j C(k, j) (k - j)^n.
func Surjections(n, k int) int {
	s, c := 0, 1 // c = C(k, j)
	for j := 0; j <= k; j++ {
		p := 1
		for i := 0; i < n; i++ {
			p *= k - j
		}
		if j%2 == 0 {
			s += c * p
		} else {
			s -= c * p
		}
		c = c * (k - j) / (j + 1)
	}
	return s
}
