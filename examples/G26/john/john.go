// Package john computes with John decompositions of the identity and with
// minimal ellipsoids, as in G26 Chapter 9.
//
// Decomposition tests the two conditions of a John decomposition. Khachiyan
// runs Khachiyan's method for the least ellipsoid around a finite set of
// points, and Ratios gives the volume ratios of the cube and of the regular
// simplex. The arithmetic is in float64, and the linear algebra is Gauss
// elimination with a choice of the largest pivot.
package john

import (
	"errors"
	"math"
)

// Mat is a square matrix, stored by rows.
type Mat [][]float64

// Zero returns the n x n zero matrix.
func Zero(n int) Mat {
	m := make(Mat, n)
	for i := range m {
		m[i] = make([]float64, n)
	}
	return m
}

// Solve returns x with a x = b and the determinant of a. The matrix a is
// not changed. It returns an error when a pivot is smaller than 1e-14.
func Solve(a Mat, b []float64) ([]float64, float64, error) {
	n := len(a)
	m := Zero(n)
	x := make([]float64, n)
	for i := range a {
		copy(m[i], a[i])
		x[i] = b[i]
	}
	det := 1.0
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(m[r][c]) > math.Abs(m[p][c]) {
				p = r
			}
		}
		if math.Abs(m[p][c]) < 1e-14 {
			return nil, 0, errors.New("john: singular matrix")
		}
		if p != c {
			m[p], m[c] = m[c], m[p]
			x[p], x[c] = x[c], x[p]
			det = -det
		}
		det *= m[c][c]
		for r := c + 1; r < n; r++ {
			f := m[r][c] / m[c][c]
			for k := c; k < n; k++ {
				m[r][k] -= f * m[c][k]
			}
			x[r] -= f * x[c]
		}
	}
	for r := n - 1; r >= 0; r-- {
		s := x[r]
		for k := r + 1; k < n; k++ {
			s -= m[r][k] * x[k]
		}
		x[r] = s / m[r][r]
	}
	return x, det, nil
}

// region decomposition
// Decomposition returns the largest error in the two conditions
// sum c_i u_i = 0 and sum c_i u_i u_i^T = I, and the largest error in
// |u_i| = 1. A John decomposition has both errors near 0.
func Decomposition(u [][]float64, c []float64) (sums, units float64) {
	n := len(u[0])
	for j := 0; j < n; j++ {
		s := 0.0
		for i := range u {
			s += c[i] * u[i][j]
		}
		sums = math.Max(sums, math.Abs(s))
		for k := 0; k < n; k++ {
			s := 0.0
			for i := range u {
				s += c[i] * u[i][j] * u[i][k]
			}
			if j == k {
				s--
			}
			sums = math.Max(sums, math.Abs(s))
		}
	}
	for i := range u {
		l := 0.0
		for _, x := range u[i] {
			l += x * x
		}
		units = math.Max(units, math.Abs(math.Sqrt(l)-1))
	}
	return sums, units
}

// endregion

// Ellipsoid is the set of x with (x - C)^T S^{-1} (x - C) <= R.
type Ellipsoid struct {
	C []float64
	S Mat
	R float64
}

// Area returns the volume of e in dimension 1, 2 or 3.
func (e Ellipsoid) Area() float64 {
	n := len(e.C)
	_, det, err := Solve(e.S, make([]float64, n))
	if err != nil {
		return 0
	}
	kappa := []float64{1, 2, math.Pi, 4 * math.Pi / 3}[n]
	return kappa * math.Pow(e.R, float64(n)/2) * math.Sqrt(det)
}

// Contains reports whether p lies in e, with the tolerance tol.
func (e Ellipsoid) Contains(p []float64, tol float64) bool {
	d := make([]float64, len(p))
	for i := range p {
		d[i] = p[i] - e.C[i]
	}
	y, _, err := Solve(e.S, d)
	if err != nil {
		return false
	}
	s := 0.0
	for i := range d {
		s += d[i] * y[i]
	}
	return s <= e.R+tol
}

