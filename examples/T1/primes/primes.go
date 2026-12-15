// Package primes counts primes with a segmented sieve, computes the exponent
// of a prime in n! and builds cyclotomic polynomials, for Chapter 10 of T1.
package primes

// region sieve

// smallPrimes returns the primes up to m with the plain sieve of Eratosthenes.
func smallPrimes(m int) []int {
	composite := make([]bool, m+1)
	var ps []int
	for i := 2; i <= m; i++ {
		if composite[i] {
			continue
		}
		ps = append(ps, i)
		for j := i * i; j <= m; j += i {
			composite[j] = true
		}
	}
	return ps
}

// Pi returns the number of primes p <= n. It sieves the blocks
// [lo, lo + size) one after another with the primes up to sqrt(n), so the
// memory is O(sqrt(n) + size) and not O(n).
func Pi(n int) int {
	if n < 2 {
		return 0
	}
	r := 1
	for (r+1)*(r+1) <= n {
		r++
	}
	base := smallPrimes(r)
	const size = 1 << 16
	block := make([]bool, size)
	count := 0
	for lo := 2; lo <= n; lo += size {
		hi := min(lo+size-1, n)
		for i := range block {
			block[i] = false
		}
		for _, p := range base {
			if p*p > hi {
				break
			}
			start := max(p*p, (lo+p-1)/p*p)
			for j := start; j <= hi; j += p {
				block[j-lo] = true
			}
		}
		for x := lo; x <= hi; x++ {
			if !block[x-lo] {
				count++
			}
		}
	}
	return count
}

// endregion

// region legendre

// FactorialExponent returns v_p(n!), the exponent of the prime p in n!, by
// Legendre's formula in the form (n - s_p(n)) / (p - 1), where s_p(n) is the
// sum of the digits of n in base p.
func FactorialExponent(n, p int) int {
	s := 0
	for m := n; m > 0; m /= p {
		s += m % p
	}
	return (n - s) / (p - 1)
}

// endregion

// region cyclotomic

// Cyclotomic returns the coefficients c[0], ..., c[phi(n)] of Phi_n(x),
// lowest degree first. It divides x^n - 1 by Phi_d(x) for every proper
// divisor d of n. Each Phi_d is monic with integer coefficients, so the
// long division stays in the integers.
func Cyclotomic(n int) []int64 {
	num := make([]int64, n+1)
	num[0], num[n] = -1, 1
	for d := 1; d < n; d++ {
		if n%d == 0 {
			num = divide(num, Cyclotomic(d))
		}
	}
	return num
}

// divide returns a / b for a monic b that divides a exactly.
func divide(a, b []int64) []int64 {
	r := append([]int64(nil), a...)
	q := make([]int64, len(a)-len(b)+1)
	for i := len(q) - 1; i >= 0; i-- {
		c := r[i+len(b)-1]
		q[i] = c
		for j, bj := range b {
			r[i+j] -= c * bj
		}
	}
	return q
}

// endregion
