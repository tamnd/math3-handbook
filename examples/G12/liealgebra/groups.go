package liealgebra

import "math/big"

// Diag returns the matrix I_{p,q}: p entries 1 and then q entries -1.
func Diag(p, q int) Matrix {
	m := New(p+q, p+q)
	for i := range m {
		m[i][i].SetInt64(1)
		if i >= p {
			m[i][i].SetInt64(-1)
		}
	}
	return m
}

// Skew returns the matrix J_n with the blocks 0, I and -I, 0.
func Skew(n int) Matrix {
	m := New(2*n, 2*n)
	for i := 0; i < n; i++ {
		m[i][n+i].SetInt64(1)
		m[n+i][i].SetInt64(-1)
	}
	return m
}

// blocks returns the matrix with the blocks a S, b S and c S, d S.
func blocks(s Matrix, a, b, c, d int64) Matrix {
	n := len(s)
	f := [2][2]int64{{a, b}, {c, d}}
	m := New(2*n, 2*n)
	for i := range m {
		for j := range m {
			m[i][j].Mul(s[i%n][j%n], big.NewRat(f[i/n][j/n], 1))
		}
	}
	return m
}

// A vector x + iy of C^n is the vector (x, y) of R^{2n} below.

// ImaginaryUnit returns the matrix of the product by i on R^{2n}.
func ImaginaryUnit(n int) Matrix { return blocks(Diag(n, 0), 0, -1, 1, 0) }

// Hermitian returns the equations for the Hermitian form v* S w with S real and symmetric:
// its real part and its imaginary part.
func Hermitian(s Matrix) []Matrix {
	return []Matrix{Preserve(blocks(s, 1, 0, 0, 1)), Preserve(blocks(s, 0, 1, -1, 0))}
}

// Bilinear returns the equations for the complex bilinear form v^T S w with S real.
func Bilinear(s Matrix) []Matrix {
	return []Matrix{Preserve(blocks(s, 1, 0, 0, -1)), Preserve(blocks(s, 0, 1, 1, 0))}
}

// ComplexTrace returns the equations for complex trace 0 on R^{2n}.
func ComplexTrace(n int) []Matrix {
	return []Matrix{Pairing(blocks(Diag(n, 0), 1, 0, 0, 0)), Pairing(blocks(Diag(n, 0), 0, 0, 1, 0))}
}

// U returns the Lie algebra of U(p, q), as real matrices of twice the size.
func U(p, q int) []Matrix { return Algebra(2*(p+q), Hermitian(Diag(p, q))...) }

// SU returns the Lie algebra of SU(p, q).
func SU(p, q int) []Matrix {
	return Algebra(2*(p+q), append(Hermitian(Diag(p, q)), ComplexTrace(p+q)...)...)
}

// O returns the Lie algebra of O(p, q).
func O(p, q int) []Matrix { return Algebra(p+q, Preserve(Diag(p, q))) }

// SpReal returns the Lie algebra of Sp(2n, R).
func SpReal(n int) []Matrix { return Algebra(2*n, Preserve(Skew(n))) }

// SpComplex returns the Lie algebra of Sp(2n, C).
func SpComplex(n int) []Matrix { return Algebra(4*n, Bilinear(Skew(n))...) }

// OComplex returns the Lie algebra of O(n, C).
func OComplex(n int) []Matrix { return Algebra(2*n, Bilinear(Diag(n, 0))...) }

// Sp returns the Lie algebra of Sp(n), the intersection of U(2n) and Sp(2n, C).
func Sp(n int) []Matrix {
	return Algebra(4*n, append(Hermitian(Diag(2*n, 0)), Bilinear(Skew(n))...)...)
}

// GLH returns the Lie algebra of GL(n, H): the complex matrices of size 2n that commute
// with J(z, w) = (-conj w, conj z).
func GLH(n int) []Matrix {
	// J(v) = -J_n conj(v), and conj(x, y) = (x, -y)
	return Algebra(4*n, Commute(ImaginaryUnit(2*n)), Commute(blocks(Skew(n), -1, 0, 0, 1)))
}

// Affine returns the matrices of the affine maps with the linear parts in linear (n by n)
// and all translations, as matrices of size n + 1. The translations come first.
func Affine(n int, linear []Matrix) []Matrix {
	basis := []Matrix{}
	for i := 0; i < n; i++ {
		basis = append(basis, Unit(n+1, i, n, 1))
	}
	for _, a := range linear {
		m := New(n+1, n+1)
		for i := range a {
			for j := range a {
				m[i][j].Set(a[i][j])
			}
		}
		basis = append(basis, m)
	}
	return basis
}

// Cubic is a cubic form in three variables: f[{a, b, c}] is the coefficient of x^a y^b z^c.
type Cubic map[[3]int]int64

// Equations returns the equations for the X with df_v(Xv) = 0 for all v.
//
// region cubic
func (f Cubic) Equations() Matrix {
	row := map[[3]int]int{}
	eqs := Matrix{}
	for e, coeff := range f {
		for i := 0; i < 3; i++ {
			if e[i] == 0 {
				continue
			}
			// the term d/dx_i of the monomial times X[i][j] x_j
			for j := 0; j < 3; j++ {
				m := e
				m[i]--
				m[j]++
				r, ok := row[m]
				if !ok {
					r = len(eqs)
					row[m] = r
					eqs = append(eqs, New(1, 9)[0])
				}
				x := eqs[r][3*i+j]
				x.Add(x, big.NewRat(coeff*int64(e[i]), 1))
			}
		}
	}
	return eqs
}

// endregion
