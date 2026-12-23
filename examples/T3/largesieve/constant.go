// Package largesieve computes the best constant in the large sieve
// inequality, the bound of the sieve for a set that misses classes modulo
// primes, and the numbers of Chapter 10 of T3.
package largesieve

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
)

// Farey returns the fractions a/q with 1 <= a <= q <= Q and gcd(a, q) = 1.
func Farey(Q int) []float64 {
	var points []float64
	for q := 1; q <= Q; q++ {
		for a := 1; a <= q; a++ {
			if characters.GCD(a, q) == 1 {
				points = append(points, float64(a)/float64(q))
			}
		}
	}
	return points
}

// Circle returns the distance from x to the nearest integer.
func Circle(x float64) float64 { return math.Abs(x - math.Round(x)) }

// Gap returns the least distance modulo 1 of two of the points.
func Gap(points []float64) float64 {
	gap := math.Inf(1)
	for r, x := range points {
		for _, y := range points[:r] {
			gap = min(gap, Circle(x-y))
		}
	}
	return gap
}

// Sum returns S(x), the sum of a[n-1] e(nx) for n = 1, ..., len(a).
func Sum(a []float64, x float64) complex128 {
	var s complex128
	for i, c := range a {
		s += complex(c, 0) * cmplx.Rect(1, 2*math.Pi*math.Mod(float64(i+1)*x, 1))
	}
	return s
}

// Energy returns the sum of the squares of the numbers a[i].
func Energy(a []float64) float64 {
	s := 0.0
	for _, c := range a {
		s += c * c
	}
	return s
}

// Ratio returns the sum of |S(x)|² over the points, divided by the energy of a.
func Ratio(a, points []float64) float64 {
	s := 0.0
	for _, x := range points {
		v := cmplx.Abs(Sum(a, x))
		s += v * v
	}
	return s / Energy(a)
}

// Kernel returns the matrix with the entries sin(πNt)/sin(πt), t = x_r - x_s, and with N on the diagonal.
func Kernel(points []float64, N int) [][]float64 {
	K := make([][]float64, len(points))
	for r, x := range points {
		K[r] = make([]float64, len(points))
		for s, y := range points {
			if K[r][s] = float64(N); r != s {
				K[r][s] = math.Sin(math.Pi*float64(N)*(x-y)) / math.Sin(math.Pi*(x-y))
			}
		}
	}
	return K
}

// region power

// Power returns the quotient x·Kx / x·x after the given number of steps x -> Kx, for a symmetric matrix K.
func Power(K [][]float64, steps int) float64 {
	x := make([]float64, len(K))
	for r := range x {
		x[r] = 1 + 1/float64(r+2)
	}
	quotient := 0.0
	for range steps {
		y := make([]float64, len(K))
		xy := 0.0
		for r, row := range K {
			for s, k := range row {
				y[r] += k * x[s]
			}
			xy += x[r] * y[r]
		}
		quotient = xy / Energy(x)
		size := math.Sqrt(Energy(y))
		for r := range y {
			x[r] = y[r] / size
		}
	}
	return quotient
}

// endregion

// TraceBound returns the root of order 2^k of the trace of K^(2^k). For a symmetric matrix with no negative
// eigenvalue this is at least the largest eigenvalue, and larger at most by the factor R^(1/2^k).
func TraceBound(K [][]float64, k int) float64 {
	scale := 0.0 // the logarithm of the factor that we took out
	for range k {
		size := 0.0
		for r := range K {
			size = max(size, K[r][r])
		}
		P := make([][]float64, len(K))
		for r := range P {
			P[r] = make([]float64, len(K))
			for t, a := range K[r] {
				for s, b := range K[t] {
					P[r][s] += a / size * (b / size)
				}
			}
		}
		K, scale = P, 2*(scale+math.Log(size))
	}
	trace := 0.0
	for r := range K {
		trace += K[r][r]
	}
	return math.Exp((scale + math.Log(trace)) / math.Exp2(float64(k)))
}

// BestConstant returns two bounds for the largest value of Ratio for sums with N terms: the quotient of the power
// method, and the bound by the trace.
func BestConstant(points []float64, N int) (below, above float64) {
	K := Kernel(points, N)
	return Power(K, 2000), TraceBound(K, 16)
}
