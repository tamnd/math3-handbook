// Package modes finds the normal modes of a mechanical system near an
// equilibrium, from the matrices of the quadratic parts of the kinetic and the
// potential energy, and the Floquet trace of an equation q" = -a(t) q with a
// periodic coefficient (C8 Chapter 4, alg:sosc-normal-modes and
// alg:sosc-floquet-trace).
package modes

import (
	"errors"
	"math"
	"sort"
)

// Matrix is a square matrix, given by its rows.
type Matrix [][]float64

func zero(n int) Matrix {
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]float64, n)
	}
	return m
}

// Cholesky returns the lower triangular C with positive diagonal and
// C C^T = t. It fails when t is not positive definite.
func Cholesky(t Matrix) (Matrix, error) {
	c := zero(len(t))
	for i := range t {
		for j := 0; j <= i; j++ {
			s := t[i][j]
			for k := 0; k < j; k++ {
				s -= c[i][k] * c[j][k]
			}
			if i > j {
				c[i][j] = s / c[j][j]
			} else if s > 0 {
				c[i][i] = math.Sqrt(s)
			} else {
				return nil, errors.New("the matrix is not positive definite")
			}
		}
	}
	return c, nil
}

// lower solves c x = b, and upper solves c^T x = b, for a lower triangular c.
func lower(c Matrix, b []float64) []float64 {
	x := append([]float64(nil), b...)
	for i := range x {
		for k := 0; k < i; k++ {
			x[i] -= c[i][k] * x[k]
		}
		x[i] /= c[i][i]
	}
	return x
}

func upper(c Matrix, b []float64) []float64 {
	x := append([]float64(nil), b...)
	for i := len(x) - 1; i >= 0; i-- {
		for k := i + 1; k < len(x); k++ {
			x[i] -= c[k][i] * x[k]
		}
		x[i] /= c[i][i]
	}
	return x
}

func transpose(a Matrix) Matrix {
	b := zero(len(a))
	for i := range a {
		for j := range a {
			b[j][i] = a[i][j]
		}
	}
	return b
}

// Jacobi returns the eigenvalues of the symmetric matrix a and a matrix whose
// rows are orthonormal eigenvectors, by the cyclic Jacobi method.
func Jacobi(a Matrix) ([]float64, Matrix) {
	n := len(a)
	b, x := zero(n), zero(n)
	size := 0.0
	for i := range a {
		copy(b[i], a[i])
		x[i][i] = 1
		for _, e := range a[i] {
			size += e * e
		}
	}
	for sweep := 0; sweep < 60; sweep++ {
		off := 0.0
		for p := range b {
			for q := p + 1; q < n; q++ {
				off += b[p][q] * b[p][q]
			}
		}
		if off <= 1e-34*size {
			break
		}
		for p := range b {
			for q := p + 1; q < n; q++ {
				if b[p][q] != 0 {
					rotate(b, x, p, q)
				}
			}
		}
	}
	d := make([]float64, n)
	for i := range d {
		d[i] = b[i][i]
	}
	return d, x
}

// rotate makes b[p][q] zero by a rotation in the plane of p and q, and turns
// the rows p and q of x in the same way.
func rotate(b, x Matrix, p, q int) {
	r := (b[q][q] - b[p][p]) / (2 * b[p][q])
	t := math.Copysign(1/(math.Abs(r)+math.Hypot(r, 1)), r)
	c := 1 / math.Hypot(t, 1)
	s := t * c
	for k := range b {
		b[k][p], b[k][q] = c*b[k][p]-s*b[k][q], s*b[k][p]+c*b[k][q]
	}
	for k := range b {
		b[p][k], b[q][k] = c*b[p][k]-s*b[q][k], s*b[p][k]+c*b[q][k]
		x[p][k], x[q][k] = c*x[p][k]-s*x[q][k], s*x[p][k]+c*x[q][k]
	}
}

