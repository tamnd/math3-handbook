// Package conservation computes entropy solutions of scalar conservation laws
// u_t + f(u)_x = 0, for Chapter 10 of volume N9: Godunov's scheme for a convex
// flux f, and the Lax-Oleinik formula for Burgers' equation, f(u) = u^2/2.
package conservation

import "math"

// Convex is a strictly convex flux F whose smallest value is at Low.
type Convex struct {
	F   func(float64) float64
	Low float64
}

// Burgers is the flux u^2/2.
var Burgers = Convex{F: func(u float64) float64 { return u * u / 2 }}

// Flux returns the flux at x = 0 in the solution of the Riemann problem with
// the state a on the left and b on the right.
//
// region step
func (c Convex) Flux(a, b float64) float64 {
	return math.Max(c.F(math.Max(a, c.Low)), c.F(math.Min(b, c.Low)))
}

func (c Convex) Step(u []float64, mu float64) []float64 {
	n := len(u)
	v := make([]float64, n)
	left := c.Flux(u[0], u[0])
	for j := range v {
		right := c.Flux(u[j], u[min(j+1, n-1)])
		v[j] = u[j] - mu*(right-left)
		left = right
	}
	return v
}

// endregion

// Wrong is one step of the scheme that discretizes u u_x and not (u^2/2)_x,
// for values u >= 0.
func Wrong(u []float64, mu float64) []float64 {
	v := append([]float64(nil), u...)
	for j := 1; j < len(u); j++ {
		v[j] = u[j] - mu*u[j]*(u[j]-u[j-1])
	}
	return v
}

// Run applies a step function k times.
func Run(step func([]float64, float64) []float64, u []float64, mu float64, k int) []float64 {
	for ; k > 0; k-- {
		u = step(u, mu)
	}
	return u
}

// LaxOleinik returns the solution of Burgers' equation at the time t > 0 at the
// increasing points x. The values G[j] at y0 + j*h are an integral of the data.
func LaxOleinik(G []float64, y0, h, t float64, x []float64) []float64 {
	u := make([]float64, len(x))
	// region search
	var solve func(lo, hi, first, last int)
	solve = func(lo, hi, first, last int) {
		if lo > hi {
			return
		}
		mid, best, at := (lo+hi)/2, math.Inf(1), first
		for j := first; j <= last; j++ {
			d := x[mid] - (y0 + float64(j)*h)
			if a := d*d/(2*t) + G[j]; a < best {
				best, at = a, j
			}
		}
		u[mid] = (x[mid] - (y0 + float64(at)*h)) / t
		solve(lo, mid-1, first, at)
		solve(mid+1, hi, at, last)
	}
	solve(0, len(x)-1, 0, len(G)-1)
	// endregion
	return u
}

// Variation returns the sum of |u[j+1] - u[j]|.
func Variation(u []float64) float64 {
	s := 0.0
	for j := 1; j < len(u); j++ {
		s += math.Abs(u[j] - u[j-1])
	}
	return s
}

// Box returns the entropy solution of Burgers' equation with the data 1 on
// [0, 1] and 0 elsewhere, for t > 0.
func Box(x, t float64) float64 {
	front := 1 + t/2
	if t > 2 {
		front = math.Sqrt(2 * t)
	}
	if x <= 0 || x > front {
		return 0
	}
	return math.Min(1, x/t)
}

// BoxMean returns the mean of Box(., t) over the interval from a to b.
func BoxMean(a, b, t float64) float64 {
	area := func(x float64) float64 { // the integral of Box from 0 to x
		front := 1 + t/2
		if t > 2 {
			front = math.Sqrt(2 * t)
		}
		x = math.Max(0, math.Min(x, front))
		if x <= t {
			return x * x / (2 * t)
		}
		return x - t/2
	}
	return (area(b) - area(a)) / (b - a)
}
