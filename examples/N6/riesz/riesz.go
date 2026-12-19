// Package riesz computes with positive linear functionals on continuous
// functions with compact support, as in N6 Chapter 12 (alg:rmk-measure and
// alg:rmk-weak).
//
// A positive functional is given as a program: a Go function that takes a
// function f and returns the number Lambda f. The Riesz representation
// theorem gives a measure mu with Lambda f = integral of f dmu. Bounds finds
// mu of an interval from tent functions. An inner tent t lies below the
// indicator of the open interval (a, b), so Lambda t <= mu((a, b)). An outer
// tent T lies above the indicator of the closed interval [a, b], so
// Lambda T >= mu([a, b]). As the width h of the ramps tends to 0, the inner
// values increase to mu((a, b)) and the outer values decrease to mu([a, b]).
//
// RiemannSum integrates f against the measure (1/n) (delta_{1/n} + ... +
// delta_{n/n}), which tends weakly to Lebesgue measure on [0, 1].
package riesz

import "math"

// Func is a real function of one real variable.
type Func func(float64) float64

// Functional is a linear functional given as a program.
type Functional func(f Func) float64

// clamp01 returns x cut to the interval [0, 1].
func clamp01(x float64) float64 {
	return math.Max(0, math.Min(1, x))
}

// InnerTent is 0 outside [a+h, b-h], 1 on [a+2h, b-2h] and linear between.
// Its support [a+h, b-h] lies in (a, b). It needs 4h < b - a.
func InnerTent(a, b, h float64) Func {
	return func(x float64) float64 {
		return clamp01(math.Min((x-a)/h-1, (b-x)/h-1))
	}
}

// OuterTent is 1 on [a, b], 0 outside (a-h, b+h) and linear between.
func OuterTent(a, b, h float64) Func {
	return func(x float64) float64 {
		return clamp01(math.Min((x-a)/h+1, (b-x)/h+1))
	}
}

// Bounds returns, for each width h in hs, the values of the functional on
// the inner and the outer tent of [a, b]: lower[i] <= mu((a, b)) and
// mu([a, b]) <= upper[i].
func Bounds(L Functional, a, b float64, hs []float64) (lower, upper []float64) {
	// region bounds
	for _, h := range hs {
		lower = append(lower, L(InnerTent(a, b, h)))
		upper = append(upper, L(OuterTent(a, b, h)))
	}
	return lower, upper
	// endregion
}

// gauss2 are the nodes of the two-point Gauss rule on [-1, 1].
var gauss2 = 1 / math.Sqrt(3)

// Integral returns the functional f -> integral of f(x) w(x) dx over
// [lo, hi]. It uses the two-point Gauss rule on each of n equal cells,
// which is exact for polynomials of degree 3 on each cell.
func Integral(w Func, lo, hi float64, n int) Functional {
	return func(f Func) float64 {
		step := (hi - lo) / float64(n)
		sum := 0.0
		for i := 0; i < n; i++ {
			mid := lo + (float64(i)+0.5)*step
			for _, s := range []float64{-gauss2, gauss2} {
				x := mid + s*step/2
				sum += f(x) * w(x)
			}
		}
		return sum * step / 2
	}
}

// Eval returns the functional f -> f(c), whose measure is the Dirac
// measure at c.
func Eval(c float64) Functional {
	return func(f Func) float64 { return f(c) }
}

// Sum returns the functional f -> sum of weights[i] * Ls[i](f). With
// nonnegative weights it is positive when each Ls[i] is positive.
func Sum(weights []float64, Ls []Functional) Functional {
	return func(f Func) float64 {
		s := 0.0
		for i, L := range Ls {
			s += weights[i] * L(f)
		}
		return s
	}
}

// RiemannSum returns the integral of f against (1/n) times the sum of the
// Dirac measures at k/n for k = 1, ..., n.
func RiemannSum(f Func, n int) float64 {
	// region weak
	s := 0.0
	for k := 1; k <= n; k++ {
		s += f(float64(k) / float64(n))
	}
	return s / float64(n)
	// endregion
}
