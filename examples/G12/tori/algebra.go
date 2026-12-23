package tori

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
)

// unit returns the matrix of size n with the entry z at the place (j, k).
func unit(n, j, k int, z complex128) cmat.Matrix {
	a := cmat.Zero(n, n)
	a[j][k] = z
	return a
}

// skew returns A - A^*, scaled to length 1 for -Re tr(XY).
func skew(a cmat.Matrix) cmat.Matrix {
	b, s := cmat.ConjTranspose(a), 0.0
	c := cmat.Zero(len(a), len(a))
	for i := range a {
		for j := range a {
			c[i][j] = a[i][j] - b[i][j]
			s += real(c[i][j])*real(c[i][j]) + imag(c[i][j])*imag(c[i][j])
		}
	}
	for i := range c {
		for j := range c {
			c[i][j] /= complex(math.Sqrt(s), 0)
		}
	}
	return c
}

// SU returns an orthonormal basis of su(n).
func SU(n int) []cmat.Matrix {
	var basis []cmat.Matrix
	for j := 0; j < n; j++ {
		for k := j + 1; k < n; k++ {
			basis = append(basis, skew(unit(n, j, k, 1)), skew(unit(n, j, k, 1i)))
		}
		if j > 0 { // i diag(1, ..., 1, -j, 0, ..., 0)
			d := unit(n, j, j, complex(0, -float64(j)))
			for l := 0; l < j; l++ {
				d[l][l] = 1i
			}
			basis = append(basis, skew(d))
		}
	}
	return basis
}

// SO returns an orthonormal basis of so(n).
func SO(n int) []cmat.Matrix {
	var basis []cmat.Matrix
	for j := 0; j < n; j++ {
		for k := j + 1; k < n; k++ {
			basis = append(basis, skew(unit(n, j, k, 1)))
		}
	}
	return basis
}

// SP returns an orthonormal basis of sp(n), as complex matrices of size 2n.
func SP(n int) []cmat.Matrix {
	var basis []cmat.Matrix
	quaternionic := func(a cmat.Matrix) { // the block form of a complex matrix
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				a[n+i][n+j] += cmplx.Conj(a[i][j])
				a[i][n+j] -= cmplx.Conj(a[n+i][j])
			}
		}
		basis = append(basis, skew(a))
	}
	for j := 0; j < n; j++ {
		for k := j; k < n; k++ {
			if k > j {
				quaternionic(unit(2*n, j, k, 1))
			}
			quaternionic(unit(2*n, j, k, 1i))
			quaternionic(unit(2*n, n+j, k, 1))
			quaternionic(unit(2*n, n+j, k, 1i))
		}
	}
	return basis
}

func bracket(a, b cmat.Matrix) cmat.Matrix {
	ab, _ := cmat.Mul(a, b)
	ba, _ := cmat.Mul(b, a)
	for i := range ab {
		for j := range ab[i] {
			ab[i][j] -= ba[i][j]
		}
	}
	return ab
}

// inner returns the scalar product -Re tr(XY) = Re tr(X^* Y) of two
// skew-Hermitian matrices.
func inner(a, b cmat.Matrix) float64 {
	var s float64
	for i := range a {
		for j := range a[i] {
			s += real(a[i][j])*real(b[i][j]) + imag(a[i][j])*imag(b[i][j])
		}
	}
	return s
}

// combine returns the sum of c[i] basis[i].
func combine(c []float64, basis []cmat.Matrix) cmat.Matrix {
	n := len(basis[0])
	x := cmat.Zero(n, n)
	for k, e := range basis {
		for i := range x {
			for j := range x {
				x[i][j] += complex(c[k], 0) * e[i][j]
			}
		}
	}
	return x
}

// adjoint returns the matrix of ad X in an orthonormal basis.
func adjoint(x cmat.Matrix, basis []cmat.Matrix) [][]float64 {
	d := len(basis)
	a := make([][]float64, d)
	for i := range a {
		a[i] = make([]float64, d)
	}
	for j, e := range basis {
		b := bracket(x, e)
		for i, f := range basis {
			a[i][j] = inner(f, b)
		}
	}
	return a
}
