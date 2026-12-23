// Package critical has the programs for Chapter 12 of T3: Gram points, the method of Turing for a complete list of
// zeros, the spacings of the zeros, and small checks of statements that are equivalent to the Riemann hypothesis.
package critical

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

// Gram returns the Gram point g_n for n >= -1, the number t > 7 with ϑ(t) = nπ. The function ϑ is convex there, so
// Newton's method goes down to g_n from every start on its right side.
func Gram(n int) float64 {
	// region gram
	t := 2 * math.Pi * math.E * math.Max(math.E, float64(n+1))
	for {
		slope := math.Log(t/(2*math.Pi)) / 2
		step := (zeta.Theta(t) - math.Pi*float64(n)) / slope
		t -= step
		if math.Abs(step) < 1e-11*t {
			return t
		}
	}
	// endregion
}

// GramFailures returns the numbers n with first <= n <= last at which Gram's law fails, so (-1)^n Z(g_n) < 0. The
// second result is the number of points at which the bounds for the errors do not prove a sign.
func GramFailures(first, last int) (bad []int, open int) {
	// region law
	for n := first; n <= last; n++ {
		g := Gram(n)
		sign := zeta.SignZ(g, int(g)+20, 4)
		if n%2 != 0 {
			sign = -sign
		}
		switch sign {
		case 0:
			open++
		case -1:
			bad = append(bad, n)
		}
	}
	return bad, open
	// endregion
}

// Areas returns the integrals of the positive part and of the negative part of Z over [a, b], both with their signs.
// The list must contain the zeros of Z in this interval in increasing order. It uses Simpson's rule between two zeros.
func Areas(a, b float64, zeros []float64) (plus, minus float64) {
	ends := []float64{a}
	for _, g := range zeros {
		if a < g && g < b {
			ends = append(ends, g)
		}
	}
	ends = append(ends, b)
	for i := 1; i < len(ends); i++ {
		v := simpson(zeta.HardyZ, ends[i-1], ends[i], 2*int(math.Ceil(10*(ends[i]-ends[i-1])))+6)
		plus += math.Max(v, 0)
		minus += math.Min(v, 0)
	}
	return plus, minus
}

// simpson returns the integral of f over [a, b] by Simpson's rule with an even number n of steps.
func simpson(f func(float64) float64, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	s := f(a) + f(b)
	for i := 1; i < n; i++ {
		s += float64(2+2*(i%2)) * f(a+float64(i)*h)
	}
	return s * h / 3
}

// Spacings returns the normalized spacings (γ' - γ) log(γ/2π)/2π of neighbors in the list of heights.
func Spacings(heights []float64) []float64 {
	var d []float64
	for i := 1; i < len(heights); i++ {
		g := heights[i-1]
		d = append(d, (heights[i]-g)*math.Log(g/(2*math.Pi))/(2*math.Pi))
	}
	return d
}
