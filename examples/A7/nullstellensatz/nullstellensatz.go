// Package nullstellensatz searches for certificates 1 = a f + b g that two polynomials have no common zero, by linear
// algebra in bounded degree, makes a polynomial monic in its last variable by a linear change of variables, and
// computes the residue fields of Z[x]. The coefficients are exact rational numbers.
package nullstellensatz

import (
	"fmt"
	"math/big"
	"sort"
	"strings"
)

// This file serves A7, Chapter 6, "Hilbert's Nullstellensatz".

// Mono is a monomial, given by its exponents: Mono{2, 0, 1} is x_1^2 x_3. It has room for up to four variables.
type Mono [4]int

// Degree returns the total degree of the monomial.
func (m Mono) Degree() int { return m[0] + m[1] + m[2] + m[3] }

// Poly is a polynomial over Q, a map from monomials to nonzero coefficients.
type Poly map[Mono]*big.Rat

// Term is the term C x_1^E[0] x_2^E[1] ... of a polynomial with integer coefficients.
type Term struct {
	C int64
	E Mono
}

// New returns the sum of the terms.
func New(terms ...Term) Poly {
	p := make(Poly)
	for _, t := range terms {
		p.add(t.E, new(big.Rat).SetInt64(t.C))
	}
	return p
}

// add adds c times the monomial m to p.
func (p Poly) add(m Mono, c *big.Rat) {
	s := new(big.Rat).Set(c)
	if old, ok := p[m]; ok {
		s.Add(s, old)
	}
	if s.Sign() == 0 {
		delete(p, m)
		return
	}
	p[m] = s
}

// Plus returns p + q.
func (p Poly) Plus(q Poly) Poly {
	r := make(Poly)
	for m, c := range p {
		r.add(m, c)
	}
	for m, c := range q {
		r.add(m, c)
	}
	return r
}

// Times returns p q.
func (p Poly) Times(q Poly) Poly {
	r := make(Poly)
	for m, c := range p {
		for n, d := range q {
			e := Mono{m[0] + n[0], m[1] + n[1], m[2] + n[2], m[3] + n[3]}
			r.add(e, new(big.Rat).Mul(c, d))
		}
	}
	return r
}

// Shift returns the product of p and the monomial m.
func (p Poly) Shift(m Mono) Poly { return p.Times(Poly{m: big.NewRat(1, 1)}) }

// Equal reports whether p and q are the same polynomial.
func (p Poly) Equal(q Poly) bool {
	if len(p) != len(q) {
		return false
	}
	for m, c := range p {
		if d, ok := q[m]; !ok || c.Cmp(d) != 0 {
			return false
		}
	}
	return true
}

// Degree returns the total degree of p, or -1 when p is zero.
func (p Poly) Degree() int {
	d := -1
	for m := range p {
		d = max(d, m.Degree())
	}
	return d
}

// String writes p with the variables x, y, z, w, the terms of higher degree first.
func (p Poly) String() string {
	if len(p) == 0 {
		return "0"
	}
	ms := make([]Mono, 0, len(p))
	for m := range p {
		ms = append(ms, m)
	}
	sort.Slice(ms, func(i, j int) bool { return before(ms[j], ms[i]) })
	var out []string
	for _, m := range ms {
		s := p[m].RatString()
		for i, e := range m {
			if e > 0 {
				s += fmt.Sprintf(" %c^%d", "xyzw"[i], e)
			}
		}
		out = append(out, s)
	}
	return strings.Join(out, " + ")
}

// before orders monomials by total degree, then by the exponents of x_1, x_2, ...
func before(m, n Mono) bool {
	if m.Degree() != n.Degree() {
		return m.Degree() < n.Degree()
	}
	for i := range m {
		if m[i] != n[i] {
			return m[i] < n[i]
		}
	}
	return false
}

// vars returns the number of variables that occur in the polynomials: the largest i such that x_i does.
func vars(ps ...Poly) int {
	n := 0
	for _, p := range ps {
		for m := range p {
			for i, e := range m {
				if e > 0 {
					n = max(n, i+1)
				}
			}
		}
	}
	return n
}

