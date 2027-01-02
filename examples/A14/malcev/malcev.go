// Package malcev has the programs of A14 Chapter 8. It computes the relational product of two congruences of a
// finite algebra and decides whether two congruences permute. It checks the identities of a Mal'cev term and of
// the terms of Hagemann and Mitschke on a finite algebra, and it searches the ternary term operations of a finite
// algebra for a Mal'cev operation. It also lists the Latin squares of a given order.
package malcev

import (
	"github.com/tamnd/math3-handbook/examples/A14/algebra"
	"github.com/tamnd/math3-handbook/examples/A14/free"
)

// Relation is a binary relation on {0, ..., N - 1}: R[x][y] reports whether x is related to y.
type Relation [][]bool

// FromPartition returns the equivalence relation of the partition p.
func FromPartition(p algebra.Partition) Relation {
	r := make(Relation, len(p))
	for x := range p {
		r[x] = make([]bool, len(p))
		for y := range p {
			r[x][y] = p[x] == p[y]
		}
	}
	return r
}

// region product
// Compose returns the relational product r o s: x is related to z when x r y and y s z for some y. The first
// factor is applied first, as in the text.
func Compose(r, s Relation) Relation {
	n := len(r)
	c := make(Relation, n)
	for x := range n {
		c[x] = make([]bool, n)
		for y := range n {
			if !r[x][y] {
				continue
			}
			for z := range n {
				if s[y][z] {
					c[x][z] = true
				}
			}
		}
	}
	return c
}

// endregion

// Equal reports whether two relations on the same set are equal.
func Equal(r, s Relation) bool {
	for x := range r {
		for y := range r[x] {
			if r[x][y] != s[x][y] {
				return false
			}
		}
	}
	return true
}

// Permute reports whether the two equivalence relations permute, that is p o q = q o p.
func Permute(p, q algebra.Partition) bool {
	r, s := FromPartition(p), FromPartition(q)
	return Equal(Compose(r, s), Compose(s, r))
}

// IsCP reports whether each two congruences of a permute.
func IsCP(a *algebra.Algebra) bool {
	con := a.Con()
	for i, p := range con {
		for _, q := range con[i+1:] {
			if !Permute(p, q) {
				return false
			}
		}
	}
	return true
}

// Ternary is a ternary operation on {0, ..., n - 1}.
type Ternary func(x, y, z int) int

// region identities
// IsMalcev reports whether f(x, y, y) = x and f(x, x, y) = y for all x, y below n.
func IsMalcev(n int, f Ternary) bool {
	for x := range n {
		for y := range n {
			if f(x, y, y) != x || f(x, x, y) != y {
				return false
			}
		}
	}
	return true
}

// IsHM reports whether p_1, ..., p_{k-1} satisfy the identities of Hagemann and Mitschke on {0, ..., n - 1}:
// p_i(x, x, y) = p_{i+1}(x, y, y) for 0 <= i < k, where p_0(x, y, z) = x and p_k(x, y, z) = z.
func IsHM(n int, p []Ternary) bool {
	all := append([]Ternary{func(x, _, _ int) int { return x }}, p...)
	all = append(all, func(_, _, z int) int { return z })
	for i := range len(all) - 1 {
		for x := range n {
			for y := range n {
				if all[i](x, x, y) != all[i+1](x, y, y) {
					return false
				}
			}
		}
	}
	return true
}

// endregion

// region search
// MalcevOps returns the ternary term operations of a that are Mal'cev operations. The ternary term operations
// form the free algebra of V(a) on three generators, which free.Free computes; each is stored as its values at
// the points (x, y, z), at the index x N^2 + y N + z.
func MalcevOps(a *algebra.Algebra) [][]int {
	n := a.N
	var found [][]int
	for _, f := range free.Free(a, 3) {
		if IsMalcev(n, func(x, y, z int) int { return f[(x*n+y)*n+z] }) {
			found = append(found, f)
		}
	}
	return found
}

// endregion

// region latin
// LatinSquares returns the n by n tables with entries below n in which each row and each column is a
// permutation. The table t has the value t[x n + y] at (x, y). It tries all n^(n^2) tables, so n must be small.
func LatinSquares(n int) [][]int {
	var out [][]int
	t := make([]int, n*n)
	var rec func(k int)
	rec = func(k int) {
		if k == n*n {
			if isLatin(n, t) {
				out = append(out, append([]int(nil), t...))
			}
			return
		}
		for v := range n {
			t[k] = v
			rec(k + 1)
		}
	}
	rec(0)
	return out
}

func isLatin(n int, t []int) bool {
	for i := range n {
		row, col := make([]bool, n), make([]bool, n)
		for j := range n {
			if row[t[i*n+j]] || col[t[j*n+i]] {
				return false
			}
			row[t[i*n+j]], col[t[j*n+i]] = true, true
		}
	}
	return true
}

// endregion

// Divisions returns the left and right divisions of the quasigroup with the Latin square t: x \ y is the z with
// x z = y, and x / y is the z with z y = x.
func Divisions(n int, t []int) (left, right func(x, y int) int) {
	l, r := make([]int, n*n), make([]int, n*n)
	for x := range n {
		for z := range n {
			l[x*n+t[x*n+z]] = z
			r[t[z*n+x]*n+x] = z
		}
	}
	return func(x, y int) int { return l[x*n+y] }, func(x, y int) int { return r[x*n+y] }
}
