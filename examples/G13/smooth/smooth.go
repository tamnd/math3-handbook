// Package smooth differentiates polynomials with dual numbers, and it finds the primes p at which a plane curve with
// integer coefficients gets a singular point over F_p.
package smooth

import (
	"math/big"
	"slices"

	"github.com/tamnd/math3-handbook/examples/G13/spec"
)

// This file serves G13, Chapter 10, "Differentials and smooth morphisms".

// region dual

// Dual is the number A + B e over Z/m, where e^2 = 0.
type Dual struct{ A, B int }

// Taylor returns f(a + e) for f = c[0] + c[1] x + c[2] x^2 + ... over Z/m. The numbers a and c[i] lie between 0 and m-1.
func Taylor(c []int, a, m int) Dual {
	var r Dual
	for i := len(c) - 1; i >= 0; i-- {
		r = Dual{(r.A*a + c[i]) % m, (r.A + r.B*a) % m} // r (a + e) + c[i]
	}
	return r
}

// endregion

// Poly is a polynomial in x over Z: the coefficients of 1, x, x^2, ..., and the last one is not 0.
type Poly []*big.Int

// New returns the polynomial with the coefficients c[0], c[1], ....
func New(c ...int64) Poly {
	f := make(Poly, len(c))
	for i := range c {
		f[i] = big.NewInt(c[i])
	}
	return f.trim()
}

func (f Poly) trim() Poly {
	for len(f) > 0 && f[len(f)-1].Sign() == 0 {
		f = f[:len(f)-1]
	}
	return f
}

// add returns f + c x^s h.
func (f Poly) add(h Poly, c *big.Int, s int) Poly {
	r := make(Poly, max(len(f), len(h)+s))
	for i := range r {
		r[i] = new(big.Int)
		if i < len(f) {
			r[i].Set(f[i])
		}
		if i >= s && i-s < len(h) {
			r[i].Add(r[i], new(big.Int).Mul(c, h[i-s]))
		}
	}
	return r.trim()
}

func (f Poly) mul(h Poly) Poly {
	var r Poly
	for i, c := range f {
		r = r.add(h, c, i)
	}
	return r
}

// derivative returns df/dx.
func (f Poly) derivative() Poly {
	var r Poly
	for i := 1; i < len(f); i++ {
		r = append(r, new(big.Int).Mul(f[i], big.NewInt(int64(i))))
	}
	return r
}

// Curve is a polynomial g in x and y: g[j] is the coefficient of y^j. It is monic in y if the last entry is 1.
type Curve []Poly

// dx and dy return the two derivatives. They have at most as many entries as g.
func (g Curve) dx() Curve {
	h := make(Curve, len(g))
	for j := range g {
		h[j] = g[j].derivative()
	}
	return h
}

func (g Curve) dy() Curve {
	h := make(Curve, len(g))
	for j := 1; j < len(g); j++ {
		h[j-1] = g[j].mul(New(int64(j)))
	}
	return h
}

// matrix returns the matrix of the multiplication by h on Z[x, y]/(g) in the basis 1, y, ..., y^(e-1). The polynomial g
// is monic in y of degree e, and the last entry of h, the coefficient of y^e, is 0.
func (g Curve) matrix(h Curve) [][]Poly {
	e, minus := len(g)-1, big.NewInt(-1)
	m := make([][]Poly, e)
	column := slices.Clone(h[:e])
	for range e {
		for i := range m {
			m[i] = append(m[i], column[i])
		}
		top := column[e-1] // multiply the column by y
		copy(column[1:], column[:e-1])
		column[0] = nil
		for i := range column {
			column[i] = column[i].add(g[i].mul(top), minus, 0)
		}
	}
	return m
}

// det returns the determinant by expansion along the first row.
func det(m [][]Poly) Poly {
	if len(m) == 0 {
		return New(1)
	}
	var d Poly
	for j := range m[0] {
		var minor [][]Poly
		for _, row := range m[1:] {
			minor = append(minor, slices.Concat(row[:j], row[j+1:]))
		}
		d = d.add(m[0][j].mul(det(minor)), big.NewInt(int64(1-2*(j%2))), 0)
	}
	return d
}