// Monomials returns the monomials of total degree at most N in the first n variables. There are binomial(n + N, n).
func Monomials(n, N int) []Mono {
	var out []Mono
	var walk func(i, left int, m Mono)
	walk = func(i, left int, m Mono) {
		if i == n {
			out = append(out, m)
			return
		}
		for e := 0; e <= left; e++ {
			m[i] = e
			walk(i+1, left-e, m)
		}
	}
	walk(0, N, Mono{})
	return out
}

// solve finds rational numbers c_j with sum_j c_j cols[j] = h, by Gaussian elimination. Free unknowns are set to 0.
func solve(cols []Poly, h Poly) ([]*big.Rat, bool) {
	row := make(map[Mono]map[int]*big.Rat) // the equation of each monomial; column len(cols) is the right side
	put := func(j int, p Poly) {
		for m, c := range p {
			if row[m] == nil {
				row[m] = make(map[int]*big.Rat)
			}
			row[m][j] = new(big.Rat).Set(c)
		}
	}
	for j, p := range cols {
		put(j, p)
	}
	put(len(cols), h)
	c := make([]*big.Rat, len(cols))
	for j := range c {
		c[j] = new(big.Rat)
	}
	pivot := make(map[int]map[int]*big.Rat) // the reduced equation in which unknown j comes first
	order := make([]Mono, 0, len(row))
	for m := range row {
		order = append(order, m)
	}
	sort.Slice(order, func(i, j int) bool { return before(order[i], order[j]) })
	for _, m := range order {
		r := row[m]
		for {
			j := first(r)
			if j < 0 {
				break // the equation 0 = 0
			}
			if j == len(cols) {
				return nil, false // the equation 0 = c with c != 0
			}
			q, ok := pivot[j]
			if !ok {
				inv := new(big.Rat).Inv(r[j])
				for i := range r {
					r[i].Mul(r[i], inv)
				}
				pivot[j] = r
				break
			}
			lead := new(big.Rat).Set(r[j])
			for i, v := range q {
				s := new(big.Rat).Mul(lead, v)
				s.Neg(s)
				if r[i] != nil {
					s.Add(s, r[i])
				}
				if s.Sign() == 0 {
					delete(r, i)
				} else {
					r[i] = s
				}
			}
		}
	}
	for j := len(cols) - 1; j >= 0; j-- {
		for i, v := range pivot[j] {
			if i == len(cols) {
				c[j].Add(c[j], v)
			} else if i > j {
				c[j].Sub(c[j], new(big.Rat).Mul(v, c[i]))
			}
		}
	}
	return c, true
}

// first returns the least index in the equation r, or -1 when r is empty.
func first(r map[int]*big.Rat) int {
	j := -1
	for i := range r {
		if j < 0 || i < j {
			j = i
		}
	}
	return j
}

// Combination returns polynomials a and b of total degree at most N with h = u f + v g, or ok = false when there are
// none.
func Combination(h, f, g Poly, N int) (u, v Poly, ok bool) {
	// region certificate
	mons := Monomials(vars(f, g, h), N) // the monomials of total degree at most N
	var cols []Poly                     // the products (monomial)*f, then (monomial)*g
	for _, p := range []Poly{f, g} {
		for _, m := range mons {
			cols = append(cols, p.Shift(m))
		}
	}
	c, ok := solve(cols, h) // one linear equation for each monomial that occurs
	if !ok {
		return nil, nil, false // no u and v of degree at most N
	}
	u, v = make(Poly), make(Poly)
	for i, m := range mons {
		u.add(m, c[i])
		v.add(m, c[len(mons)+i])
	}
	return u, v, true
	// endregion
}

// Certificate returns u and v of total degree at most N with 1 = u f + v g, or ok = false when there are none.
func Certificate(f, g Poly, N int) (u, v Poly, ok bool) {
	return Combination(New(Term{1, Mono{}}), f, g, N)
}

