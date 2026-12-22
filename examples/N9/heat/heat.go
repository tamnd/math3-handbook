// Package heat computes solutions of the heat equation u_t = u_xx on the
// line and on an interval. It has the code for N9, Chapter 5: Convolve is
// alg:pht-convolve, and Explicit and Implicit are the two schemes of
// alg:pht-schemes.
package heat

import "math"

// Kernel returns the heat kernel K_t(x) in one space dimension, for t > 0.
func Kernel(x, t float64) float64 {
	return math.Exp(-x*x/(4*t)) / math.Sqrt(4*math.Pi*t)
}

// region convolve

// Convolve returns the trapezoid rule with m panels for the integral of
// K_t(x-y) g(y) over the interval [a, b], for t > 0.
func Convolve(g func(float64) float64, a, b, x, t float64, m int) float64 {
	h := (b - a) / float64(m)
	sum := (Kernel(x-a, t)*g(a) + Kernel(x-b, t)*g(b)) / 2
	for i := 1; i < m; i++ {
		y := a + float64(i)*h
		sum += Kernel(x-y, t) * g(y)
	}
	return h * sum
}

// endregion

// Layer returns the temperature at x at the time t > 0 that starts as 1
// for |x| < 1 and as 0 for |x| > 1.
func Layer(x, t float64) float64 {
	s := math.Sqrt(4 * t)
	return (math.Erf((x+1)/s) - math.Erf((x-1)/s)) / 2
}

// region explicit

// Explicit does the given number of steps of the explicit scheme with
// lambda = tau/h^2, and keeps the two end values.
func Explicit(u []float64, lambda float64, steps int) []float64 {
	u = append([]float64(nil), u...)
	next := append([]float64(nil), u...)
	for ; steps > 0; steps-- {
		for j := 1; j < len(u)-1; j++ {
			next[j] = lambda*u[j-1] + (1-2*lambda)*u[j] + lambda*u[j+1]
		}
		u, next = next, u
	}
	return u
}

// endregion

// region implicit

// Implicit does the same with the implicit scheme. Each step solves the
// linear system by elimination from the left and substitution from the right.
func Implicit(u []float64, lambda float64, steps int) []float64 {
	u = append([]float64(nil), u...)
	n := len(u) - 1
	c := make([]float64, n)
	for ; steps > 0; steps-- {
		for j := 1; j < n; j++ {
			d := 1 + 2*lambda - lambda*c[j-1]
			c[j] = lambda / d
			u[j] = (u[j] + lambda*u[j-1]) / d
		}
		for j := n - 1; j > 0; j-- {
			u[j] += c[j] * u[j+1]
		}
	}
	return u
}

// endregion
