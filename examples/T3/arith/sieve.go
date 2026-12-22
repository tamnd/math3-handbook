// Package arith computes arithmetic functions in blocks, sums of Dirichlet
// products and the constant of Mertens, for Chapter 1 of T3. The later
// chapters of T3 import it for their sieves.
package arith

import "math"

// Primes returns the primes up to n.
func Primes(n int) []int {
	if n < 2 {
		return nil
	}
	composite := make([]bool, n+1)
	var ps []int
	for i := 2; i <= n; i++ {
		if composite[i] {
			continue
		}
		ps = append(ps, i)
		for j := i * i; j <= n; j += i {
			composite[j] = true
		}
	}
	return ps
}

// Block holds four arithmetic functions on Lo, Lo+1, ..., Hi. The value at n
// has the index n-Lo.
type Block struct {
	Lo, Hi int
	Mu     []int     // the Möbius function
	Tau    []int     // the number of divisors
	Omega  []int     // the number of different prime factors
	Lambda []float64 // the function of von Mangoldt
}

// newBlock returns the block with the values of the empty product.
func newBlock(lo, hi int) *Block {
	n := hi - lo + 1
	b := &Block{lo, hi, make([]int, n), make([]int, n), make([]int, n), make([]float64, n)}
	for i := range n {
		b.Mu[i], b.Tau[i] = 1, 1
	}
	return b
}

// region block

// SieveBlock returns the block of lo..hi, for 1 <= lo <= hi. The list primes
// must contain every prime up to the square root of hi, in increasing order.
func SieveBlock(lo, hi int, primes []int) *Block {
	b := newBlock(lo, hi)
	rest := make([]int, hi-lo+1) // the part of n that is not factored yet
	for i := range rest {
		rest[i] = lo + i
	}
	for _, p := range primes {
		if p*p > hi {
			break
		}
		for n := (lo + p - 1) / p * p; n <= hi; n += p {
			i, e := n-lo, 0
			for rest[i]%p == 0 {
				rest[i], e = rest[i]/p, e+1
			}
			b.multiply(i, p, e)
		}
	}
	for i, q := range rest {
		if q > 1 { // one prime factor above the square root of hi
			b.multiply(i, q, 1)
		}
	}
	return b
}

// endregion

// multiply changes the values at index i when n gets the new factor p^e.
func (b *Block) multiply(i, p, e int) {
	b.Tau[i] *= e + 1
	b.Mu[i] = -b.Mu[i]
	if e > 1 {
		b.Mu[i] = 0
	}
	b.Omega[i]++
	b.Lambda[i] = 0
	if b.Omega[i] == 1 { // n is a power of p, as far as we know
		b.Lambda[i] = math.Log(float64(p))
	}
}

// Blocks calls f for consecutive blocks of at most size numbers that cover
// 1..n. The memory is O(sqrt(n) + size).
func Blocks(n, size int, f func(*Block)) {
	primes := Primes(isqrt(n))
	for lo := 1; lo <= n; lo += size {
		f(SieveBlock(lo, min(lo+size-1, n), primes))
	}
}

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
