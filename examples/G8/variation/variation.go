// Package variation computes the index of a geodesic from the index form, and cut points of a surface from a fan of
// geodesics (Section 7.9 of G8). It takes geodesics and Jacobi fields from the package jacobi of Chapter 5.
//
// The index form of a geodesic of unit speed is I(V, W) = integral of <V', W'> - <R(V, c')c', W> dt.
package variation

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G8/curvature"
	"github.com/tamnd/math3-handbook/examples/G8/jacobi"
)

// region index

// Index returns the number of negative eigenvalues of the matrix of I on the normal fields that vanish at 0 and at
// length and are linear on each of n equal pieces, in a parallel orthonormal frame. There r(t) is the matrix of R_c.
// The integrals over a piece use the 3 points of Gauss. If a pivot is almost 0, the second value is false.
func Index(r func(t float64) [][]float64, length float64, n int) (int, bool) {
	h, m := length/float64(n), len(r(0))
	a := make([][]float64, (n-1)*m)
	for i := range a {
		a[i] = make([]float64, len(a))
	}
	add := func(p, q, b, c int, v float64) { // the nodes 0 and n carry no field
		if p > 0 && q > 0 && p < n && q < n {
			a[(p-1)*m+b][(q-1)*m+c] += v
		}
	}
	for i := range n {
		for b := range m {
			add(i, i, b, b, 1/h)
			add(i+1, i+1, b, b, 1/h)
			add(i, i+1, b, b, -1/h)
			add(i+1, i, b, b, -1/h)
		}
		for g, x := range []float64{0.5 - math.Sqrt(0.15), 0.5, 0.5 + math.Sqrt(0.15)} {
			w, R, f := h*[]float64{5, 8, 5}[g]/18, r((float64(i)+x)*h), []float64{1 - x, x}
			for k := range 4 {
				for b := range m {
					for c := range m {
						add(i+k/2, i+k%2, b, c, -w*f[k/2]*f[k%2]*R[b][c])
					}
				}
			}
		}
	}
	return negative(a, 2*m, 1e-9/h)
}

// endregion

// negative eliminates below the diagonal of a symmetric matrix with entries only for |i - j| < band, and counts the
// negative pivots. By Sylvester's law this is the number of negative eigenvalues. A pivot below eps stops it.
func negative(a [][]float64, band int, eps float64) (int, bool) {
	count := 0
	for p := range a {
		if math.Abs(a[p][p]) < eps {
			return count, false
		}
		if a[p][p] < 0 {
			count++
		}
		end := min(p+band, len(a))
		for i := p + 1; i < end; i++ {
			s := a[i][p] / a[p][p]
			for j := p; j < end; j++ {
				a[i][j] -= s * a[p][j]
			}
		}
	}
	return count, true
}

// Along returns the matrices of R_c in the parallel frame along the geodesic with the point x and the unit velocity
// v, for calls with growing times. One step of order 4 leads from each time to the next.
func Along(g jacobi.Metric, x, v []float64) func(t float64) [][]float64 {
	s, now := jacobi.Start(g, x, v), 0.0
	return func(t float64) [][]float64 {
		if t > now {
			s, now = jacobi.Integrate(g, s, t-now, 1), t
		}
		_, _, R := curvature.Riemann(g, s.X)
		m := make([][]float64, len(s.E))
		for a := range m {
			m[a] = make([]float64, len(s.E))
			for b := range m[a] {
				for i := range x {
					for j := range x {
						for k := range x {
							for l := range x {
								m[a][b] += R[i][j][k][l] * s.E[a][i] * s.V[j] * s.V[k] * s.E[b][l]
							}
						}
					}
				}
			}
		}
		return m
	}
}
