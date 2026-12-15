// Package arith computes arithmetic functions for Chapter 5 of T1: a linear sieve for the least prime factor, phi,
// mu, tau and sigma up to N, and the Dirichlet product and inverse on 1..N.
package arith

// Table holds the arithmetic functions of 0..N; index 0 is unused.
type Table struct {
	LP    []int   // least prime factor
	Phi   []int64 // Euler's phi function
	Mu    []int   // the Möbius function
	Tau   []int64 // the number of divisors
	Sigma []int64 // the sum of the divisors
}

// Sieve computes the table up to n with a linear sieve: each composite m is reached once, as i*p with p = LP[m].
func Sieve(n int) *Table {
	t := &Table{make([]int, n+1), make([]int64, n+1), make([]int, n+1), make([]int64, n+1), make([]int64, n+1)}
	exp := make([]int, n+1)  // the exponent of LP[m] in m
	pw := make([]int64, n+1) // LP[m] to that exponent
	var primes []int
	t.Phi[1], t.Mu[1], t.Tau[1], t.Sigma[1] = 1, 1, 1, 1
	// region sieve
	for i := 2; i <= n; i++ {
		if t.LP[i] == 0 { // i is prime
			t.LP[i], primes = i, append(primes, i)
			t.Phi[i], t.Mu[i], t.Tau[i], t.Sigma[i] = int64(i-1), -1, 2, int64(i+1)
			exp[i], pw[i] = 1, int64(i)
		}
		for _, p := range primes {
			m := i * p
			if p > t.LP[i] || m > n {
				break
			}
			t.LP[m] = p
			if p == t.LP[i] { // p already divides i
				exp[m], pw[m] = exp[i]+1, pw[i]*int64(p)
				t.Phi[m] = t.Phi[i] * int64(p)
				t.Mu[m] = 0
				t.Tau[m] = t.Tau[i] / int64(exp[i]+1) * int64(exp[i]+2)
				t.Sigma[m] = t.Sigma[i]*int64(p) + t.Sigma[i/int(pw[i])]
			} else { // gcd(i, p) = 1: multiply the values
				exp[m], pw[m] = 1, int64(p)
				t.Phi[m] = t.Phi[i] * int64(p-1)
				t.Mu[m] = -t.Mu[i]
				t.Tau[m] = t.Tau[i] * 2
				t.Sigma[m] = t.Sigma[i] * int64(p+1)
			}
		}
	}
	// endregion
	return t
}
