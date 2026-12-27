package tauber

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/N23/eulermac"
)

// Kernel returns K(v) = 2k(v) - k(v-1) - k(v-sqrt 2), where k(v) is the
// integer part of e^v times e^(-v).
func Kernel(v float64) float64 {
	k := func(v float64) float64 { return math.Floor(math.Exp(v)) * math.Exp(-v) }
	return 2*k(v) - k(v-1) - k(v-math.Sqrt2)
}

// Factor returns 2 - e^(-z) - e^(-z sqrt 2).
func Factor(z complex128) complex128 {
	return 2 - cmplx.Exp(-z) - cmplx.Exp(-z*math.Sqrt2)
}

// Integral returns the integral of K(v) e^(-2 pi i v xi) over 0 <= v <= V, and
// a bound for the integral over v > V. Here V >= 2.
func Integral(xi, V float64) (complex128, float64) {
	z := complex(0, 2*math.Pi*xi)
	// region integral
	// part returns the integral of k(v) e^(-zv) over [0, W]. The part of the
	// term 1 of floor(e^v) that belongs to n begins at v = ln n.
	part := func(W float64) complex128 {
		var sum complex128
		N := math.Floor(math.Exp(W))
		for n := N; n >= 1; n-- {
			sum += cmplx.Exp(-z*complex(math.Log(n), 0)) / complex(n, 0)
		}
		return (sum - complex(N, 0)*cmplx.Exp(-(1+z)*complex(W, 0))) / (1 + z)
	}
	s := 2*part(V) - cmplx.Exp(-z)*part(V-1) - cmplx.Exp(-z*math.Sqrt2)*part(V-math.Sqrt2)
	return s, (math.E + math.Exp(math.Sqrt2)) * math.Exp(-V)
	// endregion
}

// Transform returns the transform of K at xi from the formula with zeta.
func Transform(xi float64) complex128 {
	if xi == 0 {
		return 1 + math.Sqrt2
	}
	z := complex(0, 2*math.Pi*xi)
	zeta, _ := eulermac.Zeta(1+z, 1e-13, 12)
	return Factor(z) * zeta / (1 + z)
}

// Minima returns the points of [a, b] near which f has a local minimum. It
// looks for them on a grid with the given step and then divides the interval
// between the two neighbors, on which it expects one minimum.
func Minima(f func(float64) float64, a, b, step float64) []float64 {
	var points []float64
	// region minima
	n := int(math.Round((b - a) / step))
	at := func(i int) float64 { return a + float64(i)*step }
	for i := 1; i < n; i++ {
		if f(at(i)) > f(at(i-1)) || f(at(i)) > f(at(i+1)) {
			continue
		}
		lo, hi := at(i-1), at(i+1)
		for hi-lo > 1e-9 {
			p, q := lo+(hi-lo)/3, hi-(hi-lo)/3
			if f(p) < f(q) {
				hi = q
			} else {
				lo = p
			}
		}
		points = append(points, (lo+hi)/2)
	}
	// endregion
	return points
}

// Above tells if a walk from a to b proves f >= m on [a, b], when L is a
// bound for the slope of f. It returns also the number of steps.
func Above(f func(float64) float64, a, b, L, m float64) (steps int, ok bool) {
	// region above
	for x := a; x < b; steps++ {
		next := x + (f(x)-m)/L
		if next <= x {
			return steps, false
		}
		x = next
	}
	return steps, true
	// endregion
}
