// Package chcx computes with bounded complexes of finitely generated free
// groups, as in Chapter 1 of A10 Homological Algebra. A complex is a cochain
// complex: the differential raises the degree by 1. The package finds the
// cohomology with the Smith normal form of the package smith of A4, and it
// builds the shift, the total complex of a double complex, the tensor
// product and the Hom complex with the signs of the book.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package chcx

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// Matrix is an integer matrix as a list of rows. A matrix with no rows does
// not know its number of columns, so the functions below take the sizes from
// the complex.
type Matrix [][]int64

// Complex is the complex Z^{Dims[0]} -> Z^{Dims[1]} -> ... with the first
// term in degree Low. Diff[k] is the matrix of the differential from degree
// Low+k to degree Low+k+1, with Dims[k+1] rows and Dims[k] columns.
type Complex struct {
	Low  int
	Dims []int
	Diff []Matrix
}

// ErrComplex says that the matrices do not form a complex.
var ErrComplex = errors.New("chcx: the matrices do not form a complex")

// High returns the highest degree that is stored.
func (c Complex) High() int { return c.Low + len(c.Dims) - 1 }

// Dim returns the rank of the term of degree i, which is 0 outside the
// stored degrees.
func (c Complex) Dim(i int) int {
	if i < c.Low || i > c.High() {
		return 0
	}
	return c.Dims[i-c.Low]
}

// D returns the matrix of the differential from degree i to degree i+1. It
// is a zero matrix when one of the two terms is not stored.
func (c Complex) D(i int) Matrix {
	if i < c.Low || i >= c.High() {
		return Zero(c.Dim(i+1), c.Dim(i))
	}
	return c.Diff[i-c.Low]
}

// Check tests the sizes of the matrices and the equation d d = 0.
func (c Complex) Check() error {
	if len(c.Dims) == 0 || len(c.Diff) != len(c.Dims)-1 {
		return ErrComplex
	}
	for k, m := range c.Diff {
		if len(m) != c.Dims[k+1] {
			return ErrComplex
		}
		for _, row := range m {
			if len(row) != c.Dims[k] {
				return ErrComplex
			}
		}
	}
	for i := c.Low; i < c.High(); i++ {
		if !IsZero(Mul(c.D(i+1), c.D(i), c.Dim(i))) {
			return ErrComplex
		}
	}
	return nil
}

// Group is the group Z^Rank plus the sum of the groups Z/t for t in Torsion.
// The numbers t are greater than 1, and each divides the next one.
type Group struct {
	Rank    int
	Torsion []int64
}

// Cohomology returns the groups H^i(c) for the stored degrees i.
func Cohomology(c Complex) (map[int]Group, error) {
	if err := c.Check(); err != nil {
		return nil, err
	}
	// region cohomology
	h := make(map[int]Group)
	rank, torsion := 0, []int64(nil) // of the differential into degree i
	for i := c.Low; i <= c.High(); i++ {
		r, t := smithData(c.D(i))
		h[i] = Group{Rank: c.Dim(i) - r - rank, Torsion: torsion}
		rank, torsion = r, t
	}
	// endregion
	return h, nil
}

// smithData returns the rank of m and the diagonal entries greater than 1 of
// its Smith normal form.
func smithData(m Matrix) (int, []int64) {
	if len(m) == 0 || len(m[0]) == 0 {
		return 0, nil
	}
	s := smith.Smith(smith.Int{}, smith.Ints(m))
	var torsion []int64
	for _, t := range s.Diagonal() {
		if t.Cmp(big.NewInt(1)) > 0 {
			torsion = append(torsion, t.Int64())
		}
	}
	return s.Rank, torsion
}

// Shift returns the complex c[n]: the term of degree i is the term of degree
// i+n of c, and the differential has the sign (-1)^n.
func Shift(c Complex, n int) Complex {
	s := Complex{Low: c.Low - n, Dims: append([]int(nil), c.Dims...)}
	for _, m := range c.Diff {
		s.Diff = append(s.Diff, Scale(sign(n), m))
	}
	return s
}

// RankMod returns the rank of m modulo the prime p.
func RankMod(m Matrix, p int64) int {
	a := make(Matrix, len(m))
	for i, row := range m {
		a[i] = make([]int64, len(row))
		for j, x := range row {
			a[i][j] = ((x % p) + p) % p
		}
	}
	rank := 0
	for j := 0; len(a) > 0 && j < len(a[0]) && rank < len(a); j++ {
		t := rank
		for t < len(a) && a[t][j] == 0 {
			t++
		}
		if t == len(a) {
			continue
		}
		a[rank], a[t] = a[t], a[rank]
		inv := invMod(a[rank][j], p)
		for i := rank + 1; i < len(a); i++ {
			f := a[i][j] * inv % p
			for l := j; l < len(a[i]); l++ {
				a[i][l] = ((a[i][l]-f*a[rank][l])%p + p) % p
			}
		}
		rank++
	}
	return rank
}

// invMod returns the inverse of a modulo the prime p, as a^(p-2).
func invMod(a, p int64) int64 {
	r := int64(1)
	for e := p - 2; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = r * a % p
		}
		a = a * a % p
	}
	return r % p
}

// Derivative returns the matrix of the derivative from the polynomials of
// degree at most n to the forms g dx with deg g at most n-1, in the bases of
// the monomials.
func Derivative(n int) Matrix {
	m := Zero(n, n+1)
	for k := 1; k <= n; k++ {
		m[k-1][k] = int64(k)
	}
	return m
}
