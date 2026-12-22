// Package roots finds the root space decomposition of a Lie algebra of matrices over Q for a given space of diagonal
// matrices: the weights of the adjoint module, the root spaces, the coroots, and the root strings. All arithmetic is
// exact, with math/big.Rat.
package roots

import (
	"fmt"
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
)

// This file serves A9, Chapter 6, "Cartan subalgebras and the root space decomposition".

// Weight holds the values of a weight on the chosen basis a_1, ..., a_r of diagonal matrices.
type Weight []int

func (w Weight) key() string { return fmt.Sprint([]int(w)) }

// Space is a weight space: a weight with a basis of the matrices that belong to it.
type Space struct {
	Weight Weight
	Basis  []algebras.Matrix
}

// add keeps x in the space when it is independent of the basis found so far.
func (s *Space) add(x algebras.Matrix) {
	var rows [][]*big.Rat
	for _, b := range append(s.Basis[:len(s.Basis):len(s.Basis)], x) {
		var row []*big.Rat
		for _, r := range b {
			row = append(row, r...)
		}
		rows = append(rows, row)
	}
	if algebras.Rank(rows) == len(rows) {
		s.Basis = append(s.Basis, x)
	}
}

// position returns the weight of the place (i, j): the values a_k[i] - a_k[j].
func position(diag [][]int, i, j int) Weight {
	w := make(Weight, len(diag))
	for k, a := range diag {
		w[k] = a[i] - a[j]
	}
	return w
}

// Weights returns the weight spaces of ad on the algebra l for the diagonal matrices in diag, which must lie in l.
// The key of the map is Weight.key.
func Weights(l algebras.Algebra, diag [][]int) map[string]*Space {
	// region weights
	spaces := map[string]*Space{}
	for _, x := range l.Basis {
		parts := map[string]algebras.Matrix{}
		for i := range x {
			for j := range x[i] {
				if x[i][j].Sign() != 0 {
					w := position(diag, i, j) // the numbers a_k[i] - a_k[j]
					if parts[w.key()] == nil {
						parts[w.key()] = algebras.Zero(len(x), len(x))
					}
					parts[w.key()][i][j].Set(x[i][j])
					if spaces[w.key()] == nil {
						spaces[w.key()] = &Space{Weight: w}
					}
				}
			}
		}
		for k, part := range parts {
			spaces[k].add(part) // keeps part when it is independent
		}
	}
	return spaces
	// endregion
}

// Root is a root with its root vectors e and f for the root and its negative, and the diagonal of its coroot.
type Root struct {
	Weight Weight
	E, F   algebras.Matrix
	Coroot []*big.Rat
}

// Neg returns the negative of a weight.
func (w Weight) Neg() Weight { return w.plus(w, -2) }

func (w Weight) plus(v Weight, s int) Weight {
	u := make(Weight, len(w))
	for i := range w {
		u[i] = w[i] + s*v[i]
	}
	return u
}

func (w Weight) isZero() bool {
	for _, x := range w {
		if x != 0 {
			return false
		}
	}
	return true
}

// value returns alpha(c) for a diagonal matrix c, read from [c, e] = alpha(c) e at a nonzero entry of e.
func value(c, e algebras.Matrix) *big.Rat {
	for i := range e {
		for j := range e[i] {
			if e[i][j].Sign() != 0 {
				return new(big.Rat).Sub(c[i][i], c[j][j])
			}
		}
	}
	return new(big.Rat)
}

