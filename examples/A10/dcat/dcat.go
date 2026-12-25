// Package dcat computes in the derived category of abelian groups, as in
// Chapter 12 of A10 Homological Algebra. The objects are bounded complexes of
// finitely generated free groups, in the form of the package chcx. The
// package finds the groups of morphisms with the Hom complex, and it splits a
// complex into the sum of its shifted cohomology groups.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package dcat

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

// region hom

// Morphisms returns the groups Hom(A, B[n]) of the derived category of
// abelian groups, for the degrees n in which they can be nonzero.
func Morphisms(a, b chcx.Complex) (map[int]chcx.Group, error) {
	return chcx.Cohomology(chcx.Hom(a, b))
}

// Dimensions returns the dimensions of the same spaces for the complexes
// modulo the prime p, in the derived category of the field with p elements.
func Dimensions(a, b chcx.Complex, p int64) map[int]int {
	h, dim := chcx.Hom(a, b), make(map[int]int)
	rank := 0 // of the differential into degree n
	for n := h.Low; n <= h.High(); n++ {
		r := chcx.RankMod(h.D(n), p)
		dim[n] = h.Dim(n) - r - rank
		rank = r
	}
	return dim
}

// endregion

// Resolution returns a complex of free groups in the degrees -1 and 0 with
// the cohomology g in degree 0, a projective resolution of g.
func Resolution(g chcx.Group) chcx.Complex {
	k, n := len(g.Torsion), g.Rank+len(g.Torsion)
	d := chcx.Zero(n, k)
	for i, t := range g.Torsion {
		d[i][i] = t
	}
	return chcx.Complex{Low: -1, Dims: []int{k, n}, Diff: []chcx.Matrix{d}}
}

// Splitting describes a complex C as a direct sum of complexes with one or
// two terms. The columns of Rest[i] and Cocycles[i] together are a basis of
// C^i, and those of Cocycles[i] are a basis of the cocycles. The differential
// sends column j of Rest[i-1] to Order[i][j] times column j of Cocycles[i].
// So H^i is the sum of the groups Z/t for t in Order[i], where t = 0 stands
// for the group Z.
type Splitting struct {
	Rest, Cocycles map[int]chcx.Matrix
	Order          map[int][]int64
}

// Split finds a splitting of c. It follows the proof that a complex over a
// hereditary ring is the sum of its shifted cohomology: the group of
// coboundaries is free, so C^i is the sum of the cocycles and a rest.
func Split(c chcx.Complex) (Splitting, error) {
	s := Splitting{map[int]chcx.Matrix{}, map[int]chcx.Matrix{}, map[int][]int64{}}
	if err := c.Check(); err != nil {
		return s, err
	}
	k := 0 // the rank of the differential into degree i
	for i := c.Low; i <= c.High(); i++ {
		n := c.Dim(i)
		// region split
		// The last n-r columns of q are a basis of the cocycles.
		_, q, r := normal(c.D(i), c.Dim(i+1), n)
		s.Rest[i], s.Cocycles[i] = columns(q, 0, r), columns(q, r, n)
		// m is the differential from Rest[i-1] to Cocycles[i].
		m := chcx.Mul(inverse(q, n), chcx.Mul(c.D(i-1), s.Rest[i-1], k), k)[r:]
		p, v, _ := normal(m, n-r, k)
		s.Cocycles[i] = chcx.Mul(s.Cocycles[i], inverse(p, n-r), n-r)
		s.Rest[i-1] = chcx.Mul(s.Rest[i-1], v, k)
		s.Order[i] = diagonal(chcx.Mul(p, chcx.Mul(m, v, k), k))
		// endregion
		k = r
	}
	return s, nil
}

// normal returns invertible matrices p and q such that p m q is the Smith
// normal form of the matrix m of the size rows x cols, and the rank of m.
func normal(m chcx.Matrix, rows, cols int) (p, q chcx.Matrix, rank int) {
	if rows == 0 || cols == 0 {
		return chcx.Identity(rows), chcx.Identity(cols), 0
	}
	s := smith.Smith(smith.Int{}, smith.Ints(m))
	return small(s.P), small(s.Q), s.Rank
}

// inverse returns the inverse of an invertible integer matrix of size n. Its
// Smith normal form p m q is the identity, so the inverse is q p.
func inverse(m chcx.Matrix, n int) chcx.Matrix {
	p, q, _ := normal(m, n, n)
	return chcx.Mul(q, p, n)
}

func small(m [][]*big.Int) chcx.Matrix {
	r := make(chcx.Matrix, len(m))
	for i, row := range m {
		r[i] = make([]int64, len(row))
		for j, x := range row {
			if !x.IsInt64() {
				panic("dcat: an entry does not fit into 64 bits")
			}
			r[i][j] = x.Int64()
		}
	}
	return r
}

func columns(m chcx.Matrix, from, to int) chcx.Matrix {
	r := make(chcx.Matrix, len(m))
	for i, row := range m {
		r[i] = append([]int64(nil), row[from:to]...)
	}
	return r
}

// diagonal returns the numbers m[j][j], and 0 for the rows without one.
func diagonal(m chcx.Matrix) []int64 {
	d := make([]int64, len(m))
	for j, row := range m {
		if j < len(row) {
			d[j] = row[j]
		}
	}
	return d
}
