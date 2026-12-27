package cad

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F8/rcf"
)

// A Cell is a cell of the plane. Its dimension is Dim, and Signs has the sign
// of each input polynomial on it.
type Cell struct {
	Dim   int
	Signs []int
}

// A Column is the list of the cells over one cell of the x-axis, from below.
type Column struct {
	X     *Alg // a point of the cell of the axis
	Dim   int  // 0 over a cut, 1 over an interval
	Cells []Cell
}

// Cuts returns the squarefree polynomial whose real roots are the cuts, and
// the polynomial P whose roots over each x separate the cells.
func Cuts(ps []Poly2) (cut rcf.Poly, p Poly2) {
	cut, p = rcf.P(1), Poly2{rcf.P(1)}
	for _, q := range ps {
		if q = trim(q); len(q) == 0 {
			continue
		}
		cut = cut.Mul(q.content())
		if q = q.primitive(); q.deg() < 1 {
			continue
		}
		q = quo2(q, gcd2(q, q.deriv().primitive()))
		p = p.mul(quo2(q, gcd2(p, q))).primitive()
	}
	if p.deg() >= 1 {
		cut = cut.Mul(p.lead())
	}
	if p.deg() >= 2 {
		cut = cut.Mul(Resultant(p, p.deriv()))
	}
	return squarefree(cut), p
}

// region decompose
// Decompose returns the columns of a cell decomposition of the plane, from
// left to right. On each cell the sign of each polynomial in ps is constant.
func Decompose(ps []Poly2) []Column {
	cut, p := Cuts(ps)
	if cut.Deg() < 1 {
		return []Column{column(Rational(new(big.Rat)), 1, ps, p)}
	}
	iv := rcf.Isolate(cut)
	if len(iv) == 0 {
		return []Column{column(Rational(new(big.Rat)), 1, ps, p)}
	}
	cs := []Column{column(Rational(iv[0].Lo), 1, ps, p)}
	for _, i := range iv {
		cs = append(cs, column(&Alg{cut, i.Lo, i.Hi}, 0, ps, p))
		cs = append(cs, column(Rational(i.Hi), 1, ps, p))
	}
	return cs
}

// endregion

// column returns the cells over x. The roots of p(x, y) separate them.
func column(x *Alg, dim int, ps []Poly2, p Poly2) Column {
	c := Column{X: x, Dim: dim}
	band := func(y *big.Rat) {
		s := make([]int, len(ps))
		for i, q := range ps {
			s[i] = x.Sign(trim(q).at(y))
		}
		c.Cells = append(c.Cells, Cell{dim + 1, s})
	}
	y, roots, _ := x.roots(p)
	band(y)
	for _, r := range roots {
		s := make([]int, len(ps))
		for i, q := range ps {
			s[i] = x.signAtRoot(q, p, r)
		}
		c.Cells = append(c.Cells, Cell{dim, s})
		band(r.Hi)
	}
	return c
}

// Counts returns the number of the cells in each column.
func Counts(cs []Column) []int {
	n := make([]int, len(cs))
	for i, c := range cs {
		n[i] = len(c.Cells)
	}
	return n
}

// Euler returns the Euler characteristic of the union of the cells whose signs
// satisfy the condition in.
func Euler(cs []Column, in func(s []int) bool) int {
	e := 0
	for _, c := range cs {
		for _, z := range c.Cells {
			if in(z.Signs) {
				e += 1 - 2*(z.Dim%2)
			}
		}
	}
	return e
}