// Modes solves u s = lambda t s for symmetric matrices t and u, with t
// positive definite. The values increase, and the vectors s[k] satisfy
// s[j].t s[k] = 1 for j = k and 0 for j != k.
func Modes(t, u Matrix) (lambda []float64, s Matrix, err error) {
	// region modes
	c, err := Cholesky(t)
	if err != nil {
		return nil, nil, err
	}
	a := zero(len(u))
	for i, row := range u { // the rows of B^T, for C B = U
		a[i] = lower(c, row)
	}
	a = transpose(a)
	for i, row := range a { // C A = B^T, and A is symmetric
		a[i] = lower(c, row)
	}
	lambda, s = Jacobi(a)
	for k, x := range s {
		s[k] = upper(c, x)
	}
	// endregion
	order := make([]int, len(lambda))
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(i, j int) bool { return lambda[order[i]] < lambda[order[j]] })
	l, v := make([]float64, len(order)), make(Matrix, len(order))
	for i, k := range order {
		l[i], v[i] = lambda[k], s[k]
	}
	return l, v, nil
}

// Quotient is the Rayleigh quotient x.u x / x.t x.
func Quotient(t, u Matrix, x []float64) float64 {
	form := func(m Matrix) (s float64) {
		for i := range x {
			for j := range x {
				s += x[i] * m[i][j] * x[j]
			}
		}
		return s
	}
	return form(u) / form(t)
}

// DoublePendulum returns the matrices for equal masses, equal rods and g/l = 1.
func DoublePendulum() (t, u Matrix) {
	return Matrix{{2, 1}, {1, 1}}, Matrix{{2, 0}, {0, 1}}
}

// Chain returns the matrices of n masses 1 between fixed ends, joined by n + 1
// springs of the stiffness 1.
func Chain(n int) (t, u Matrix) {
	t, u = zero(n), zero(n)
	for i := range t {
		t[i][i], u[i][i] = 1, 2
		if i > 0 {
			u[i][i-1], u[i-1][i] = -1, -1
		}
	}
	return t, u
}

// Molecule returns the matrices of three masses 1, r, 1 on a line, joined by
// two springs of the stiffness 1. Carbon dioxide has r = 12/16.
func Molecule(r float64) (t, u Matrix) {
	return Matrix{{1, 0, 0}, {0, r, 0}, {0, 0, 1}}, Matrix{{1, -1, 0}, {-1, 2, -1}, {0, -1, 1}}
}

// Amplitude is the amplitude of the periodic solution of
// y" + gamma y' + nu^2 y = cos(w t).
func Amplitude(nu, gamma, w float64) float64 {
	return 1 / math.Hypot(nu*nu-w*w, gamma*w)
}

// Trace returns the trace and the determinant of the monodromy matrix of
// q" = -a(t) q, where a has the given period, by n Runge-Kutta steps.
func Trace(a func(t float64) float64, period float64, n int) (trace, det float64) {
	h := period / float64(n)
	x, v := [2]float64{1, 0}, [2]float64{0, 1}
	for i := 0; i < n; i++ {
		// region trace
		t := float64(i) * h
		a0, a1, a2 := a(t), a(t+h/2), a(t+h)
		for j := range x { // the two columns of the matrix
			x1, v1 := v[j], -a0*x[j]
			x2, v2 := v[j]+h/2*v1, -a1*(x[j]+h/2*x1)
			x3, v3 := v[j]+h/2*v2, -a1*(x[j]+h/2*x2)
			x4, v4 := v[j]+h*v3, -a2*(x[j]+h*x3)
			x[j] += h / 6 * (x1 + 2*x2 + 2*x3 + x4)
			v[j] += h / 6 * (v1 + 2*v2 + 2*v3 + v4)
		}
		// endregion
	}
	return x[0] + v[1], x[0]*v[1] - x[1]*v[0]
}

// Mathieu returns the trace and the determinant for x" + (a + b cos t) x = 0.
func Mathieu(a, b float64, n int) (trace, det float64) {
	return Trace(func(t float64) float64 { return a + b*math.Cos(t) }, 2*math.Pi, n)
}

// Inverted returns the trace for the upright pendulum with g/l = 1 whose pivot
// moves up and down as d cos(w t), with d/l = alpha.
func Inverted(alpha, w float64, n int) float64 {
	tr, _ := Trace(func(t float64) float64 { return alpha*w*w*math.Cos(w*t) - 1 }, 2*math.Pi/w, n)
	return tr
}

// Crossing returns the rate w near sqrt(2)/alpha at which the trace of
// Inverted passes 2, by bisection.
func Crossing(alpha float64) float64 {
	lo, hi := 1.2/alpha, 1.7/alpha
	for i := 0; i < 50; i++ {
		if mid := (lo + hi) / 2; Inverted(alpha, mid, 1000) > 2 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return lo
}
