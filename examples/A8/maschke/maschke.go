// Package maschke averages over a finite group: it finds the invariant vectors of a representation, an invariant
// complement of a subrepresentation, and an invariant inner product with a basis in which the matrices are unitary.
package maschke

import (
	"errors"
	"fmt"
	"math"
	"math/big"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
	"github.com/tamnd/math3-handbook/examples/A8/groups"
)

// This file serves A8, Chapter 2, "Maschke's theorem".

// QMat is a matrix of rationals. With a modulus p > 0 the entries are integers 0, ..., p-1 read in F_p.
type QMat [][]*big.Rat

// ErrCharacteristic says that the characteristic p divides |G|, so that 1/|G| does not exist in the field.
var ErrCharacteristic = errors.New("the characteristic divides |G|, so 1/|G| does not exist and there is no average")

// norm reduces x into F_p when p > 0, and returns a copy of x when p = 0. The denominator of x must be prime to p.
func norm(x *big.Rat, p int) *big.Rat {
	if p == 0 {
		return new(big.Rat).Set(x)
	}
	P := big.NewInt(int64(p))
	d := new(big.Int).ModInverse(x.Denom(), P)
	n := new(big.Int).Mul(x.Num(), d)
	return new(big.Rat).SetInt(n.Mod(n, P))
}

func zeros(r, c int) QMat {
	m := make(QMat, r)
	for i := range m {
		m[i] = make([]*big.Rat, c)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
	}
	return m
}

// FromInt turns an integer matrix into a QMat, read in F_p when p > 0.
func FromInt(a fingroup.Mat, p int) QMat {
	m := zeros(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			m[i][j] = norm(big.NewRat(int64(a[i][j]), 1), p)
		}
	}
	return m
}

// Mul is the product ab, in F_p when p > 0.
func Mul(a, b QMat, p int) QMat {
	c := zeros(len(a), len(b[0]))
	t := new(big.Rat)
	for i := range a {
		for j := range b[0] {
			for k := range b {
				c[i][j].Add(c[i][j], t.Mul(a[i][k], b[k][j]))
			}
			c[i][j] = norm(c[i][j], p)
		}
	}
	return c
}

// Equal says whether a and b have the same entries.
func Equal(a, b QMat) bool {
	for i := range a {
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// rref brings a copy of a to reduced row echelon form and returns it with the list of pivot columns.
func rref(a QMat, p int) (QMat, []int) {
	m := zeros(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			m[i][j] = norm(a[i][j], p)
		}
	}
	var piv []int
	r := 0
	for c := 0; c < len(m[0]) && r < len(m); c++ {
		k := r
		for k < len(m) && m[k][c].Sign() == 0 {
			k++
		}
		if k == len(m) {
			continue
		}
		m[r], m[k] = m[k], m[r]
		inv := new(big.Rat).Inv(m[r][c])
		for j := range m[r] {
			m[r][j] = norm(new(big.Rat).Mul(m[r][j], inv), p)
		}
		for i := range m {
			if i != r && m[i][c].Sign() != 0 {
				f := new(big.Rat).Set(m[i][c])
				for j := range m[i] {
					m[i][j] = norm(new(big.Rat).Sub(m[i][j], new(big.Rat).Mul(f, m[r][j])), p)
				}
			}
		}
		piv = append(piv, c)
		r++
	}
	return m, piv
}

// Rank is the rank of a, over F_p when p > 0.
func Rank(a QMat, p int) int {
	_, piv := rref(a, p)
	return len(piv)
}

// Kernel is a basis of the null space of a, as a list of vectors.
func Kernel(a QMat, p int) [][]*big.Rat {
	m, piv := rref(a, p)
	isPiv := map[int]int{}
	for r, c := range piv {
		isPiv[c] = r
	}
	var out [][]*big.Rat
	for f := 0; f < len(a[0]); f++ {
		if _, ok := isPiv[f]; ok {
			continue
		}
		v := make([]*big.Rat, len(a[0]))
		for j := range v {
			v[j] = new(big.Rat)
		}
		v[f].SetInt64(1)
		for c, r := range isPiv {
			v[c] = norm(new(big.Rat).Neg(m[r][f]), p)
		}
		out = append(out, v)
	}
	return out
}

// invCard is 1/|G| in the field, or ErrCharacteristic.
func invCard(n, p int) (*big.Rat, error) {
	if p > 0 && n%p == 0 {
		return nil, fmt.Errorf("p = %d, |G| = %d: %w", p, n, ErrCharacteristic)
	}
	return norm(big.NewRat(1, int64(n)), p), nil
}

// Average is the matrix of the averaging element e = (1/|G|) sum_g g on the representation with the matrices mats,
// listed in the order of G.Elems. Its image is V^G, so its rank is dim V^G.
func Average(G *fingroup.Group, mats []fingroup.Mat, p int) (QMat, error) {
	c, err := invCard(len(G.Elems), p)
	if err != nil {
		return nil, err
	}
	n := len(mats[0])
	// region average
	e := zeros(n, n)
	for _, M := range mats {
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				e[i][j].Add(e[i][j], big.NewRat(int64(M[i][j]), 1))
			}
		}
	}
	for i := range e {
		for j := range e[i] {
			e[i][j] = norm(e[i][j].Mul(e[i][j], c), p)
		}
	}
	// endregion
	return e, nil
}

