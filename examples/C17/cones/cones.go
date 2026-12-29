// Package cones computes the examples of C17 Chapter 8, "Conic programs".
//
// It tests membership in the Lorentz cone, the exponential cone, the power
// cone and their dual cones, and in the cone of positive semidefinite
// matrices. It solves the problem of the three towns, builds the polygons of
// Ben-Tal and Nemirovski from folds, reduces the rank of a solution of a
// semidefinite system, and computes the semidefinite bound for a cut on the
// cycle of five vertices.
package cones

import (
	"math"
	"sort"
)

// Dot returns the inner product of two vectors of the same length.
func Dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

// InLorentz reports whether v = (x, t) lies in the Lorentz cone, that is
// whether |x| <= t, up to the tolerance tol.
func InLorentz(v []float64, tol float64) bool {
	n := len(v) - 1
	return math.Sqrt(Dot(v[:n], v[:n])) <= v[n]+tol
}

// InExp reports whether (x, y, z) lies in the exponential cone, the closure
// of the set with y > 0 and y exp(x/y) <= z.
// region exp
func InExp(x, y, z, tol float64) bool {
	switch {
	case y > tol:
		return y*math.Exp(x/y) <= z+tol
	case y >= -tol: // the rays that the closure adds
		return x <= tol && z >= -tol
	}
	return false
}

// InExpDual reports whether (u, v, w) lies in the dual of the exponential
// cone: u < 0 and -u exp(v/u) <= e w, or u = 0 and v, w >= 0.
func InExpDual(u, v, w, tol float64) bool {
	switch {
	case u < -tol:
		return -u*math.Exp(v/u) <= math.E*w+tol
	case u <= tol:
		return v >= -tol && w >= -tol
	}
	return false
}

// endregion

// InPow reports whether (x, y, z) lies in the power cone with x, y >= 0 and
// |z| <= x^a y^(1-a), for 0 < a < 1.
func InPow(a, x, y, z, tol float64) bool {
	if x < -tol || y < -tol {
		return false
	}
	return math.Abs(z) <= math.Pow(math.Max(x, 0), a)*math.Pow(math.Max(y, 0), 1-a)+tol
}

// InPowDual reports whether (u, v, w) lies in the dual of the power cone,
// with u, v >= 0 and |w| <= (u/a)^a (v/(1-a))^(1-a).
func InPowDual(a, u, v, w, tol float64) bool {
	if u < -tol || v < -tol {
		return false
	}
	return math.Abs(w) <= math.Pow(math.Max(u, 0)/a, a)*math.Pow(math.Max(v, 0)/(1-a), 1-a)+tol
}

// Eigen returns the eigenvalues of the symmetric matrix a in decreasing
// order, and a matrix whose column j is a unit eigenvector for value j. It
// uses the cyclic Jacobi method and does not change a.
func Eigen(a [][]float64) ([]float64, [][]float64) {
	n := len(a)
	m := make([][]float64, n)
	v := make([][]float64, n)
	for i := range m {
		m[i] = append([]float64(nil), a[i]...)
		v[i] = make([]float64, n)
		v[i][i] = 1
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				off += m[i][j] * m[i][j]
			}
		}
		if off < 1e-30 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if math.Abs(m[p][q]) < 1e-300 {
					continue
				}
				theta := (m[q][q] - m[p][p]) / (2 * m[p][q])
				t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				if theta < 0 {
					t = -t
				}
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < n; k++ { // columns p and q
					mkp, mkq := m[k][p], m[k][q]
					m[k][p] = c*mkp - s*mkq
					m[k][q] = s*mkp + c*mkq
				}
				for k := 0; k < n; k++ { // rows p and q
					mpk, mqk := m[p][k], m[q][k]
					m[p][k] = c*mpk - s*mqk
					m[q][k] = s*mpk + c*mqk
				}
				for k := 0; k < n; k++ {
					vkp, vkq := v[k][p], v[k][q]
					v[k][p] = c*vkp - s*vkq
					v[k][q] = s*vkp + c*vkq
				}
			}
		}
	}
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(i, j int) bool { return m[idx[i]][idx[i]] > m[idx[j]][idx[j]] })
	vals := make([]float64, n)
	vecs := make([][]float64, n)
	for i := range vecs {
		vecs[i] = make([]float64, n)
	}
	for j, k := range idx {
		vals[j] = m[k][k]
		for i := 0; i < n; i++ {
			vecs[i][j] = v[i][k]
		}
	}
	return vals, vecs
}

// InPSD reports whether the symmetric matrix a is positive semidefinite, up
// to the tolerance tol on its smallest eigenvalue.
func InPSD(a [][]float64, tol float64) bool {
	vals, _ := Eigen(a)
	return len(vals) == 0 || vals[len(vals)-1] >= -tol
}

// TraceDot returns the trace inner product <A, B> of two symmetric matrices.
func TraceDot(a, b [][]float64) float64 {
	s := 0.0
	for i := range a {
		s += Dot(a[i], b[i])
	}
	return s
}