// Roots returns the roots of l, sorted by weight, with their coroots. It reports an error when a root space does not
// have dimension 1 or when the negative of a root is missing.
func Roots(l algebras.Algebra, diag [][]int) ([]Root, error) {
	spaces := Weights(l, diag)
	var out []Root
	// region roots
	for _, s := range spaces {
		if s.Weight.isZero() {
			continue
		}
		t := spaces[s.Weight.Neg().key()]
		if t == nil || len(s.Basis) != 1 || len(t.Basis) != 1 {
			return nil, fmt.Errorf("roots: the weight %v has no line, or its negative has none", s.Weight)
		}
		e, f := s.Basis[0], t.Basis[0]
		c := algebras.Bracket(e, f)
		two := new(big.Rat).Quo(big.NewRat(2, 1), value(c, e)) // value(c, e) is alpha(c)
		h := make([]*big.Rat, len(c))
		for i := range c {
			h[i] = new(big.Rat).Mul(two, c[i][i])
		}
		out = append(out, Root{Weight: s.Weight, E: e, F: f, Coroot: h})
	}
	// endregion
	sort.Slice(out, func(a, b int) bool {
		for k := range out[a].Weight {
			if out[a].Weight[k] != out[b].Weight[k] {
				return out[a].Weight[k] > out[b].Weight[k]
			}
		}
		return false
	})
	return out, nil
}

// Pair returns beta(h_alpha).
func Pair(beta, alpha Root) *big.Rat {
	h := algebras.Zero(len(alpha.Coroot), len(alpha.Coroot))
	for i, x := range alpha.Coroot {
		h[i][i].Set(x)
	}
	return value(h, beta.E)
}

// String returns r and q such that beta - r alpha, ..., beta + q alpha is the root string of beta in the direction
// of alpha. The set phi holds the keys of all roots.
func String(phi map[string]bool, beta, alpha Weight) (r, q int) {
	// region string
	for phi[beta.plus(alpha, -(r+1)).key()] {
		r++
	}
	for phi[beta.plus(alpha, q+1).key()] {
		q++
	}
	return r, q
	// endregion
}

// SetOf returns the set of the keys of the weights.
func SetOf(ws []Weight) map[string]bool {
	phi := map[string]bool{}
	for _, w := range ws {
		phi[w.key()] = true
	}
	return phi
}

// Gram returns the matrix of the Killing form on the diagonal matrices in diag: the sum of gamma(a_i) gamma(a_j) over
// the roots gamma.
func Gram(rs []Root, r int) algebras.Matrix {
	g := algebras.Zero(r, r)
	for _, x := range rs {
		for i := range r {
			for j := range r {
				g[i][j].Add(g[i][j], big.NewRat(int64(x.Weight[i]*x.Weight[j]), 1))
			}
		}
	}
	return g
}

// SL returns sl_n with the diagonal matrices E_ii - E_(i+1)(i+1).
func SL(n int) (algebras.Algebra, [][]int) {
	var d [][]int
	for i := 0; i+1 < n; i++ {
		a := make([]int, n)
		a[i], a[i+1] = 1, -1
		d = append(d, a)
	}
	return algebras.SL(n), d
}

// split returns the diagonal matrices E_ii - E_(n+i)(n+i) of size m.
func split(n, m int) [][]int {
	d := make([][]int, n)
	for i := range d {
		d[i] = make([]int, m)
		d[i][i], d[i][n+i] = 1, -1
	}
	return d
}

// blocks returns the matrix with the blocks 0, I, s I, 0 in the first 2n places, and 1 in the place m when m = 2n + 1.
func blocks(n, m int, s int64) algebras.Matrix {
	a := algebras.Zero(m, m)
	for i := range n {
		a[i][n+i].SetInt64(1)
		a[n+i][i].SetInt64(s)
	}
	if m > 2*n {
		a[m-1][m-1].SetInt64(1)
	}
	return a
}

// SO returns the algebra of the symmetric form with the blocks 0, I, I, 0, and 1 in the last place when m is odd.
// Over the complex numbers it is a copy of the skew-symmetric matrices.
func SO(m int) (algebras.Algebra, [][]int) {
	return algebras.FormAlgebra(blocks(m/2, m, 1)), split(m/2, m)
}

// SP returns sp_2n, the algebra of the alternating form with the blocks 0, I, -I, 0.
func SP(n int) (algebras.Algebra, [][]int) {
	return algebras.FormAlgebra(blocks(n, 2*n, -1)), split(n, 2*n)
}