// Substitute returns the polynomial that x_i -> x_i + c_i x_n for i < n makes from p, where n = len(c) + 1.
func (p Poly) Substitute(c []int64) Poly {
	n := len(c) + 1
	out := make(Poly)
	for m, coef := range p {
		t := Poly{Mono{}: new(big.Rat).Set(coef)}
		for i := 0; i < n; i++ {
			var x, last Mono
			x[i], last[n-1] = 1, 1
			lin := New(Term{1, x})
			if i < n-1 {
				lin = New(Term{1, x}, Term{c[i], last})
			}
			for e := 0; e < m[i]; e++ {
				t = t.Times(lin)
			}
		}
		out = out.Plus(t)
	}
	return out
}

// Lead returns the coefficient of the monomial x_n^e in p, where x_n is the last of n variables.
func (p Poly) Lead(n, e int) *big.Rat {
	var m Mono
	m[n-1] = e
	if c, ok := p[m]; ok {
		return c
	}
	return new(big.Rat)
}

// next moves c to the next vector with entries 0, ..., e, counting in base e + 1 with c_1 as the lowest digit.
func next(c []int64, e int64) {
	for i := range c {
		if c[i] < e {
			c[i]++
			return
		}
		c[i] = 0
	}
}

// Normalize returns integers c_1, ..., c_{n-1} such that x_i -> x_i + c_i x_n for i < n makes the nonzero polynomial f
// in n variables monic in x_n up to a constant, together with the new polynomial.
func Normalize(f Poly, n int) ([]int64, Poly) {
	// region normalize
	e := f.Degree()
	c := make([]int64, n-1)
	for {
		g := f.Substitute(c)          // x_i -> x_i + c_i x_n for i < n
		if g.Lead(n, e).Sign() != 0 { // the coefficient of x_n^e, equal to f_e(c, 1)
			return c, g
		}
		next(c, int64(e)) // the next vector with entries 0, 1, ..., e
	}
	// endregion
}

// pow returns p^r for r >= 0.
func pow(p, r int) int {
	n := 1
	for ; r > 0; r-- {
		n *= p
	}
	return n
}

// monic returns the p^d monic polynomials of degree d over F_p. A polynomial in one variable is the list of its
// coefficients, the constant term first.
func monic(p, d int) [][]int {
	var out [][]int
	for i := 0; i < pow(p, d); i++ {
		h := make([]int, d+1)
		for j, v := 0, i; j < d; j, v = j+1, v/p {
			h[j] = v % p
		}
		h[d] = 1
		out = append(out, h)
	}
	return out
}

// rem returns the remainder of g on division by the monic polynomial h modulo p.
func rem(g, h []int, p int) []int {
	r := make([]int, len(g))
	for i, v := range g {
		r[i] = ((v % p) + p) % p
	}
	d := len(h) - 1
	for i := len(r) - 1; i >= d; i-- {
		q := r[i]
		for j := 0; j <= d; j++ {
			r[i-d+j] = (((r[i-d+j] - q*h[j]) % p) + p) % p
		}
	}
	return r[:min(d, len(r))]
}

// isZero reports whether all coefficients are 0.
func isZero(r []int) bool {
	for _, v := range r {
		if v != 0 {
			return false
		}
	}
	return true
}

// Residue returns the number of elements of Z[x]/(p, g) for a prime p and a monic g of degree at least 1, and reports
// whether this ring is a field. The coefficients of g are listed from the constant term up.
func Residue(g []int, p int) (int, bool) {
	// region residue
	r := len(g) - 1
	size := pow(p, r) // the residue classes are the polynomials of degree below r over F_p
	for d := 1; 2*d <= r; d++ {
		for _, h := range monic(p, d) { // the p^d monic polynomials of degree d
			if isZero(rem(g, h, p)) {
				return size, false // h divides g modulo p, so its class is a zero divisor
			}
		}
	}
	return size, true // g is irreducible modulo p, and the quotient is a field
	// endregion
}
