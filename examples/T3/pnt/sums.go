package pnt

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
)

// Row holds the sums of this chapter up to X.
type Row struct {
	X         int
	Pi        int     // the number of primes
	Theta     float64 // the sum of log p over the primes
	Psi       float64 // the sum of the function of von Mangoldt
	M         int     // the sum of the Möbius function
	MaxM      int     // the largest |M(y)| for y <= X
	MuOverN   float64 // the sum of mu(n)/n
	Lambda1   float64 // the sum of (Lambda(n) - 1)/n
	SumPrimes int     // the sum of the primes
}

// region rows

// Rows returns the sums at x = 1, 2, ..., n for which keep(x) is true.
func Rows(n int, keep func(x int) bool) []Row {
	var rows []Row
	var r Row
	arith.Blocks(n, 1<<16, func(b *arith.Block) {
		for i, l := range b.Lambda {
			x := b.Lo + i
			r.X = x
			if b.Mu[i] == -1 && l > 0 { // one prime, with the exponent 1
				r.Pi++
				r.Theta += l
				r.SumPrimes += x
			}
			r.Psi += l
			r.M += b.Mu[i]
			r.MaxM = max(r.MaxM, r.M, -r.M)
			r.MuOverN += float64(b.Mu[i]) / float64(x)
			r.Lambda1 += (l - 1) / float64(x)
			if keep(x) {
				rows = append(rows, r)
			}
		}
	})
	return rows
}

// endregion

// Selberg returns the sum of log(p)^2 over the primes p <= x, and the sum of
// log p log q over the ordered pairs of primes with pq <= x. The list primes
// has the primes up to x in increasing order.
func Selberg(x int, primes []int) (squares, pairs float64) {
	theta := make([]float64, len(primes)+1) // theta[i] is the sum over the first i primes
	for i, p := range primes {
		l := math.Log(float64(p))
		theta[i+1] = theta[i] + l
		squares += l * l
	}
	j := len(primes)
	for i, p := range primes {
		for j > 0 && primes[j-1] > x/p {
			j--
		}
		pairs += (theta[i+1] - theta[i]) * theta[j]
	}
	return squares, pairs
}

// TwoPrimes returns the number of integers up to x of the form pq with
// primes p <= q. The list primes has the primes up to x/2.
func TwoPrimes(x int, primes []int) int {
	count, j := 0, len(primes)
	for i, p := range primes {
		if p*p > x {
			break
		}
		for j > 0 && primes[j-1] > x/p {
			j--
		}
		count += j - i // the primes q with p <= q <= x/p
	}
	return count
}

// OrderedProducts returns the list h with h[n] the number of ways to write n
// as an ordered product of factors above 1. It has h[1] = 1, the product
// without factors.
func OrderedProducts(n int) []int {
	h := make([]int, n+1)
	h[1] = 1
	for d := 1; d <= n; d++ {
		for m := 2 * d; m <= n; m += d {
			h[m] += h[d]
		}
	}
	return h
}

// Liouville returns the sum of the function of Liouville up to x. Every n is
// d^2 m for one d such that m has no square factor, so it is the sum of
// M(x/d^2) over d.
func Liouville(x int) int {
	sum := 0
	for d := 1; d*d <= x; d++ {
		sum += arith.Mertens(x / (d * d))
	}
	return sum
}

// Zeta returns zeta(s) and its derivative for real s > 1, by the sum of
// Euler and Maclaurin with 50 terms.
func Zeta(s float64) (value, slope float64) {
	const n = 50.0
	for k := 1.0; k < n; k++ {
		t := math.Pow(k, -s)
		value += t
		slope -= t * math.Log(k)
	}
	t, l := math.Pow(n, -s), math.Log(n)
	value += t * (n/(s-1) + 0.5 + s/(12*n))
	slope += -l*t*(n/(s-1)+0.5+s/(12*n)) + t*(-n/((s-1)*(s-1))+1/(12*n))
	return value, slope
}