// resultant returns a number in the ideal (f, h) of Z[x]: a constant one of the two, if it is not 0, or the determinant of
// the Sylvester matrix. The elimination of Bareiss stays in Z.
func resultant(f, h Poly) *big.Int {
	switch {
	case len(f) == 1:
		return f[0]
	case len(h) == 1:
		return h[0]
	case len(f) == 0 || len(h) == 0:
		return new(big.Int)
	}
	n := len(f) + len(h) - 2
	m := make([][]*big.Int, n)
	for i := range m {
		row, s := f, i
		if i >= len(h)-1 {
			row, s = h, i-len(h)+1
		}
		m[i] = make([]*big.Int, n)
		for j := range m[i] {
			m[i][j] = new(big.Int)
			if j >= s && j-s < len(row) {
				m[i][j].Set(row[j-s])
			}
		}
	}
	last := big.NewInt(1)
	for k := range n - 1 {
		i := slices.IndexFunc(m[k:], func(row []*big.Int) bool { return row[k].Sign() != 0 })
		if i < 0 {
			return new(big.Int)
		}
		if i > 0 { // a change of the sign
			m[k], m[k+i] = m[k+i], m[k]
			for _, c := range m[k] {
				c.Neg(c)
			}
		}
		for _, row := range m[k+1:] {
			for j := n - 1; j >= k; j-- {
				c := new(big.Int).Mul(row[j], m[k][k])
				c.Sub(c, new(big.Int).Mul(row[k], m[k][j]))
				row[j] = c.Quo(c, last)
			}
		}
		last = m[k][k]
	}
	return m[n-1][n-1]
}

// primes returns the primes that divide n, for n not 0.
func primes(n *big.Int) []int {
	var out []int
	n = new(big.Int).Abs(n)
	q, r := new(big.Int), new(big.Int)
	for p := int64(2); n.Cmp(big.NewInt(p*p)) >= 0; p++ {
		for d := big.NewInt(p); ; n.Set(q) {
			if q.QuoRem(n, d, r); r.Sign() != 0 {
				break
			}
			if !slices.Contains(out, int(p)) {
				out = append(out, int(p))
			}
		}
	}
	if n.Cmp(big.NewInt(1)) > 0 && !slices.Contains(out, int(n.Int64())) {
		out = append(out, int(n.Int64()))
	}
	return out
}

// Singular returns the monic polynomial D_p over F_p, or 0. Its roots over the algebraic closure are the x-coordinates of
// the singular points of the curve g = 0. The polynomial g is monic in y.
func Singular(g Curve, p int) []int {
	R := spec.Poly{P: p}
	a, b := g.matrix(g.dy()), g.matrix(g.dx())
	m := make([][][]int, len(a))
	for i := range m {
		for _, f := range slices.Concat(a[i], b[i]) {
			c := make([]int, len(f))
			for k := range f {
				c[k] = int(new(big.Int).Mod(f[k], big.NewInt(int64(p))).Int64())
			}
			m[i] = append(m[i], R.Reduce(c))
		}
	}
	D := R.Const(1)
	for i := range m {
		for j := i + 1; j < len(m[i]); j++ {
			for !R.IsZero(m[i][j]) { // the Euclidean algorithm for the entries i and j of row i
				q, _ := R.DivMod(m[i][i], m[i][j])
				q = R.Mul(R.Const(-1), q)
				for _, row := range m[i:] {
					row[i], row[j] = row[j], R.Add(row[i], R.Mul(q, row[j]))
				}
			}
		}
		D = R.Mul(D, m[i][i])
	}
	if R.IsZero(D) {
		return D
	}
	D, _ = R.DivMod(D, D[len(D)-1:])
	return D
}

// region bad

// Bad returns D_p for each bad prime p of the curve g = 0, where g is monic in y. The answer false means "no answer".
func Bad(g Curve) (map[int][]int, bool) {
	N := resultant(det(g.matrix(g.dy())), det(g.matrix(g.dx())))
	if N.Sign() == 0 {
		return nil, false
	}
	bad := map[int][]int{}
	for _, p := range primes(N) {
		if D := Singular(g, p); len(D) != 1 { // D is not a constant, or it is 0 and has length 0
			bad[p] = D
		}
	}
	return bad, true
}

// endregion
