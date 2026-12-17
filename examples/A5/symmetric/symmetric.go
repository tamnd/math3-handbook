// Package symmetric computes with symmetric polynomials and resultants over
// the rational numbers, as in Chapter 2 of A5. It writes a symmetric
// polynomial in the elementary symmetric polynomials by removing leading
// terms, converts between power sums and elementary symmetric polynomials
// with Newton's identities, and computes resultants as determinants of
// Sylvester matrices, also when the coefficients are polynomials in a
// second variable y.
package symmetric

import (
	"errors"
	"fmt"
	"math/big"
	"sort"
	"strings"

	"github.com/tamnd/math3-handbook/examples/A2/poly"
)

// MPoly is a polynomial in n variables with rational coefficients. The key
// of a term is its exponent vector, and no stored coefficient is zero.
type MPoly struct {
	N     int
	Terms map[string]*big.Rat
}

func key(e []int) string {
	s := make([]string, len(e))
	for i, v := range e {
		s[i] = fmt.Sprint(v)
	}
	return strings.Join(s, ",")
}

func unkey(k string, n int) []int {
	e := make([]int, n)
	for i, f := range strings.Split(k, ",") {
		fmt.Sscan(f, &e[i])
	}
	return e
}

// Zero returns the zero polynomial in n variables.
func Zero(n int) MPoly { return MPoly{N: n, Terms: map[string]*big.Rat{}} }

// Monomial returns c x^e.
func Monomial(c *big.Rat, e []int) MPoly {
	p := Zero(len(e))
	p.add(e, c)
	return p
}

func (p MPoly) add(e []int, c *big.Rat) {
	k := key(e)
	s := new(big.Rat).Set(c)
	if old, ok := p.Terms[k]; ok {
		s.Add(s, old)
	}
	if s.Sign() == 0 {
		delete(p.Terms, k)
	} else {
		p.Terms[k] = s
	}
}

// IsZero reports whether p is zero.
func (p MPoly) IsZero() bool { return len(p.Terms) == 0 }

// Add returns p + c q.
func Add(p MPoly, c *big.Rat, q MPoly) MPoly {
	r := Zero(p.N)
	for k, v := range p.Terms {
		r.Terms[k] = new(big.Rat).Set(v)
	}
	for k, v := range q.Terms {
		r.add(unkey(k, q.N), new(big.Rat).Mul(c, v))
	}
	return r
}

// Mul returns p q.
func Mul(p, q MPoly) MPoly {
	r := Zero(p.N)
	for k1, v1 := range p.Terms {
		e1 := unkey(k1, p.N)
		for k2, v2 := range q.Terms {
			e2 := unkey(k2, q.N)
			e := make([]int, p.N)
			for i := range e {
				e[i] = e1[i] + e2[i]
			}
			r.add(e, new(big.Rat).Mul(v1, v2))
		}
	}
	return r
}

// Pow returns p^k for k >= 0.
func Pow(p MPoly, k int) MPoly {
	r := One(p.N)
	for i := 0; i < k; i++ {
		r = Mul(r, p)
	}
	return r
}

// One returns the constant 1 in n variables.
func One(n int) MPoly { return Monomial(big.NewRat(1, 1), make([]int, n)) }

// Equal reports whether p = q.
func Equal(p, q MPoly) bool { return Add(p, big.NewRat(-1, 1), q).IsZero() }

// Elementary returns e_k in n variables: the sum of the products of k
// distinct variables, and 1 for k = 0.
func Elementary(n, k int) MPoly {
	p := Zero(n)
	var rec func(start, left int, e []int)
	rec = func(start, left int, e []int) {
		if left == 0 {
			p.add(e, big.NewRat(1, 1))
			return
		}
		for i := start; i <= n-left; i++ {
			e[i] = 1
			rec(i+1, left-1, e)
			e[i] = 0
		}
	}
	rec(0, k, make([]int, n))
	return p
}

// PowerSum returns p_k = x_1^k + ... + x_n^k.
func PowerSum(n, k int) MPoly {
	p := Zero(n)
	for i := 0; i < n; i++ {
		e := make([]int, n)
		e[i] = k
		p.add(e, big.NewRat(1, 1))
	}
	return p
}

// lexLess reports whether a < b in the lexicographic order.
func lexLess(a, b []int) bool {
	for i := range a {
		if a[i] != b[i] {
			return a[i] < b[i]
		}
	}
	return false
}

// Lead returns the exponent and the coefficient of the leading term of a
// nonzero p in the lexicographic order with x_1 > x_2 > ... > x_n.
func Lead(p MPoly) ([]int, *big.Rat) {
	var best []int
	for k := range p.Terms {
		e := unkey(k, p.N)
		if best == nil || lexLess(best, e) {
			best = e
		}
	}
	return best, p.Terms[key(best)]
}

