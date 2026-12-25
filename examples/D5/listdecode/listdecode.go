// Package listdecode holds the programs of D5 Coding Theory, Chapter 13 (list decoding). The letters are elements of a
// field f of the package gf. A Reed-Solomon code is given by its distinct points a and its dimension k >= 2, and a
// codeword by its message polynomial of degree less than k.
//
// The interface:
//
//   - numbers: Count, Params, Explicit, Johnson, JohnsonList
//   - polynomials in x and y (type Poly2): Terms, Interpolate, Compose, Hasse, Multiplicity
//   - factors y - g(x): Roots
//   - decoders: GS, Sudan, BruteForce
//
// The text prints the parts of this file between a line "// region <name>" and the next line "// endregion".
package listdecode

import (
	"cmp"
	"slices"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
)

// Count returns the number of monomials x^i y^j with i + (k-1)j <= d, for k >= 2.
func Count(d, k int) int {
	l := d / (k - 1) // the largest j
	return (l+1)*(d+1) - (k-1)*l*(l+1)/2
}

// Params returns the least degree d with Count(d, k) > nr(r+1)/2, the needed number t of agreements and the radius
// e = n - t, for length n, dimension k and multiplicity r.
func Params(n, k, r int) (d, t, e int) {
	// region params
	for Count(d, k) <= n*r*(r+1)/2 {
		d++
	}
	t = d/r + 1 // the least t with rt > d
	return d, t, n - t
	// endregion
}

// Johnson returns the largest e with e < n - sqrt(n(k-1)).
func Johnson(n, k int) int {
	e := -1
	for (n-e-1)*(n-e-1) > n*(k-1) && e < n-1 {
		e++
	}
	return e
}

// Explicit returns the multiplicity r and the degree d = rt - 1 of the proof of the theorem of Guruswami and Sudan,
// for t = n - e agreements with t^2 > n(k-1).
func Explicit(n, k, e int) (r, d int) {
	t, m := n-e, n*(k-1)
	r = (m + t*t - m - 1) / (t*t - m) // m / (t^2 - m), rounded up
	return r, r*t - 1
}

// JohnsonList returns the integer part of d/(d - 2e + e^2/(n theta)), the bound for the number of codewords in a ball
// of radius e, with theta = 1 - 1/q. The radius must be less than n J_q(d/n).
func JohnsonList(q, n, d, e int) int {
	den := (d-2*e)*n*(q-1) + e*e*q
	return d * n * (q - 1) / den
}

// Poly2 is a polynomial in x and y. Q[j] is the coefficient of y^j, a polynomial in x.
type Poly2 []gf.Poly

// Term is the monomial x^I y^J.
type Term struct{ I, J int }

// Terms returns the monomials with i + (k-1)j <= d in the order of this number, and of j where it is equal.
func Terms(d, k int) []Term {
	var ts []Term
	for j := 0; (k-1)*j <= d; j++ {
		for i := 0; i+(k-1)*j <= d; i++ {
			ts = append(ts, Term{i, j})
		}
	}
	slices.SortStableFunc(ts, func(s, t Term) int { return cmp.Compare(s.I+(k-1)*s.J, t.I+(k-1)*t.J) })
	return ts
}

// binomials returns the table of C(i, u) modulo p for 0 <= u <= i <= n.
func binomials(n, p int) [][]int {
	c := make([][]int, n+1)
	for i := range c {
		c[i] = make([]int, n+1)
		c[i][0] = 1
		for u := 1; u <= i; u++ {
			c[i][u] = (c[i-1][u-1] + c[i-1][u]) % p
		}
	}
	return c
}

// Interpolate returns a polynomial Q != 0 with multiplicity at least r at each point (a_i, y_i). Its weighted degree is
// the least possible one.
func Interpolate(f *gf.Field, a, y []int, k, r int) Poly2 {
	d, _, _ := Params(len(a), k, r)
	ts, c := Terms(d, k), binomials(d, f.P)
	// region system
	var rows [][]int
	for l := range a {
		for u := range r {
			for v := range r - u { // the condition Q^[u,v](a_l, y_l) = 0
				row := make([]int, len(ts))
				for s, m := range ts {
					if m.I >= u && m.J >= v {
						x := f.Mul(c[m.I][u], f.Pow(a[l], m.I-u))
						row[s] = f.Mul(x, f.Mul(c[m.J][v], f.Pow(y[l], m.J-v)))
					}
				}
				rows = append(rows, row)
			}
		}
	}
	// endregion
	return combine(ts, firstRelation(f, rows))
}

// firstRelation returns coefficients of a relation between the columns of the matrix, whose last nonzero coefficient
// is as early as possible. The matrix must have more columns than rows. The function overwrites it.
func firstRelation(f *gf.Field, rows [][]int) []int {
	col := 0
	for ; ; col++ { // the columns before col are independent, and row s has its first nonzero entry in column s
		p := col
		for p < len(rows) && rows[p][col] == 0 {
			p++
		}
		if p == len(rows) {
			break
		}
		rows[col], rows[p] = rows[p], rows[col]
		pivot, inv := rows[col], f.Inv(rows[col][col])
		for _, row := range rows[col+1:] {
			if row[col] == 0 {
				continue
			}
			m := f.Mul(row[col], inv)
			for s := col; s < len(row); s++ {
				row[s] = f.Sub(row[s], f.Mul(m, pivot[s]))
			}
		}
	}
	x := make([]int, col+1)
	x[col] = 1
	for s := col - 1; s >= 0; s-- { // back substitution
		sum := 0
		for j := s + 1; j <= col; j++ {
			sum = f.Add(sum, f.Mul(rows[s][j], x[j]))
		}
		x[s] = f.Neg(f.Div(sum, rows[s][s]))
	}
	return x
}

