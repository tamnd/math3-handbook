package sensing

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C6/sparse"
)

// region splitting

// Splitting runs n steps of the method of multipliers for basis pursuit. The
// rows of A must be independent.
func Splitting(a [][]float64, y []float64, rho float64, n int) []float64 {
	l := factor(a) // A A^T = L L^T
	z, u := make([]float64, len(a)), make([]float64, len(a))
	for range n {
		v := make([]float64, len(a))
		for j := range v {
			v[j] = z[j] - u[j]
		}
		r := Image(a, v)
		for i := range r {
			r[i] = y[i] - r[i]
		}
		w := solve(l, r)
		for j := range v {
			x := v[j] + Dot(a[j], w) // the point of Ax = y next to v
			z[j] = sparse.Soft(x+u[j], 1/rho)
			u[j] += x - z[j]
		}
	}
	return z
}

// endregion

// factor returns the lower triangular L with A A^T = L L^T.
func factor(a [][]float64) [][]float64 {
	m := len(a[0])
	l := make([][]float64, m)
	for i := range l {
		l[i] = make([]float64, i+1)
		for _, c := range a {
			for j := range l[i] {
				l[i][j] += c[i] * c[j]
			}
		}
	}
	for i := range l {
		for j := range l[i] {
			s := l[i][j] - Dot(l[i][:j], l[j][:j])
			if j < i {
				l[i][j] = s / l[j][j]
			} else {
				l[i][i] = math.Sqrt(s)
			}
		}
	}
	return l
}

// solve returns the solution w of L L^T w = r.
func solve(l [][]float64, r []float64) []float64 {
	w := append([]float64(nil), r...)
	for i := range w {
		w[i] = (w[i] - Dot(l[i][:i], w[:i])) / l[i][i]
	}
	for i := len(w) - 1; i >= 0; i-- {
		for j := i + 1; j < len(w); j++ {
			w[i] -= l[j][i] * w[j]
		}
		w[i] /= l[i][i]
	}
	return w
}
