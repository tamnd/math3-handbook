// Package uniformize computes Green's function of a plane region on a grid of
// squares by raising a subharmonic function, and distances in the hyperbolic
// plane, the algorithms of G6 Chapter 9. Green is a discrete form of Perron's
// method (alg:unfm-discrete-perron), and Distance uses the half-plane
// (alg:unfm-hyperbolic-distance).
package uniformize

import (
	"math"
	"math/cmplx"
)

// region perron

// Green works on the grid of (n+1) x (n+1) points of the square [-1, 1]^2,
// with the pole at the centre; n must be even. A point is inner if inside
// says so and it is not on the edge of the square. Green returns the values
// and the number of sweeps. No value changes by more than tol in the last one.
func Green(n int, inside func(x, y float64) bool, tol float64) ([][]float64, int) {
	h := 2 / float64(n)
	v := make([][]float64, n+1)
	var inner [][2]int
	for i := range v {
		v[i] = make([]float64, n+1)
		for j := range v[i] {
			if 0 < i && i < n && 0 < j && j < n && inside(float64(i)*h-1, float64(j)*h-1) {
				inner = append(inner, [2]int{i, j})
			}
		}
	}
	for sweep := 1; ; sweep++ {
		move := 0.0
		for _, p := range inner {
			i, j := p[0], p[1]
			m := (v[i-1][j] + v[i+1][j] + v[i][j-1] + v[i][j+1]) / 4
			if i == n/2 && j == n/2 {
				m += math.Pi / 2
			}
			move = max(move, m-v[i][j])
			v[i][j] = m
		}
		if move <= tol {
			return v, sweep
		}
	}
}

// endregion

// region distance

// Distance returns the hyperbolic distance of two points of the upper
// half-plane.
func Distance(z, w complex128) float64 {
	rho := cmplx.Abs(z-w) / cmplx.Abs(z-cmplx.Conj(w))
	return 2 * math.Atanh(rho)
}

// endregion

// ToDisc maps the upper half-plane onto the unit disc with i going to 0.
func ToDisc(z complex128) complex128 {
	return (z - 1i) / (z + 1i)
}

// DiscDistance returns the hyperbolic distance of two points of the unit disc.
func DiscDistance(z, w complex128) float64 {
	return 2 * math.Atanh(cmplx.Abs((z-w)/(1-cmplx.Conj(w)*z)))
}