// Conjugate is the average (1/|G|) sum_g M(g) X M(g^{-1}) of a matrix X over G. It commutes with every M(g).
func Conjugate(G *fingroup.Group, mats []fingroup.Mat, X QMat, p int) (QMat, error) {
	c, err := invCard(len(G.Elems), p)
	if err != nil {
		return nil, err
	}
	n := len(X)
	sum := zeros(n, n)
	for i, g := range G.Elems {
		gi := G.Index(groups.Inv(g))
		Y := Mul(Mul(FromInt(mats[i], p), X, p), FromInt(mats[gi], p), p)
		for r := range sum {
			for s := range sum[r] {
				sum[r][s].Add(sum[r][s], Y[r][s])
			}
		}
	}
	for r := range sum {
		for s := range sum[r] {
			sum[r][s] = norm(sum[r][s].Mul(sum[r][s], c), p)
		}
	}
	return sum, nil
}

// Complement is a basis of an invariant complement of the subrepresentation spanned by the vectors W. It extends W
// by standard basis vectors to a basis of k^n, takes the projection onto W along the added vectors, averages it
// over G, and returns a basis of the kernel of the average.
func Complement(G *fingroup.Group, mats []fingroup.Mat, W [][]int, p int) ([][]*big.Rat, error) {
	n := len(mats[0])
	if _, err := invCard(len(G.Elems), p); err != nil {
		return nil, err
	}
	// region complement
	cols := [][]int{}
	cols = append(cols, W...)
	for j := 0; j < n && len(cols) < n; j++ {
		e := make([]int, n)
		e[j] = 1
		try := append(append([][]int{}, cols...), e)
		if Rank(FromInt(fingroup.Mat(try), p), p) == len(try) {
			cols = try
		}
	}
	B := zeros(n, n) // the columns of B are the new basis
	for j, v := range cols {
		for i := range v {
			B[i][j] = norm(big.NewRat(int64(v[i]), 1), p)
		}
	}
	Binv := inverse(B, p)
	D := zeros(n, n) // the projection onto W in the new basis
	for i := range W {
		D[i][i].SetInt64(1)
	}
	pi := Mul(Mul(B, D, p), Binv, p)
	bar, err := Conjugate(G, mats, pi, p)
	if err != nil {
		return nil, err
	}
	// endregion
	return Kernel(bar, p), nil
}

// inverse is the inverse of an invertible square matrix, by row reduction of the block matrix [a | I].
func inverse(a QMat, p int) QMat {
	n := len(a)
	aug := zeros(n, 2*n)
	for i := range a {
		for j := range a[i] {
			aug[i][j].Set(a[i][j])
		}
		aug[i][n+i].SetInt64(1)
	}
	m, _ := rref(aug, p)
	out := zeros(n, n)
	for i := range out {
		for j := range out[i] {
			out[i][j] = m[i][n+j]
		}
	}
	return out
}

// CMat is a complex matrix.
type CMat [][]complex128

func cmul(a, b CMat) CMat {
	c := make(CMat, len(a))
	for i := range a {
		c[i] = make([]complex128, len(b[0]))
		for j := range b[0] {
			for k := range b {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Adjoint is the conjugate transpose of a.
func Adjoint(a CMat) CMat {
	c := make(CMat, len(a[0]))
	for i := range c {
		c[i] = make([]complex128, len(a))
		for j := range a {
			c[i][j] = cmplx.Conj(a[j][i])
		}
	}
	return c
}

// Unitarize takes the matrices of a representation of a finite group, one for each element, and returns the
// invariant Hermitian matrix H = (1/|G|) sum_g M(g)* M(g), the matrix P = L* of its Cholesky factorization H = L L*,
// and the matrices P M(g) P^{-1}, which are unitary.
func Unitarize(mats []CMat) (H, P CMat, U []CMat) {
	n := len(mats[0])
	// region unitarize
	H = make(CMat, n)
	for i := range H {
		H[i] = make([]complex128, n)
	}
	for _, M := range mats {
		MM := cmul(Adjoint(M), M)
		for i := range H {
			for j := range H[i] {
				H[i][j] += MM[i][j] / complex(float64(len(mats)), 0)
			}
		}
	}
	L := make(CMat, n) // Cholesky: H = L L*, L lower triangular
	for i := range L {
		L[i] = make([]complex128, n)
	}
	for j := 0; j < n; j++ {
		s := H[j][j]
		for k := 0; k < j; k++ {
			s -= L[j][k] * cmplx.Conj(L[j][k])
		}
		L[j][j] = complex(math.Sqrt(real(s)), 0)
		for i := j + 1; i < n; i++ {
			t := H[i][j]
			for k := 0; k < j; k++ {
				t -= L[i][k] * cmplx.Conj(L[j][k])
			}
			L[i][j] = t / L[j][j]
		}
	}
	P = Adjoint(L)
	Pinv := upperInverse(P)
	for _, M := range mats {
		U = append(U, cmul(cmul(P, M), Pinv))
	}
	// endregion
	return H, P, U
}

// upperInverse is the inverse of an invertible upper triangular matrix, by back substitution.
func upperInverse(P CMat) CMat {
	n := len(P)
	X := make(CMat, n)
	for i := range X {
		X[i] = make([]complex128, n)
	}
	for j := 0; j < n; j++ {
		for i := j; i >= 0; i-- {
			var s complex128
			if i == j {
				s = 1
			}
			for k := i + 1; k <= j; k++ {
				s -= P[i][k] * X[k][j]
			}
			X[i][j] = s / P[i][i]
		}
	}
	return X
}

// Kron is the Kronecker product of two integer matrices. The matrices Kron(M(g), M(g)) give the tensor square.
func Kron(a, b fingroup.Mat) fingroup.Mat {
	n, m := len(a), len(b)
	out := make(fingroup.Mat, n*m)
	for i := range out {
		out[i] = make([]int, n*m)
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			for k := 0; k < m; k++ {
				for l := 0; l < m; l++ {
					out[i*m+k][j*m+l] = a[i][j] * b[k][l]
				}
			}
		}
	}
	return out
}
