// Package converse holds the programs of P5 Chapter 8: the function in
// Fano's inequality, the exact error of small codes with the best decoder,
// and the bounds of the weak and of the strong converse.
//
// All logarithms have the base 2, and a word of bits is a uint32.
package converse

import (
	"math"
	"math/bits"
	"math/rand/v2"
)

// Entropy returns the entropy of the law p in bits.
func Entropy(p []float64) float64 {
	s := 0.0
	for _, a := range p {
		if a > 0 {
			s -= a * math.Log2(a)
		}
	}
	return s
}

// H returns the binary entropy h(e).
func H(e float64) float64 { return Entropy([]float64{e, 1 - e}) }

// Phi returns h(e) + e log(k-1), the largest entropy of a letter from an
// alphabet with k >= 2 letters that a guess misses with the chance e.
func Phi(k int, e float64) float64 {
	return H(e) + e*math.Log2(float64(k-1))
}

// LeastError returns the smallest e with Phi(k, e) >= u. No guess has a
// smaller error if u bits of uncertainty are left. It needs 0 <= u <= log k.
func LeastError(k int, u float64) float64 {
	low, high := 0.0, 1-1/float64(k)
	for range 100 {
		if e := (low + high) / 2; Phi(k, e) < u {
			low = e
		} else {
			high = e
		}
	}
	return high
}

// WeakBound returns 1 - c/r - 1/(nr), the lower bound for the average error
// of a code with the length n and the rate r on a channel with the capacity c.
func WeakBound(n int, r, c float64) float64 {
	return 1 - c/r - 1/(float64(n)*r)
}

// StrongBound returns the smallest value of 2^(-n(r-c-d)) + v/(n d^2) over
// 0 < d <= r-c, and the d that gives it. It needs r > c. For a larger d the
// first term is above 1. A value of at least 1 says nothing.
func StrongBound(n int, r, c, v float64) (bound, d float64) {
	f := func(d float64) float64 {
		return math.Exp2(-float64(n)*(r-c-d)) + v/(float64(n)*d*d)
	}
	// The function is convex, so a search in three parts finds the minimum.
	low, high := (r-c)*1e-6, r-c
	for range 300 {
		a, b := low+(high-low)/3, high-(high-low)/3
		if f(a) < f(b) {
			high = b
		} else {
			low = a
		}
	}
	return f(low), low
}

// BestError returns the average error of the best decoder for the codewords
// with n bits on the binary symmetric channel with the noise e < 1/2. For
// each output word it takes the smallest distance to a codeword.
func BestError(n int, words []uint32, e float64) float64 {
	chance := make([]float64, n+1)
	for t := range chance {
		chance[t] = math.Pow(e, float64(t)) * math.Pow(1-e, float64(n-t))
	}
	success := 0.0
	for y := range uint32(1) << n {
		best := n
		for _, x := range words {
			best = min(best, bits.OnesCount32(x^y))
		}
		success += chance[best]
	}
	return 1 - success/float64(len(words))
}

// RandomError returns the mean of BestError over the given number of random
// codes with m codewords of n independent fair bits. The generator is PCG.
func RandomError(n, m, codes int, e float64, seed1, seed2 uint64) float64 {
	r := rand.New(rand.NewPCG(seed1, seed2))
	words := make([]uint32, m)
	sum := 0.0
	for range codes {
		for i := range words {
			words[i] = r.Uint32N(1 << n)
		}
		sum += BestError(n, words, e)
	}
	return sum / float64(codes)
}