// rho returns the numbers q_i^T X^{-1} q_i for the lifted points
// q_i = (p_i, 1) and X = sum alpha_i q_i q_i^T.
func rho(pts [][]float64, alpha []float64) ([]float64, error) {
	d := len(pts[0]) + 1
	x := Zero(d)
	q := make([]float64, d)
	lift := func(p []float64) []float64 {
		copy(q, p)
		q[d-1] = 1
		return q
	}
	for i, p := range pts {
		q := lift(p)
		for j := 0; j < d; j++ {
			for k := 0; k < d; k++ {
				x[j][k] += alpha[i] * q[j] * q[k]
			}
		}
	}
	out := make([]float64, len(pts))
	for i, p := range pts {
		q := lift(p)
		y, _, err := Solve(x, q)
		if err != nil {
			return nil, err
		}
		for j := 0; j < d; j++ {
			out[i] += q[j] * y[j]
		}
	}
	return out, nil
}

// Shape returns the ellipsoid of the weights alpha with the number R: its
// center is C = sum alpha_i p_i, and S = sum alpha_i (p_i - C)(p_i - C)^T.
func Shape(pts [][]float64, alpha []float64, r float64) Ellipsoid {
	n := len(pts[0])
	c := make([]float64, n)
	for i, p := range pts {
		for j := range c {
			c[j] += alpha[i] * p[j]
		}
	}
	s := Zero(n)
	for i, p := range pts {
		for j := 0; j < n; j++ {
			for k := 0; k < n; k++ {
				s[j][k] += alpha[i] * (p[j] - c[j]) * (p[k] - c[k])
			}
		}
	}
	return Ellipsoid{c, s, r}
}

// region khachiyan
// Khachiyan starts with equal weights and moves weight to the point
// with the largest rho_i, with the step of Section 9.7, until
// rho <= (1 + eps)(n + 1). It returns the weights, the number of steps and
// the ellipsoid of the weights with R = rho - 1, which contains all points.
// The points must not lie in one hyperplane. With maxSteps >= 0 it stops
// after at most maxSteps steps.
func Khachiyan(pts [][]float64, eps float64, maxSteps int) (
	Ellipsoid, []float64, int, error) {
	m, d := len(pts), float64(len(pts[0])+1)
	alpha := make([]float64, m)
	for i := range alpha {
		alpha[i] = 1 / float64(m)
	}
	for steps := 0; ; steps++ {
		r, err := rho(pts, alpha)
		if err != nil {
			return Ellipsoid{}, nil, steps, err
		}
		j := 0
		for i := range r {
			if r[i] > r[j] {
				j = i
			}
		}
		if r[j] <= (1+eps)*d || steps == maxSteps {
			return Shape(pts, alpha, r[j]-1), alpha, steps, nil
		}
		beta := (r[j]/d - 1) / (r[j] - 1)
		for i := range alpha {
			alpha[i] *= 1 - beta
		}
		alpha[j] += beta
	}
}

// endregion

// region ratios
// Ball returns the volume kappa_n of the unit ball of R^n.
func Ball(n int) float64 {
	return math.Pow(math.Pi, float64(n)/2) / math.Gamma(float64(n)/2+1)
}

// Ratios returns the volume ratios of the cube, 2^n / kappa_n, and of the
// regular simplex, n^{n/2} (n + 1)^{(n + 1)/2} / (n! kappa_n).
func Ratios(n int) (cube, simplex float64) {
	f := float64(n)
	cube = math.Pow(2, f) / Ball(n)
	vol := math.Pow(f, f/2) * math.Pow(f+1, (f+1)/2) / math.Gamma(f+1)
	simplex = vol / Ball(n)
	return cube, simplex
}

// endregion

// Bound returns 8(n + 1) log m + 64(n + 1)/eps, the bound of Section 9.7 on
// the number of steps.
func Bound(n, m int, eps float64) float64 {
	return 8*float64(n+1)*math.Log(float64(m)) + 64*float64(n+1)/eps
}