// IsSymmetric reports whether p is unchanged by every transposition of
// two neighbouring variables, which generate all permutations.
func IsSymmetric(p MPoly) bool {
	for i := 0; i+1 < p.N; i++ {
		q := Zero(p.N)
		for k, v := range p.Terms {
			e := unkey(k, p.N)
			e[i], e[i+1] = e[i+1], e[i]
			q.add(e, v)
		}
		if !Equal(p, q) {
			return false
		}
	}
	return true
}

// ErrNotSymmetric is returned by Reduce for a polynomial that is not
// symmetric.
var ErrNotSymmetric = errors.New("symmetric: the polynomial is not symmetric")

// Step is one step of Reduce: the leading term c x^lead of the remainder
// and the product c e_1^a_1 ... e_n^a_n that removes it.
type Step struct {
	Lead  []int
	Coeff *big.Rat
	Exps  []int
}

// Reduce writes a symmetric p as a polynomial in e_1, ..., e_n. In the
// result, variable i stands for e_(i+1). It also returns the steps.
func Reduce(p MPoly) (MPoly, []Step, error) {
	if !IsSymmetric(p) {
		return MPoly{}, nil, ErrNotSymmetric
	}
	n := p.N
	es := make([]MPoly, n)
	for i := range es {
		es[i] = Elementary(n, i+1)
	}
	out, steps := Zero(n), []Step(nil)
	// region reduce
	for !p.IsZero() {
		a, c := Lead(p) // a_1 >= a_2 >= ... >= a_n, since p is symmetric
		b := make([]int, n)
		term := Monomial(c, make([]int, n))
		for i := 0; i < n; i++ {
			b[i] = a[i]
			if i+1 < n {
				b[i] -= a[i+1]
			}
			term = Mul(term, Pow(es[i], b[i]))
		}
		out.add(b, c)
		steps = append(steps, Step{Lead: a, Coeff: new(big.Rat).Set(c), Exps: b})
		p = Add(p, big.NewRat(-1, 1), term) // the leading term cancels
	}
	// endregion reduce
	return out, steps, nil
}

// PowerSums returns p_1, ..., p_k of the numbers whose elementary symmetric
// polynomials are e[1], ..., e[n] (e[0] is ignored), by Newton's identities
// p_m = e_1 p_(m-1) - e_2 p_(m-2) + ... + (-1)^(m-1) m e_m, with e_i = 0 for
// i > n.
func PowerSums(e []*big.Rat, k int) []*big.Rat {
	n := len(e) - 1
	p := make([]*big.Rat, k+1)
	p[0] = big.NewRat(int64(n), 1)
	// region newton
	for m := 1; m <= k; m++ {
		s := new(big.Rat)
		for i := 1; i <= m && i <= n; i++ {
			t := new(big.Rat)
			if i == m {
				t.Mul(big.NewRat(int64(m), 1), e[i])
			} else {
				t.Mul(e[i], p[m-i])
			}
			if i%2 == 0 {
				t.Neg(t)
			}
			s.Add(s, t)
		}
		p[m] = s
	}
	// endregion newton
	return p[1:]
}

// Elementaries returns e_1, ..., e_n from the power sums p[1], ..., p[n]
// (p[0] is ignored), solving Newton's identities for e_m:
// m e_m = e_(m-1) p_1 - e_(m-2) p_2 + ... + (-1)^(m-1) p_m.
func Elementaries(p []*big.Rat) []*big.Rat {
	n := len(p) - 1
	e := make([]*big.Rat, n+1)
	e[0] = big.NewRat(1, 1)
	for m := 1; m <= n; m++ {
		s := new(big.Rat)
		for i := 1; i <= m; i++ {
			t := new(big.Rat).Mul(e[m-i], p[i])
			if i%2 == 0 {
				t.Neg(t)
			}
			s.Add(s, t)
		}
		e[m] = s.Quo(s, big.NewRat(int64(m), 1))
	}
	return e[1:]
}

// Sylvester returns the Sylvester matrix of f of degree m and g of degree
// n: n shifted rows of the coefficients of f and m shifted rows of those of
// g, highest coefficient first, a square matrix of size m + n.
func Sylvester(f, g poly.Poly) [][]*big.Rat {
	m, n := f.Degree(), g.Degree()
	s := m + n
	rows := make([][]*big.Rat, s)
	for r := 0; r < s; r++ {
		rows[r] = make([]*big.Rat, s)
		for c := range rows[r] {
			rows[r][c] = new(big.Rat)
		}
	}
	for r := 0; r < n; r++ {
		for i := 0; i <= m; i++ {
			rows[r][r+i].Set(f.Coeff(m - i))
		}
	}
	for r := 0; r < m; r++ {
		for i := 0; i <= n; i++ {
			rows[n+r][r+i].Set(g.Coeff(n - i))
		}
	}
	return rows
}

