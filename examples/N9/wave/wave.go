// Package wave computes solutions of the wave equation. It has the code for
// N9, Chapter 6: Kirchhoff is alg:pwv-kirchhoff, for the equation in three
// space dimensions with the speed 1, and Leapfrog is alg:pwv-leapfrog, for
// the equation on a line.
package wave

import "github.com/tamnd/math3-handbook/examples/N9/laplace"

// Point is a point of R^3.
type Point = laplace.Point

// region kirchhoff

// Kirchhoff returns u(x, t) in R^3 for the data g and h, with the gradient
// of g, by a rule with m heights and 2m angles.
func Kirchhoff(g func(Point) float64, grad func(Point) Point,
	h func(Point) float64, x Point, t float64, m int) float64 {
	return laplace.Mean(func(y Point) float64 {
		d := grad(y)
		s := g(y) + t*h(y)
		for i := range y {
			s += d[i] * (y[i] - x[i])
		}
		return s
	}, x, t, m)
}

// endregion

// region leapfrog

// Leapfrog returns the row number steps >= 1 of the leapfrog scheme with
// the Courant number lambda, from the rows 0 and 1. These rows must have
// the same end values, which are kept.
func Leapfrog(u0, u1 []float64, lambda float64, steps int) []float64 {
	old := append([]float64(nil), u0...)
	now := append([]float64(nil), u1...)
	for ; steps > 1; steps-- {
		for j := 1; j < len(now)-1; j++ {
			old[j] = 2*now[j] - old[j]
		}
		for j := 1; j < len(now)-1; j++ {
			old[j] += lambda * lambda * (now[j+1] - 2*now[j] + now[j-1])
		}
		old, now = now, old
	}
	return now
}

// endregion

// Start returns the row 1 of the leapfrog scheme for the initial values g
// and the initial speeds h at the grid points, by Taylor's formula. The end
// values of g are kept.
func Start(g, h []float64, lambda, tau float64) []float64 {
	u := append([]float64(nil), g...)
	for j := 1; j < len(g)-1; j++ {
		u[j] += tau*h[j] + lambda*lambda/2*(g[j+1]-2*g[j]+g[j-1])
	}
	return u
}
