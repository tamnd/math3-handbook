// Package lie computes the Lie algebras of the classical groups from their equations, the orbits of GL_n on the
// nilpotent n by n matrices, and a few facts about small linear algebraic groups that A11, Chapter 2 uses. All
// arithmetic is exact, over Q with math/big.Rat or over a prime field F_p, with the fields of examples/A11/hopf.
//
// The Lie algebra of a group G given by equations f_1 = ... = f_s = 0 in the n by n matrices is computed as in
// Chapter 1: a matrix X lies in it exactly when f_j(1 + εX) = 0 in k[ε] for all j, where ε^2 = 0. The program
// evaluates each equation at 1 + εE_ab for each matrix unit E_ab, takes the coefficient of ε, and finds the rank of
// the resulting linear map. The kernel is the Lie algebra of the group scheme with these equations; it contains the
// tangent space of the variety at 1.
package lie

// This file serves A11, Chapter 2, "Linear algebraic groups and their Lie algebras".

import "github.com/tamnd/math3-handbook/examples/A11/hopf"

// Dual is a dual number A + Bε over a field, with ε^2 = 0.
type Dual[E any] struct{ A, B E }

type dualRing[E any] struct{ F hopf.Field[E] }

func (d dualRing[E]) zero() Dual[E] { return Dual[E]{d.F.Zero(), d.F.Zero()} }
func (d dualRing[E]) one() Dual[E]  { return Dual[E]{d.F.One(), d.F.Zero()} }
func (d dualRing[E]) add(x, y Dual[E]) Dual[E] {
	return Dual[E]{d.F.Add(x.A, y.A), d.F.Add(x.B, y.B)}
}
func (d dualRing[E]) sub(x, y Dual[E]) Dual[E] {
	return Dual[E]{d.F.Sub(x.A, y.A), d.F.Sub(x.B, y.B)}
}
func (d dualRing[E]) mul(x, y Dual[E]) Dual[E] {
	return Dual[E]{d.F.Mul(x.A, y.A), d.F.Add(d.F.Mul(x.A, y.B), d.F.Mul(x.B, y.A))}
}
func (d dualRing[E]) scalar(c int64) Dual[E] { return Dual[E]{d.F.Int(c), d.F.Zero()} }

// Equations returns the values f_1(g), ..., f_s(g) of the equations of a group at a matrix g over k[ε].
type Equations[E any] func(d dualRing[E], g [][]Dual[E]) []Dual[E]

// Group is a group of n by n matrices given by its equations.
type Group[E any] struct {
	Name string
	N    int
	Eqs  Equations[E]
}

// unitPoint returns the matrix 1 + εE_ab over k[ε].
func unitPoint[E any](d dualRing[E], n, a, b int) [][]Dual[E] {
	g := make([][]Dual[E], n)
	for i := range g {
		g[i] = make([]Dual[E], n)
		for j := range g[i] {
			g[i][j] = d.zero()
			if i == j {
				g[i][j] = d.one()
			}
		}
	}
	g[a][b].B = d.F.Add(g[a][b].B, d.F.One())
	return g
}

// Jacobian returns the matrix of the differential at 1 of the equations: one column for each matrix unit E_ab, in
// the order (0,0), (0,1), ..., and one row for each equation. It also reports whether the identity satisfies the
// equations.
func (G Group[E]) Jacobian(F hopf.Field[E]) ([][]E, bool) {
	d := dualRing[E]{F}
	n := G.N
	var cols [][]E
	ok := true
	for a := 0; a < n; a++ {
		for b := 0; b < n; b++ {
			vals := G.Eqs(d, unitPoint(d, n, a, b))
			col := make([]E, len(vals))
			for j, v := range vals {
				if !F.IsZero(v.A) {
					ok = false
				}
				col[j] = v.B
			}
			cols = append(cols, col)
		}
	}
	rows := make([][]E, len(cols[0]))
	for j := range rows {
		rows[j] = make([]E, len(cols))
		for c := range cols {
			rows[j][c] = cols[c][j]
		}
	}
	return rows, ok
}

// LieDim returns n^2 minus the rank of the Jacobian at 1: the dimension of the Lie algebra of the group scheme given
// by the equations.
func (G Group[E]) LieDim(F hopf.Field[E]) int {
	jac, ok := G.Jacobian(F)
	if !ok {
		panic("lie: the identity does not satisfy the equations of " + G.Name)
	}
	return G.N*G.N - Rank(F, jac)
}

// Rank returns the rank of a matrix over F, by Gaussian elimination on a copy.
func Rank[E any](F hopf.Field[E], m [][]E) int {
	a := make([][]E, len(m))
	for i := range m {
		a[i] = append([]E(nil), m[i]...)
	}
	r := 0
	for c := 0; len(a) > 0 && c < len(a[0]); c++ {
		p := -1
		for i := r; i < len(a); i++ {
			if !F.IsZero(a[i][c]) {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		a[r], a[p] = a[p], a[r]
		inv := F.Inv(a[r][c])
		for i := range a {
			if i != r && !F.IsZero(a[i][c]) {
				f := F.Mul(a[i][c], inv)
				for k := c; k < len(a[i]); k++ {
					a[i][k] = F.Sub(a[i][k], F.Mul(f, a[r][k]))
				}
			}
		}
		r++
	}
	return r
}