// Det returns the determinant of a square matrix by Gaussian elimination.
func Det(a [][]*big.Rat) *big.Rat {
	n := len(a)
	m := make([][]*big.Rat, n)
	for i := range a {
		m[i] = make([]*big.Rat, n)
		for j := range a[i] {
			m[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	det := big.NewRat(1, 1)
	for c := 0; c < n; c++ {
		p := c
		for p < n && m[p][c].Sign() == 0 {
			p++
		}
		if p == n {
			return new(big.Rat)
		}
		if p != c {
			m[p], m[c] = m[c], m[p]
			det.Neg(det)
		}
		det.Mul(det, m[c][c])
		for r := c + 1; r < n; r++ {
			f := new(big.Rat).Quo(m[r][c], m[c][c])
			for j := c; j < n; j++ {
				m[r][j].Sub(m[r][j], new(big.Rat).Mul(f, m[c][j]))
			}
		}
	}
	return det
}

// Resultant returns the resultant of f and g, the determinant of their
// Sylvester matrix. Both must have degree at least 1.
func Resultant(f, g poly.Poly) *big.Rat { return Det(Sylvester(f, g)) }

// Bivariate is a polynomial in x and y: entry i is the coefficient of x^i,
// a polynomial in y.
type Bivariate []poly.Poly

func (g Bivariate) at(y *big.Rat) poly.Poly {
	c := make([]*big.Rat, len(g))
	for i, gi := range g {
		c[i] = gi.Eval(y)
	}
	return poly.FromRats(c)
}

func (g Bivariate) degY() int {
	d := 0
	for _, gi := range g {
		if gi.Degree() > d {
			d = gi.Degree()
		}
	}
	return d
}

// ResultantY returns the resultant in x of f(x) and g(x, y), a polynomial
// in y. Its degree in y is at most D = deg f * deg_y g, so the function
// computes the resultant at y = 0, 1, ..., D and interpolates. The degree
// of g in x must be the same at every one of these points.
func ResultantY(f poly.Poly, g Bivariate) (poly.Poly, error) {
	d := f.Degree() * g.degY()
	n := len(g) - 1
	var xs, vs []*big.Rat
	// region resultant
	for k := 0; k <= d; k++ {
		y := big.NewRat(int64(k), 1)
		gy := g.at(y)
		if gy.Degree() != n {
			return nil, fmt.Errorf("symmetric: the degree of g in x drops at y = %d", k)
		}
		xs = append(xs, y)
		vs = append(vs, Resultant(f, gy))
	}
	// endregion resultant
	return interpolate(xs, vs), nil
}

// interpolate returns the polynomial of degree < len(xs) through the
// points (xs[i], vs[i]), by Lagrange's formula.
func interpolate(xs, vs []*big.Rat) poly.Poly {
	out := poly.New()
	for i := range xs {
		basis := poly.New(1)
		for j := range xs {
			if j == i {
				continue
			}
			den := new(big.Rat).Sub(xs[i], xs[j])
			basis = poly.Scale(new(big.Rat).Inv(den), poly.Mul(basis, poly.X(xs[j])))
		}
		out = poly.Add(out, poly.Scale(vs[i], basis))
	}
	return out
}

// String writes p with the variables named by names, terms in decreasing
// lexicographic order.
func (p MPoly) String(names ...string) string {
	if p.IsZero() {
		return "0"
	}
	keys := make([][]int, 0, len(p.Terms))
	for k := range p.Terms {
		keys = append(keys, unkey(k, p.N))
	}
	sort.Slice(keys, func(i, j int) bool { return lexLess(keys[j], keys[i]) })
	var b strings.Builder
	for t, e := range keys {
		c := p.Terms[key(e)]
		var mono []string
		for i, v := range e {
			switch {
			case v == 1:
				mono = append(mono, names[i])
			case v > 1:
				mono = append(mono, fmt.Sprintf("%s^%d", names[i], v))
			}
		}
		abs := new(big.Rat).Abs(c)
		cs := abs.RatString()
		switch {
		case t == 0 && c.Sign() < 0:
			b.WriteString("-")
		case t > 0 && c.Sign() < 0:
			b.WriteString(" - ")
		case t > 0:
			b.WriteString(" + ")
		}
		if len(mono) == 0 {
			b.WriteString(cs)
			continue
		}
		if cs != "1" {
			b.WriteString(cs + " ")
		}
		b.WriteString(strings.Join(mono, " "))
	}
	return b.String()
}
