// Package numrange computes the numerical range W(A) of a complex square
// matrix A and its numerical radius w(A). For each angle theta it finds the
// largest eigenvalue and a top eigenvector x of the Hermitian matrix
// H = (e^{-i theta} A + e^{i theta} A^*)/2 by the cyclic Jacobi method on the
// real symmetric form of H. The point <x, Ax> lies on the boundary of W(A),
// and the largest eigenvalue of H over all angles is w(A). It holds the
// listings of A17 Matrix Analysis, Chapter 1 (Unitary similarity and normal
// matrices), Sections 1.5 and 1.7.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package numrange

import (
	"errors"
	"math"
	"math/cmplx"
)

// Matrix is a dense complex matrix, stored by rows.
type Matrix [][]complex128

var (
	// ErrNotSquare reports a matrix that is not square or is empty.
	ErrNotSquare = errors.New("numrange: the matrix is not square")
	// ErrNoConvergence reports that the Jacobi sweeps did not converge.
	ErrNoConvergence = errors.New("numrange: the Jacobi method did not converge")
)

const maxSweeps = 80

func size(a Matrix) (int, error) {
	n := len(a)
	if n == 0 {
		return 0, ErrNotSquare
	}
	for _, row := range a {
		if len(row) != n {
			return 0, ErrNotSquare
		}
	}
	return n, nil
}

// HermitianPart returns H = (e^{-i theta} A + e^{i theta} A^*)/2.
func HermitianPart(a Matrix, theta float64) (Matrix, error) {
	n, err := size(a)
	if err != nil {
		return nil, err
	}
	r := cmplx.Exp(complex(0, -theta))
	h := make(Matrix, n)
	for i := range h {
		h[i] = make([]complex128, n)
		for j := range h[i] {
			h[i][j] = (r*a[i][j] + cmplx.Conj(r*a[j][i])) / 2
		}
	}
	return h, nil
}

// jacobi diagonalizes the real symmetric matrix s in place. On return the
// diagonal of s holds the eigenvalues, and column k of v is a unit
// eigenvector for s[k][k].
func jacobi(s [][]float64) ([][]float64, error) {
	m := len(s)
	v := make([][]float64, m)
	for i := range v {
		v[i] = make([]float64, m)
		v[i][i] = 1
	}
	scale := 0.0
	for i := range s {
		for j := range s[i] {
			scale += s[i][j] * s[i][j]
		}
	}
	if scale == 0 {
		return v, nil
	}
	for sweep := 0; sweep < maxSweeps; sweep++ {
		off := 0.0
		for p := 0; p < m; p++ {
			for q := p + 1; q < m; q++ {
				off += 2 * s[p][q] * s[p][q]
			}
		}
		if off <= 1e-30*scale {
			return v, nil
		}
		for p := 0; p < m; p++ {
			for q := p + 1; q < m; q++ {
				if s[p][q] == 0 {
					continue
				}
				// The rotation in the plane (p, q) that makes s[p][q] zero.
				tau := (s[q][q] - s[p][p]) / (2 * s[p][q])
				t := 1 / (math.Abs(tau) + math.Sqrt(1+tau*tau))
				if tau < 0 {
					t = -t
				}
				c := 1 / math.Sqrt(1+t*t)
				sn := t * c
				for k := 0; k < m; k++ {
					skp, skq := s[k][p], s[k][q]
					s[k][p] = c*skp - sn*skq
					s[k][q] = sn*skp + c*skq
				}
				for k := 0; k < m; k++ {
					spk, sqk := s[p][k], s[q][k]
					s[p][k] = c*spk - sn*sqk
					s[q][k] = sn*spk + c*sqk
				}
				for k := 0; k < m; k++ {
					vkp, vkq := v[k][p], v[k][q]
					v[k][p] = c*vkp - sn*vkq
					v[k][q] = sn*vkp + c*vkq
				}
			}
		}
	}
	return nil, ErrNoConvergence
}

// TopEigen returns the largest eigenvalue of the Hermitian matrix h and a
// unit eigenvector for it. It works on the real symmetric matrix
// [[Re h, -Im h], [Im h, Re h]] of order 2n, which has each eigenvalue of h
// twice; an eigenvector (u, v) of it gives the eigenvector u + iv of h.
func TopEigen(h Matrix) (float64, []complex128, error) {
	n, err := size(h)
	if err != nil {
		return 0, nil, err
	}
	s := make([][]float64, 2*n)
	for i := range s {
		s[i] = make([]float64, 2*n)
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			re, im := real(h[i][j]), imag(h[i][j])
			s[i][j], s[i][j+n] = re, -im
			s[i+n][j], s[i+n][j+n] = im, re
		}
	}
	v, err := jacobi(s)
	if err != nil {
		return 0, nil, err
	}
	top := 0
	for k := 1; k < 2*n; k++ {
		if s[k][k] > s[top][top] {
			top = k
		}
	}
	x := make([]complex128, n)
	norm := 0.0
	for i := 0; i < n; i++ {
		x[i] = complex(v[i][top], v[i+n][top])
		norm += real(x[i])*real(x[i]) + imag(x[i])*imag(x[i])
	}
	norm = math.Sqrt(norm)
	for i := range x {
		x[i] /= complex(norm, 0)
	}
	return s[top][top], x, nil
}

// Form returns <x, Ax> = x^* A x.
func Form(a Matrix, x []complex128) complex128 {
	var z complex128
	for i := range a {
		var ax complex128
		for j := range a[i] {
			ax += a[i][j] * x[j]
		}
		z += cmplx.Conj(x[i]) * ax
	}
	return z
}

// Boundary returns m points of the boundary of W(A), one for each angle
// theta = 2 pi k/m, together with the support values lambda_1(H_theta).
func Boundary(a Matrix, m int) ([]complex128, []float64, error) {
	pts := make([]complex128, m)
	sup := make([]float64, m)
	// region boundary
	for k := 0; k < m; k++ {
		theta := 2 * math.Pi * float64(k) / float64(m)
		h, err := HermitianPart(a, theta) // (e^{-i theta} A + e^{i theta} A^*)/2
		if err != nil {
			return nil, nil, err
		}
		lam, x, err := TopEigen(h) // the support value and a top eigenvector
		if err != nil {
			return nil, nil, err
		}
		pts[k] = Form(a, x) // the point <x, Ax> on the supporting line
		sup[k] = lam
	}
	// endregion
	return pts, sup, nil
}

// Radius returns the numerical radius w(A) = max over theta of
// lambda_1(H_theta), taken over m equally spaced angles. The true value is
// at least the result, and for m >= 3 it is at most the result divided by
// cos(pi/m). It returns an error for m < 1.
func Radius(a Matrix, m int) (float64, error) {
	if m < 1 {
		return 0, errors.New("numrange: the number of angles must be at least 1")
	}
	_, sup, err := Boundary(a, m)
	if err != nil {
		return 0, err
	}
	w := sup[0]
	for _, s := range sup[1:] {
		w = math.Max(w, s)
	}
	return w, nil
}
