// Package basins computes the basins of Newton's method for the system
// x^3 - 3xy^2 = 1, 3x^2y - y^3 = 0, which is the equation z^3 = 1 for
// z = x + iy, as in the figure n2-newton-basins of N2 Chapter 8.
package basins

import (
	"math"
	"math/cmplx"
)

// Roots are the three solutions of z^3 = 1: 1 and (-1 ± i√3)/2.
var Roots = [3]complex128{
	1,
	complex(-0.5, math.Sqrt(3)/2),
	complex(-0.5, -math.Sqrt(3)/2),
}

// Step is one Newton step for F(x, y) = (x^3 - 3xy^2 - 1, 3x^2y - y^3).
// The Jacobian matrix of F at (x, y) is [[a, -b], [b, a]] with
// a + ib = 3z^2, so solving DF s = -F is the division by 3z^2, and the
// step is z - (z^3 - 1)/(3z^2).
func Step(z complex128) complex128 {
	return z - (z*z*z-1)/(3*z*z)
}

// Basin runs Newton's method from z for at most maxIter steps. It returns
// the index of the root that the iterates come within tol of, and the number
// of steps, or -1 if they do not come near a root (or hit z = 0, where the
// Jacobian matrix is singular).
func Basin(z complex128, tol float64, maxIter int) (root, steps int) {
	// region basin
	for k := 0; k <= maxIter; k++ {
		for i, r := range Roots {
			if cmplx.Abs(z-r) < tol {
				return i, k
			}
		}
		if z == 0 {
			return -1, k // DF(0) is the zero matrix
		}
		z = Step(z)
	}
	return -1, maxIter
	// endregion
}

// Grid returns the basin of each point of an n by n grid of the square
// [x0, x1] by [y0, y1]: Grid(...)[j][i] is the basin of the centre of cell
// (i, j), counted from the lower left corner.
func Grid(x0, x1, y0, y1 float64, n, maxIter int) [][]int {
	g := make([][]int, n)
	for j := range g {
		g[j] = make([]int, n)
		y := y0 + (float64(j)+0.5)*(y1-y0)/float64(n)
		for i := range g[j] {
			x := x0 + (float64(i)+0.5)*(x1-x0)/float64(n)
			g[j][i], _ = Basin(complex(x, y), 1e-6, maxIter)
		}
	}
	return g
}
