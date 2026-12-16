// Package poisson solves the Dirichlet problem in the unit disc in two ways: by the Poisson integral of the
// boundary values, computed with the trapezoid rule, and by Jacobi relaxation on a square grid.
// See N5, Chapter 8 (alg:harm-poisson and alg:harm-relax).
package poisson

import (
	"errors"
	"math"
)

// Boundary gives the boundary value g(theta) at the point e^{i theta} of the unit circle.
type Boundary func(theta float64) float64

// Kernel returns the Poisson kernel P_r(t) = (1 - r^2) / (1 - 2r cos t + r^2) for 0 <= r < 1.
func Kernel(r, t float64) float64 {
	return (1 - r*r) / (1 - 2*r*math.Cos(t) + r*r)
}

// Integral returns the Poisson integral of g at the point (x, y) of the open unit disc, computed with the
// trapezoid rule on n equally spaced points of the circle.
func Integral(g Boundary, x, y float64, n int) (float64, error) {
	r := math.Hypot(x, y)
	if r >= 1 || n < 1 {
		return 0, errors.New("poisson: need a point of the open disc and n >= 1")
	}
	phi := math.Atan2(y, x)
	// region poisson
	var s float64
	for k := 0; k < n; k++ {
		t := 2 * math.Pi * float64(k) / float64(n)
		s += Kernel(r, phi-t) * g(t)
	}
	return s / float64(n), nil
	// endregion
}

// Grid holds the values of a relaxation on the (m+1) x (m+1) grid of step h = 2/m over the square
// [-1, 1] x [-1, 1]. Inside marks the nodes in the open disc; the other nodes keep the boundary value of the
// nearest point of the circle.
type Grid struct {
	M      int
	H      float64
	U      [][]float64
	Inside [][]bool
}

// Point returns the coordinates of the node (i, j).
func (g *Grid) Point(i, j int) (float64, float64) {
	return -1 + float64(i)*g.H, -1 + float64(j)*g.H
}

// Relax runs Jacobi relaxation for the Dirichlet problem with boundary values b until the largest change in a
// sweep is below tol, or for at most maxIter sweeps. It returns the grid and the number of sweeps.
func Relax(b Boundary, m int, tol float64, maxIter int) (*Grid, int, error) {
	if m < 2 || tol <= 0 {
		return nil, 0, errors.New("poisson: need m >= 2 and tol > 0")
	}
	g := &Grid{M: m, H: 2 / float64(m)}
	g.U = make([][]float64, m+1)
	g.Inside = make([][]bool, m+1)
	for i := 0; i <= m; i++ {
		g.U[i] = make([]float64, m+1)
		g.Inside[i] = make([]bool, m+1)
		for j := 0; j <= m; j++ {
			x, y := g.Point(i, j)
			if math.Hypot(x, y) < 1 && i > 0 && j > 0 && i < m && j < m {
				g.Inside[i][j] = true
			} else {
				g.U[i][j] = b(math.Atan2(y, x))
			}
		}
	}
	next := make([][]float64, m+1)
	for i := range next {
		next[i] = append([]float64(nil), g.U[i]...)
	}
	for it := 1; it <= maxIter; it++ {
		// region relax
		var change float64
		for i := 1; i < m; i++ {
			for j := 1; j < m; j++ {
				if !g.Inside[i][j] {
					continue
				}
				v := (g.U[i-1][j] + g.U[i+1][j] + g.U[i][j-1] + g.U[i][j+1]) / 4
				change = math.Max(change, math.Abs(v-g.U[i][j]))
				next[i][j] = v
			}
		}
		g.U, next = next, g.U
		// endregion
		for i := 1; i < m; i++ {
			copy(next[i], g.U[i])
		}
		if change < tol {
			return g, it, nil
		}
	}
	return g, maxIter, errors.New("poisson: no convergence")
}
