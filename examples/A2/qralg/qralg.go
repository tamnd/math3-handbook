package qralg

// A2, Chapter 14: Numerical linear algebra. This file reduces a real
// square matrix to upper Hessenberg form by Householder reflections and
// runs the shifted QR algorithm on it (Section 14.3). The eigenvalue
// routine handles matrices whose eigenvalues are real; a pair of complex
// eigenvalues needs the double shift of Francis, which is left to the
// exercises.

import (
	"errors"
	"math"
)

// ErrShape reports a matrix that is not square or is empty.
var ErrShape = errors.New("qralg: the matrix is not square")

// ErrNoConvergence reports that the QR steps did not make a subdiagonal
// entry small, for example because of a pair of complex eigenvalues.
var ErrNoConvergence = errors.New("qralg: no convergence")

func check(a [][]float64) error {
	if len(a) == 0 {
		return ErrShape
	}
	for _, row := range a {
		if len(row) != len(a) {
			return ErrShape
		}
	}
	return nil
}

func clone(a [][]float64) [][]float64 {
	c := make([][]float64, len(a))
	for i := range a {
		c[i] = append([]float64(nil), a[i]...)
	}
	return c
}

// Hessenberg returns an upper Hessenberg matrix H = Q^T A Q with Q
// orthogonal. Step k reflects the entries k+1, ..., n-1 of column k onto
// a multiple of e_{k+1}, from the left and then from the right.
func Hessenberg(a [][]float64) ([][]float64, error) {
	if err := check(a); err != nil {
		return nil, err
	}
	h := clone(a)
	n := len(h)
	for k := 0; k < n-2; k++ {
		v := make([]float64, n)
		norm := 0.0
		for i := k + 1; i < n; i++ {
			v[i] = h[i][k]
			norm += v[i] * v[i]
		}
		norm = math.Sqrt(norm)
		if norm == 0 {
			continue
		}
		alpha := -norm
		if v[k+1] < 0 {
			alpha = norm
		}
		v[k+1] -= alpha // v = x - alpha e_{k+1}, with no cancellation
		vv := 0.0
		for i := k + 1; i < n; i++ {
			vv += v[i] * v[i]
		}
		for j := 0; j < n; j++ { // H = (I - 2vv^T/v^Tv) H
			s := 0.0
			for i := k + 1; i < n; i++ {
				s += v[i] * h[i][j]
			}
			s *= 2 / vv
			for i := k + 1; i < n; i++ {
				h[i][j] -= s * v[i]
			}
		}
		for i := 0; i < n; i++ { // H = H (I - 2vv^T/v^Tv)
			s := 0.0
			for j := k + 1; j < n; j++ {
				s += h[i][j] * v[j]
			}
			s *= 2 / vv
			for j := k + 1; j < n; j++ {
				h[i][j] -= s * v[j]
			}
		}
		for i := k + 2; i < n; i++ {
			h[i][k] = 0
		}
	}
	return h, nil
}

// Step returns R Q + sI, where H - sI = QR, for an upper Hessenberg h.
// The factor Q is a product of n - 1 plane rotations, so a step costs
// about 6n^2 operations, and the result is again upper Hessenberg.
func Step(h [][]float64, s float64) [][]float64 {
	n := len(h)
	r := clone(h)
	for i := 0; i < n; i++ {
		r[i][i] -= s
	}
	// region step
	c := make([]float64, n)
	sn := make([]float64, n)
	for k := 0; k < n-1; k++ { // rotate rows k, k+1 to zero r[k+1][k]
		x, y := r[k][k], r[k+1][k]
		d := math.Hypot(x, y)
		c[k], sn[k] = 1, 0
		if d > 0 {
			c[k], sn[k] = x/d, y/d
		}
		for j := k; j < n; j++ {
			a, b := r[k][j], r[k+1][j]
			r[k][j] = c[k]*a + sn[k]*b
			r[k+1][j] = -sn[k]*a + c[k]*b
		}
	}
	for k := 0; k < n-1; k++ { // R Q: rotate columns k, k+1 back
		top := k + 2
		if top > n {
			top = n
		}
		for i := 0; i < top; i++ {
			a, b := r[i][k], r[i][k+1]
			r[i][k] = c[k]*a + sn[k]*b
			r[i][k+1] = -sn[k]*a + c[k]*b
		}
	}
	for i := 0; i < n; i++ {
		r[i][i] += s
	}
	// endregion
	return r
}

// Wilkinson returns the eigenvalue of the trailing 2 x 2 block of h that
// is closer to h[n-1][n-1], or h[n-1][n-1] when the block has complex
// eigenvalues.
func Wilkinson(h [][]float64) float64 {
	n := len(h)
	if n == 1 {
		return h[0][0]
	}
	a, b := h[n-2][n-2], h[n-2][n-1]
	c, d := h[n-1][n-2], h[n-1][n-1]
	t := (a - d) / 2
	disc := t*t + b*c
	if disc < 0 {
		return d
	}
	root := math.Sqrt(disc)
	if t < 0 {
		root = -root
	}
	if t+root == 0 {
		return d
	}
	return d - b*c/(t+root) // the root nearer to d, without cancellation
}

// Eigenvalues returns the eigenvalues of a, for a matrix whose eigenvalues
// are real, by Hessenberg reduction and shifted QR steps with deflation.
// It also returns the number of QR steps. An entry h[k][k-1] counts as 0
// when it is at most tol times |h[k-1][k-1]| + |h[k][k]|.
func Eigenvalues(a [][]float64, tol float64, maxSteps int) ([]float64, int, error) {
	h, err := Hessenberg(a)
	if err != nil {
		return nil, 0, err
	}
	var vals []float64
	steps := 0
	for len(h) > 1 {
		n := len(h)
		if math.Abs(h[n-1][n-2]) <= tol*(math.Abs(h[n-2][n-2])+math.Abs(h[n-1][n-1])) {
			vals = append(vals, h[n-1][n-1]) // deflate: drop the last row and column
			h = h[:n-1]
			for i := range h {
				h[i] = h[i][:n-1]
			}
			continue
		}
		if steps == maxSteps {
			return vals, steps, ErrNoConvergence
		}
		h = Step(h, Wilkinson(h))
		steps++
	}
	vals = append(vals, h[0][0])
	return vals, steps, nil
}
