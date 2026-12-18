// Package limits computes the numbers of N6 Chapter 6: the integrals of the
// envelopes of the three sequences that lose their mass (alg:mct-escape), and
// the series and the integral of the sophomore's dream (alg:mct-sophomore).
package limits

import (
	"math"
	"math/big"
)

// Envelopes returns the exact integrals of the smallest envelopes of the
// three sequences of Section 6.1, cut off at the level K:
//
//   - slide: the envelope of 1_[n, n+1] is 1 on [0, infinity); its integral
//     over [0, K] is K;
//   - spread: the envelope of (1/n) 1_[0, n] is 1/k on (k-1, k]; its integral
//     over [0, K] is the harmonic number H_K;
//   - spike: the envelope of n 1_(0, 1/n) is k on (1/(k+1), 1/k), up to a
//     null set; its integral over (1/(K+1), 1] is H_(K+1) - 1.
func Envelopes(k int) (slide, spread, spike *big.Rat) {
	slide = big.NewRat(int64(k), 1)
	// region escape
	spread, spike = new(big.Rat), new(big.Rat)
	for j := int64(1); j <= int64(k); j++ {
		spread.Add(spread, big.NewRat(1, j))
		width := new(big.Rat).Sub(big.NewRat(1, j), big.NewRat(1, j+1))
		spike.Add(spike, width.Mul(width, big.NewRat(j, 1)))
	}
	// endregion
	return slide, spread, spike
}

// Sophomore returns the partial sum S_N = 1^-1 + 2^-2 + ... + N^-N, the bound
// (N+1)^-N / N for the rest of the series, and the midpoint rule with M cells
// for the integral of x^-x over [0, 1].
func Sophomore(n, m int) (sum, tail, quad float64) {
	// region sophomore
	for k := 1; k <= n; k++ {
		sum += math.Pow(float64(k), -float64(k))
	}
	tail = math.Pow(float64(n+1), -float64(n)) / float64(n)
	h := 1 / float64(m)
	for i := 0; i < m; i++ {
		x := (float64(i) + 0.5) * h
		quad += math.Pow(x, -x) * h
	}
	// endregion
	return sum, tail, quad
}
