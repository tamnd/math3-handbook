package subgroups

import (
	"errors"
	"math"
	"math/cmplx"
)

// Mat is a square complex matrix.
type Mat [][]complex128

func newMat(n int) Mat {
	m := make(Mat, n)
	for i := range m {
		m[i] = make([]complex128, n)
	}
	return m
}

// Star returns the conjugate transpose.
func (a Mat) Star() Mat {
	b := newMat(len(a))
	for i := range a {
		for j := range a {
			b[j][i] = cmplx.Conj(a[i][j])
		}
	}
	return b
}

// Mul returns the product a b.
func (a Mat) Mul(b Mat) Mat {
	c := newMat(len(a))
	for i := range a {
		for k := range a {
			for j := range a {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Dist returns the Frobenius norm of a - b.
func (a Mat) Dist(b Mat) float64 {
	s := 0.0
	for i := range a {
		for j := range a {
			d := cmplx.Abs(a[i][j] - b[i][j])
			s += d * d
		}
	}
	return math.Sqrt(s)
}

// ErrSingular says that a matrix has no inverse in floating point.
var ErrSingular = errors.New("subgroups: the matrix is singular")

// Inverse returns the inverse of a by elimination with partial pivoting.
func (a Mat) Inverse() (Mat, error) {
	n := len(a)
	m, inv := newMat(n), newMat(n)
	for i := range a {
		copy(m[i], a[i])
		inv[i][i] = 1
	}
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if cmplx.Abs(m[r][c]) > cmplx.Abs(m[p][c]) {
				p = r
			}
		}
		if m[p][c] == 0 {
			return nil, ErrSingular
		}
		m[c], m[p] = m[p], m[c]
		inv[c], inv[p] = inv[p], inv[c]
		f := 1 / m[c][c]
		for j := 0; j < n; j++ {
			m[c][j] *= f
			inv[c][j] *= f
		}
		for r := 0; r < n; r++ {
			if r == c || m[r][c] == 0 {
				continue
			}
			f := m[r][c]
			for j := 0; j < n; j++ {
				m[r][j] -= f * m[c][j]
				inv[r][j] -= f * inv[c][j]
			}
		}
	}
	return inv, nil
}

// ErrSlow says that the iteration did not stop within its limit of steps.
var ErrSlow = errors.New("subgroups: the iteration did not converge")

// Polar returns the unitary factor of the invertible matrix a, and the number
// of steps. It stops when a step moves the matrix by at most tol.
//
// region polar
func Polar(a Mat, tol float64) (Mat, int, error) {
	x := a
	for k := 1; k <= 100; k++ {
		y, err := step(x)
		if err != nil {
			return nil, k, err
		}
		if y.Dist(x) <= tol {
			return y, k, nil
		}
		x = y
	}
	return nil, 100, ErrSlow
}

func step(x Mat) (Mat, error) {
	inv, err := x.Inverse()
	if err != nil {
		return nil, err
	}
	y := inv.Star()
	for i := range y {
		for j := range y {
			y[i][j] = (x[i][j] + y[i][j]) / 2
		}
	}
	return y, nil
}

// endregion

// NewtonError returns the exact distance, in the operator norm, of the iterate
// X_k from the unitary factor, for k >= 1, from the singular values of a.
func NewtonError(singular []float64, k int) float64 {
	tau := 0.0
	for _, s := range singular {
		tau = math.Max(tau, math.Abs((s-1)/(s+1)))
	}
	q := math.Pow(tau, math.Pow(2, float64(k)))
	return 2 * q / (1 - q)
}
