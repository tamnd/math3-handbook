// Package coding2 holds the programs of P5 Chapter 9: errors of repetition
// codes and random codes, the exact sums of the dependence testing bound,
// Gallager's exponent, and a polar code for the erasure channel.
//
// All logarithms have the base 2. The noise p of a binary symmetric channel
// lies between 0 and 1/2, without the two ends.
package coding2

import (
	"math"
	"math/bits"
	"math/rand/v2"
)

// H returns the binary entropy h(p) for 0 < p < 1.
func H(p float64) float64 {
	return -p*math.Log2(p) - (1-p)*math.Log2(1-p)
}

// logBinomial returns the logarithm of n choose t.
func logBinomial(n, t int) float64 {
	a, _ := math.Lgamma(float64(n + 1))
	b, _ := math.Lgamma(float64(t + 1))
	c, _ := math.Lgamma(float64(n - t + 1))
	return (a - b - c) / math.Ln2
}

// logNoise returns the logarithm of p^t (1-p)^(n-t).
func logNoise(n, t int, p float64) float64 {
	return float64(t)*math.Log2(p) + float64(n-t)*math.Log2(1-p)
}

// Flips returns the chance that the noise p flips between lo and hi of n bits.
func Flips(n, lo, hi int, p float64) float64 {
	s := 0.0
	for t := lo; t <= hi; t++ {
		s += math.Exp2(logBinomial(n, t) + logNoise(n, t, p))
	}
	return s
}

// region dtbound

// DTBound returns the sum of the dependence testing bound for a code of the
// length n on the binary symmetric channel with the noise p. The number of
// the messages is M, and logM1 is the logarithm of M - 1.
func DTBound(n int, logM1, p float64) float64 {
	wrong := logM1 - float64(n) - 1
	sum := 0.0
	for t := 0; t <= n; t++ {
		right := logNoise(n, t, p)
		sum += math.Exp2(logBinomial(n, t) + min(right, wrong))
	}
	return sum
}

// endregion

// DTRate returns the largest rate for which DTBound is at most delta. It
// treats the number of the messages as a real number.
func DTRate(n int, p, delta float64) float64 {
	low, high := 0.0, float64(n)
	for range 60 {
		if mid := (low + high) / 2; DTBound(n, mid, p) <= delta {
			low = mid
		} else {
			high = mid
		}
	}
	return low / float64(n)
}

// DTErasure returns the dependence testing bound for k bits in n uses of the
// erasure channel that loses a bit with the chance a.
func DTErasure(n, k int, a float64) float64 {
	sum := 0.0
	for e := 0; e <= n; e++ {
		wrong := math.Log2(math.Exp2(float64(k))-1) - float64(n-e) - 1
		sum += math.Exp2(logBinomial(n, e) + logNoise(n, e, a) + min(0, wrong))
	}
	return sum
}

// Dispersion returns the dispersion of the binary symmetric channel.
func Dispersion(p float64) float64 {
	d := math.Log2((1 - p) / p)
	return p * (1 - p) * d * d
}

// QInverse returns the number that a standard normal variable exceeds with
// the chance delta.
func QInverse(delta float64) float64 {
	return math.Sqrt2 * math.Erfinv(1-2*delta)
}

// E0 returns Gallager's function for the binary symmetric channel and fair
// input bits.
func E0(rho, p float64) float64 {
	s := 1 / (1 + rho)
	return rho - (1+rho)*math.Log2(math.Pow(p, s)+math.Pow(1-p, s))
}

// Exponent returns the largest value of E0(rho, p) - rho r for 0 <= rho <= 1.
// The function is concave in rho, so three points show in which part of the
// interval the maximum is.
func Exponent(r, p float64) float64 {
	f := func(rho float64) float64 { return E0(rho, p) - rho*r }
	low, high := 0.0, 1.0
	for range 200 {
		a, b := low+(high-low)/3, high-(high-low)/3
		if f(a) < f(b) {
			low = a
		} else {
			high = b
		}
	}
	return max(f(0), f(1), f((low+high)/2))
}

// NearestWord returns the exact error of the decoder that takes a nearest
// codeword and tosses a fair coin or die between equal distances. It is the
// mean over all tables of m codewords of n independent fair bits.
func NearestWord(n, m int, p float64) float64 {
	right := 0.0
	above := 1.0 // the chance that a random word is farther away than t
	for t := 0; t <= n; t++ {
		at := math.Exp2(logBinomial(n, t) - float64(n))
		above -= at
		// The mean of 1/(1+K), where K wrong words also have the distance t
		// and all others are farther away.
		win := (math.Pow(at+above, float64(m)) - math.Pow(above, float64(m))) / (float64(m) * at)
		right += Flips(n, t, t, p) * win
	}
	return 1 - right
}

// CodeError returns the exact average error of one table of codewords with
// the decoder that takes a nearest codeword. The words have n <= 20 bits.
func CodeError(n int, code []uint32, p float64) float64 {
	right := 0.0
	for y := range uint32(1) << n {
		d := n
		for _, x := range code {
			d = min(d, bits.OnesCount32(x^y))
		}
		right += math.Exp2(logNoise(n, d, p))
	}
	return 1 - right/float64(len(code))
}

// RandomTable draws m codewords of n fair bits. Two of them can be equal.
func RandomTable(n, m int, r *rand.Rand) []uint32 {
	code := make([]uint32, m)
	for i := range code {
		code[i] = r.Uint32() >> (32 - n)
	}
	return code
}
