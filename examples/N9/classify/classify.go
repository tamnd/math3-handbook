// Package classify finds the type of a second-order partial differential
// equation from the symmetric matrix of its principal symbol, brings the
// matrix to normal form, and computes the growth of an error in Hadamard's
// problem. It belongs to N9, Chapter 1 (alg:pcl-type and alg:pcl-hadamard).
package classify

import (
	"math"
	"sort"
)

// Matrix is a square matrix, given by its rows.
type Matrix [][]float64

// Type returns the type of the symbol matrix m, with the numbers of
// positive, negative and zero eigenvalues.
func Type(m Matrix, eps float64) (name string, pos, neg, zero int) {
	lam, _ := Eigen(m)
	size := 0.0
	for _, l := range lam {
		size = math.Max(size, math.Abs(l))
	}
	for _, l := range lam {
		switch {
		case math.Abs(l) <= eps*size:
			zero++
		case l > 0:
			pos++
		default:
			neg++
		}
	}
	return classify(pos, neg, zero), pos, neg, zero
}

// region type

// classify returns the type for the numbers of positive, negative and
// zero eigenvalues.
func classify(pos, neg, zero int) string {
	n := pos + neg + zero
	switch {
	case zero == n:
		return "not of order 2"
	case pos == n || neg == n:
		return "elliptic"
	case zero == 0 && (pos == 1 || neg == 1):
		return "hyperbolic"
	case zero == 1 && (pos == n-1 || neg == n-1):
		return "parabolic"
	}
	return "none"
}

// endregion

// Eigen returns the eigenvalues of the symmetric matrix m in decreasing
// order, and a matrix whose rows are orthonormal eigenvectors in the same
// order. It uses Jacobi rotations.
func Eigen(m Matrix) ([]float64, Matrix) {
	n := len(m)
	a := make(Matrix, n)
	v := make(Matrix, n)
	total := 0.0
	for i := range m {
		a[i] = append([]float64(nil), m[i]...)
		v[i] = make([]float64, n)
		v[i][i] = 1
		for _, x := range m[i] {
			total += x * x
		}
	}
	for sweep := 0; sweep < 60; sweep++ {
		off := 0.0
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				off += a[p][q] * a[p][q]
			}
		}
		if off <= 1e-34*total {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if a[p][q] != 0 {
					rotate(a, v, p, q)
				}
			}
		}
	}
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(i, j int) bool { return a[order[i]][order[i]] > a[order[j]][order[j]] })
	lam := make([]float64, n)
	vec := make(Matrix, n)
	for i, k := range order {
		lam[i], vec[i] = a[k][k], v[k]
	}
	return lam, vec
}

// rotate makes the entry (p, q) of a equal to 0 by a rotation in the plane
// of the coordinates p and q, and applies the rotation to the rows of v.
func rotate(a, v Matrix, p, q int) {
	theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
	t := 1 / (math.Abs(theta) + math.Hypot(theta, 1))
	if theta < 0 {
		t = -t
	}
	c := 1 / math.Hypot(t, 1)
	s := t * c
	for k := range a {
		a[k][p], a[k][q] = c*a[k][p]-s*a[k][q], s*a[k][p]+c*a[k][q]
	}
	for k := range a {
		a[p][k], a[q][k] = c*a[p][k]-s*a[q][k], s*a[p][k]+c*a[q][k]
		v[p][k], v[q][k] = c*v[p][k]-s*v[q][k], s*v[p][k]+c*v[q][k]
	}
	a[p][q], a[q][p] = 0, 0
}

// Transform returns J M J^T, the symbol matrix in the coordinates y = Jx.
func Transform(j, m Matrix) Matrix {
	n := len(m)
	out := make(Matrix, n)
	for r := range out {
		out[r] = make([]float64, n)
		for s := range out[r] {
			for i := 0; i < n; i++ {
				for k := 0; k < n; k++ {
					out[r][s] += j[r][i] * m[i][k] * j[s][k]
				}
			}
		}
	}
	return out
}

// Normal returns the matrix J of prop:pcl-sylvester: J M J^T is diagonal
// with the entries 1, -1 and 0. Eigenvalues of size at most eps times the
// largest one count as 0.
func Normal(m Matrix, eps float64) Matrix {
	lam, v := Eigen(m)
	size := 0.0
	for _, l := range lam {
		size = math.Max(size, math.Abs(l))
	}
	for i, l := range lam {
		if math.Abs(l) > eps*size {
			for k := range v[i] {
				v[i][k] /= math.Sqrt(math.Abs(l))
			}
		}
	}
	return v
}

// Slopes returns the slopes dy/dx of the characteristics of
// a u_xx + 2b u_xy + c u_yy = 0 for a != 0 and b^2 - ac >= 0, the smaller
// one first. Otherwise ok is false.
func Slopes(a, b, c float64) (low, high float64, ok bool) {
	d := b*b - a*c
	if a == 0 || d < 0 {
		return 0, 0, false
	}
	low, high = (b-math.Sqrt(d))/a, (b+math.Sqrt(d))/a
	return math.Min(low, high), math.Max(low, high), true
}

// region growth

// Growth returns the decimal logarithm of sinh(ny)/n for n >= 1, y > 0.
func Growth(n, y float64) float64 {
	return (n*y + math.Log(-math.Expm1(-2*n*y)/(2*n))) / math.Ln10
}

// endregion
