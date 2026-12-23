// Package spectral computes the examples of N16 Chapter 7: the correlations
// of the Thue-Morse sequence as fractions (alg:kpm-morse), the periodogram of
// a sequence (alg:kpm-periodogram), and the sequences and densities that the
// chapter compares.
package spectral

import (
	"math"
	"math/big"
	"math/bits"
	"math/cmplx"
	"slices"
)

// region correlations

// Correlations returns the numbers gamma(0), ..., gamma(n) of the
// Thue-Morse sequence as exact fractions, for n >= 1.
func Correlations(n int) []*big.Rat {
	g := []*big.Rat{big.NewRat(1, 1), big.NewRat(-1, 3)}
	for i := 2; i <= n; i++ {
		k := i / 2
		if i%2 == 0 {
			g = append(g, g[k])
			continue
		}
		s := new(big.Rat).Add(g[k], g[k+1])
		g = append(g, s.Mul(s, big.NewRat(-1, 2)))
	}
	return g
}

// endregion

// MeanSquares returns the mean of gamma(k)^2 over 0 <= k < n.
func MeanSquares(n int) float64 {
	sum := 0.0
	for _, q := range Correlations(n)[:n] {
		v, _ := q.Float64()
		sum += v * v
	}
	return sum / float64(n)
}

// region transform

// Transform returns the sums of a[k] e^(-2 pi i j k / n) over k, for
// 0 <= j < n. The length n of a must be a power of 2.
func Transform(a []complex128) []complex128 {
	n := len(a)
	if n == 1 {
		return []complex128{a[0]}
	}
	even := make([]complex128, n/2)
	odd := make([]complex128, n/2)
	for k := range n / 2 {
		even[k], odd[k] = a[2*k], a[2*k+1]
	}
	e, o := Transform(even), Transform(odd)
	out := make([]complex128, n)
	for j := range n / 2 {
		w := cmplx.Rect(1, -2*math.Pi*float64(j)/float64(n)) * o[j]
		out[j], out[j+n/2] = e[j]+w, e[j]-w
	}
	return out
}

// endregion

// Periodogram returns the values I_N(j/m) for 0 <= j < m, where N is the
// length of s and m >= N is a power of 2.
func Periodogram(s []float64, m int) []float64 {
	a := make([]complex128, m)
	for k, v := range s {
		a[k] = complex(v, 0)
	}
	out := make([]float64, m)
	for j, z := range Transform(a) {
		out[j] = (real(z)*real(z) + imag(z)*imag(z)) / float64(len(s))
	}
	return out
}

// Golden is the angle of the rotation of Section 7.1.
var Golden = (math.Sqrt(5) - 1) / 2

// Rotation returns n terms: 1 if k alpha mod 1 is below 1/2, and -1 if not.
func Rotation(alpha float64, n int) []float64 {
	return sequence(n, func(k int) bool {
		_, x := math.Modf(float64(k) * alpha)
		return x < 0.5
	})
}

// ThueMorse returns n terms: 1 if k has an even number of ones in base 2.
func ThueMorse(n int) []float64 {
	return sequence(n, func(k int) bool { return bits.OnesCount(uint(k))%2 == 0 })
}

// RudinShapiro returns n terms: 1 if the word 11 occurs an even number of
// times in k in base 2.
func RudinShapiro(n int) []float64 {
	return sequence(n, func(k int) bool { return bits.OnesCount(uint(k&(k>>1)))%2 == 0 })
}

// Coin returns n signs from the generator SplitMix64 with the given seed.
func Coin(seed uint64, n int) []float64 {
	state := seed
	return sequence(n, func(int) bool {
		state += 0x9e3779b97f4a7c15
		z := state
		z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
		z = (z ^ (z >> 27)) * 0x94d049bb133111eb
		return (z^(z>>31))>>63 == 0
	})
}

func sequence(n int, plus func(int) bool) []float64 {
	s := make([]float64, n)
	for k := range s {
		s[k] = -1
		if plus(k) {
			s[k] = 1
		}
	}
	return s
}

// Correlation returns the mean of s[k+n] s[k] over all k with k+n < len(s).
func Correlation(s []float64, n int) float64 {
	sum := 0.0
	for k := range len(s) - n {
		sum += s[k+n] * s[k]
	}
	return sum / float64(len(s)-n)
}

// Max returns the largest value of p and its first index.
func Max(p []float64) (float64, int) {
	v := slices.Max(p)
	return v, slices.Index(p, v)
}

// Mean returns the mean of p.
func Mean(p []float64) float64 {
	sum := 0.0
	for _, v := range p {
		sum += v
	}
	return sum / float64(len(p))
}

// TopShare returns the share of the sum of p that the largest values carry.
// It takes one percent of the points, rounded down, and at least one point.
func TopShare(p []float64) float64 {
	q := slices.Clone(p)
	slices.Sort(q)
	top := q[len(q)-max(1, len(q)/100):]
	return Mean(top) * float64(len(top)) / (Mean(p) * float64(len(p)))
}

// MarkovDensity returns the density of the spectral measure of the Markov
// example in Section 7.3 at x.
func MarkovDensity(x float64) float64 {
	return 5.0 / 36 * 0.84 / (1.16 - 0.8*math.Cos(2*math.Pi*x))
}