func combine(ts []Term, x []int) Poly2 {
	var q Poly2
	for s, c := range x {
		if c == 0 {
			continue
		}
		m := ts[s]
		for len(q) <= m.J {
			q = append(q, nil)
		}
		for len(q[m.J]) <= m.I {
			q[m.J] = append(q[m.J], 0)
		}
		q[m.J][m.I] = c
	}
	return q
}

// Compose returns the polynomial Q(x, g(x)).
func Compose(f *gf.Field, q Poly2, g gf.Poly) gf.Poly {
	var s gf.Poly
	for _, c := range slices.Backward(q) { // Horner's rule in y
		s = f.PolyAdd(f.PolyMul(s, g), c)
	}
	return s
}

// Hasse returns the value at (a, b) of the Hasse derivative Q^[u,v], the coefficient of x^u y^v in Q(x+a, y+b).
func Hasse(f *gf.Field, q Poly2, u, v, a, b int) int {
	n := len(q)
	for _, p := range q {
		n = max(n, len(p))
	}
	c, sum := binomials(n, f.P), 0
	for j := v; j < len(q); j++ {
		for i := u; i < len(q[j]); i++ {
			m := f.Mul(f.Mul(c[i][u], c[j][v]), f.Mul(f.Pow(a, i-u), f.Pow(b, j-v)))
			sum = f.Add(sum, f.Mul(q[j][i], m))
		}
	}
	return sum
}

// Multiplicity returns the multiplicity of Q != 0 at (a, b).
func Multiplicity(f *gf.Field, q Poly2, a, b int) int {
	for r := 0; ; r++ {
		for u := 0; u <= r; u++ {
			if Hasse(f, q, u, r-u, a, b) != 0 {
				return r
			}
		}
	}
}

// Roots returns all polynomials g of degree less than k with Q(x, g(x)) = 0, for Q != 0. The number nodes[s] counts the
// polynomials that the search looked at after s steps, for 0 <= s <= k.
func Roots(f *gf.Field, q Poly2, k int) (list []gf.Poly, nodes []int) {
	nodes = make([]int, k+1)
	// region roots
	var visit func(p Poly2, g gf.Poly)
	visit = func(p Poly2, g gf.Poly) {
		nodes[len(g)]++
		if len(g) == k {
			if p[0].Deg() < 0 { // p(x, 0) = 0
				list = append(list, g)
			}
			return
		}
		p = divideX(p)
		for _, c := range f.Roots(atZero(p)) {
			visit(substitute(f, p, c), append(slices.Clone(g), c))
		}
	}
	visit(q, nil)
	// endregion
	return list, nodes
}

// divideX divides Q != 0 by the highest power of x that divides it.
func divideX(q Poly2) Poly2 {
	for {
		for _, p := range q {
			if p.Coeff(0) != 0 {
				return q
			}
		}
		next := make(Poly2, len(q))
		for j, p := range q {
			if len(p) > 0 {
				next[j] = p[1:]
			}
		}
		q = next
	}
}

// atZero returns the polynomial Q(0, y) in y.
func atZero(q Poly2) gf.Poly {
	p := make(gf.Poly, len(q))
	for j := range q {
		p[j] = q[j].Coeff(0)
	}
	return p
}

// substitute returns Q(x, xy + c).
func substitute(f *gf.Field, q Poly2, c int) Poly2 {
	b, s := binomials(len(q), f.P), make(Poly2, len(q))
	for v := range s {
		var sum gf.Poly
		for j := v; j < len(q); j++ {
			sum = f.PolyAdd(sum, f.PolyScale(f.Mul(b[j][v], f.Pow(c, j-v)), q[j]))
		}
		if len(sum) > 0 {
			s[v] = append(make(gf.Poly, v), sum...) // times x^v
		}
	}
	return s
}

// agreements returns the number of indices i with g(a_i) = y_i.
func agreements(f *gf.Field, a, y []int, g gf.Poly) int {
	t := 0
	for i, x := range a {
		if f.Eval(g, x) == y[i] {
			t++
		}
	}
	return t
}

// GS returns the polynomials g of degree less than k with g(a_i) != y_i for at most e indices i, where e is the radius
// of Params for the multiplicity r. It returns the polynomial Q as well.
func GS(f *gf.Field, a []int, k, r int, y []int) (list []gf.Poly, q Poly2) {
	// region gs
	_, t, _ := Params(len(a), k, r)
	q = Interpolate(f, a, y, k, r)
	list, _ = Roots(f, q, k)
	list = slices.DeleteFunc(list, func(g gf.Poly) bool { return agreements(f, a, y, g) < t })
	// endregion
	return list, q
}

// Sudan is GS with multiplicity 1.
func Sudan(f *gf.Field, a []int, k int, y []int) (list []gf.Poly, q Poly2) { return GS(f, a, k, 1, y) }

// BruteForce returns the polynomials of degree less than k with at least t agreements, by trying all q^k of them.
func BruteForce(f *gf.Field, a []int, k, t int, y []int) []gf.Poly {
	var list []gf.Poly
	g := make(gf.Poly, k)
	for {
		if agreements(f, a, y, g) >= t {
			list = append(list, slices.Clone(g))
		}
		i := 0
		for i < k && g[i] == f.Q-1 {
			g[i] = 0
			i++
		}
		if i == k {
			return list
		}
		g[i]++
	}
}
