// Package nfld computes in number fields K = Q[x]/(f) and lists the algebraic
// integers of a given degree whose conjugates are bounded, for Chapter 1 of
// T2.
package nfld

import (
	"errors"
	"math/big"
)

// Poly is a polynomial with rational coefficients. The coefficient of x^i is
// at index i, and the last coefficient is not 0. The zero polynomial is empty.
type Poly []*big.Rat

// NewPoly returns the polynomial with the given integer coefficients, the
// constant term first.
func NewPoly(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, v := range c {
		p[i] = big.NewRat(v, 1)
	}
	return p.trim()
}

func (p Poly) trim() Poly {
	for len(p) > 0 && p[len(p)-1].Sign() == 0 {
		p = p[:len(p)-1]
	}
	return p
}

// At returns the coefficient of x^i, which is 0 past the end.
func (p Poly) At(i int) *big.Rat {
	if i < len(p) {
		return p[i]
	}
	return new(big.Rat)
}

// Equal reports whether p and q are the same polynomial.
func (p Poly) Equal(q Poly) bool {
	if len(p) != len(q) {
		return false
	}
	for i := range p {
		if p[i].Cmp(q[i]) != 0 {
			return false
		}
	}
	return true
}

// AddMul returns p + c*q.
func (p Poly) AddMul(c *big.Rat, q Poly) Poly {
	r := make(Poly, max(len(p), len(q)))
	for i := range r {
		r[i] = new(big.Rat).Mul(c, q.At(i))
		r[i].Add(r[i], p.At(i))
	}
	return r.trim()
}

// Mul returns the product of p and q.
func (p Poly) Mul(q Poly) Poly {
	if len(p) == 0 || len(q) == 0 {
		return nil
	}
	r := make(Poly, len(p)+len(q)-1)
	for i := range r {
		r[i] = new(big.Rat)
	}
	for i, a := range p {
		for j, b := range q {
			r[i+j].Add(r[i+j], new(big.Rat).Mul(a, b))
		}
	}
	return r
}

// DivMod returns the quotient and the remainder of p divided by d, for d not 0.
func (p Poly) DivMod(d Poly) (q, r Poly) {
	r = p.AddMul(new(big.Rat), nil)
	for len(r) >= len(d) {
		t := make(Poly, len(r)-len(d)+1)
		for i := range t {
			t[i] = new(big.Rat)
		}
		t[len(t)-1].Quo(r[len(r)-1], d[len(d)-1])
		q = q.AddMul(big.NewRat(1, 1), t)
		r = r.AddMul(big.NewRat(-1, 1), t.Mul(d))
	}
	return q, r
}

// Field is the number field Q[x]/(f), for f monic and irreducible over Q. An
// element is a polynomial of degree less than the degree of f. It stands for
// its value at the class of x, the primitive element.
type Field struct{ F Poly }

// Mul returns the product of two elements.
func (k Field) Mul(u, v Poly) Poly {
	_, r := u.Mul(v).DivMod(k.F)
	return r
}

// region inverse

// Inverse returns the inverse of u. At each step r0 - t0*u and r1 - t1*u are
// multiples of F, and the degree of r1 falls until r1 is a constant c != 0.
func (k Field) Inverse(u Poly) (Poly, error) {
	r0, r1 := k.F, u
	t0, t1 := Poly(nil), NewPoly(1)
	for len(r1) > 1 {
		q, r := r0.DivMod(r1)
		r0, r1 = r1, r
		t0, t1 = t1, t0.AddMul(big.NewRat(-1, 1), q.Mul(t1))
	}
	if len(r1) == 0 {
		return nil, errors.New("nfld: u is 0, or F is not irreducible")
	}
	return Poly(nil).AddMul(new(big.Rat).Inv(r1[0]), t1), nil
}

// endregion

// MinPoly returns the minimal polynomial of u over Q. It finds the first power
// of u that is a linear combination of the lower ones.
func (k Field) MinPoly(u Poly) Poly {
	type row struct{ vec, comb Poly } // vec is the value of comb at u
	var rows []row
	one := big.NewRat(1, 1)
	pow, mono := NewPoly(1), NewPoly(1)
	for {
		v, c := pow, mono
		for _, r := range rows {
			lead := len(r.vec) - 1
			m := new(big.Rat).Quo(v.At(lead), r.vec[lead])
			m.Neg(m)
			v, c = v.AddMul(m, r.vec), c.AddMul(m, r.comb)
		}
		if len(v) == 0 {
			return c
		}
		// keep the rows sorted, the largest leading index first
		i := 0
		for i < len(rows) && len(rows[i].vec) > len(v) {
			i++
		}
		rows = append(rows[:i], append([]row{{v, c}}, rows[i:]...)...)
		pow, mono = k.Mul(pow, u), mono.Mul(Poly{new(big.Rat), one})
	}
}

// IsInteger reports whether u is an algebraic integer, that is, whether its
// minimal polynomial has integer coefficients.
func (k Field) IsInteger(u Poly) bool {
	for _, c := range k.MinPoly(u) {
		if !c.IsInt() {
			return false
		}
	}
	return true
}

// powerSums returns s_1, ..., s_m, the sums of the powers of the complex roots
// of the monic polynomial f, by Newton's identities.
func powerSums(f Poly, m int) []*big.Rat {
	n := len(f) - 1
	a := func(k int) *big.Rat { // the coefficient of x^(n-k)
		if k > n {
			return new(big.Rat)
		}
		return f[n-k]
	}
	s := make([]*big.Rat, m+1)
	for k := 1; k <= m; k++ {
		s[k] = new(big.Rat).Mul(big.NewRat(int64(-k), 1), a(k))
		for i := 1; i < k; i++ {
			s[k].Sub(s[k], new(big.Rat).Mul(a(i), s[k-i]))
		}
	}
	return s[1:]
}

// fromPowerSums returns the monic polynomial of degree len(s) whose roots have
// the power sums s, by the same identities.
func fromPowerSums(s []*big.Rat) Poly {
	m := len(s)
	f := make(Poly, m+1)
	f[m] = big.NewRat(1, 1)
	for k := 1; k <= m; k++ {
		t := new(big.Rat).Set(s[k-1])
		for i := 1; i < k; i++ {
			t.Add(t, new(big.Rat).Mul(f[m-i], s[k-i-1]))
		}
		f[m-k] = t.Mul(t, big.NewRat(-1, int64(k)))
	}
	return f
}

// shift returns p(x + b).
func (p Poly) shift(b *big.Rat) Poly {
	var r Poly
	for i := len(p) - 1; i >= 0; i-- {
		r = r.Mul(Poly{b, big.NewRat(1, 1)}).AddMul(big.NewRat(1, 1), Poly{p[i]})
	}
	return r
}

// region indisc

// InDisc reports whether all complex roots of the monic polynomial f lie in
// the disc |z| <= b, for a rational b >= 0. The test is exact.
func InDisc(f Poly, b *big.Rat) bool {
	n := len(f) - 1
	s := powerSums(f, n*n)
	for _, v := range s {
		v.Mul(v, v) // the power sums of the n^2 products of two roots
	}
	p := fromPowerSums(s)
	for _, c := range p.shift(new(big.Rat).Mul(b, b)) {
		if c.Sign() < 0 {
			return false
		}
	}
	return true
}

// endregion

// CoeffBound returns the integer part of binomial(n, k) * b^k.
func CoeffBound(n, k int, b *big.Rat) int64 {
	t := new(big.Rat).SetInt(new(big.Int).Binomial(int64(n), int64(k)))
	for range k {
		t.Mul(t, b)
	}
	return new(big.Int).Quo(t.Num(), t.Denom()).Int64()
}

// Candidates returns the number of tuples (a_1, ..., a_n) that Bounded tries
// in degree n.
func Candidates(n int, b *big.Rat) int64 {
	c := int64(1)
	for k := 1; k <= n; k++ {
		c *= 2*CoeffBound(n, k, b) + 1
	}
	return c
}

// all lists the monic polynomials of degree n with integer coefficients and
// all roots in the disc |z| <= b.
func all(n int, b *big.Rat) []Poly {
	var out []Poly
	a := make([]int64, n+1) // a[i] is the coefficient of x^i
	a[n] = 1
	var rec func(k int)
	rec = func(k int) {
		if k > n {
			if f := NewPoly(a...); InDisc(f, b) {
				out = append(out, f)
			}
			return
		}
		m := CoeffBound(n, k, b)
		for v := -m; v <= m; v++ {
			a[n-k] = v
			rec(k + 1)
		}
	}
	rec(1)
	return out
}

// Bounded returns, for d = 1, ..., n, the minimal polynomials of the algebraic
// integers of degree d with all conjugates in the disc |z| <= b, for a rational
// b >= 0. The list for d is at index d.
func Bounded(n int, b *big.Rat) [][]Poly {
	monic := make([][]Poly, n+1)
	irred := make([][]Poly, n+1)
	for d := 1; d <= n; d++ {
		monic[d] = all(d, b)
		reducible := map[string]bool{}
		for e := 1; 2*e <= d; e++ {
			for _, g := range monic[e] {
				for _, h := range monic[d-e] {
					reducible[g.Mul(h).String()] = true
				}
			}
		}
		for _, f := range monic[d] {
			if !reducible[f.String()] {
				irred[d] = append(irred[d], f)
			}
		}
	}
	return irred
}

// String returns the coefficients of p, the constant term first.
func (p Poly) String() string {
	s := "["
	for i, c := range p {
		if i > 0 {
			s += " "
		}
		s += c.RatString()
	}
	return s + "]"
}

// CubesLess26 returns the pairs (x, y) with y >= 0, y^2 = x^3 - 26 and
// 3 <= x <= limit.
func CubesLess26(limit int64) [][2]int64 {
	var out [][2]int64
	for x := int64(3); x <= limit; x++ {
		n := big.NewInt(x)
		n.Mul(n, big.NewInt(x*x)).Sub(n, big.NewInt(26))
		if y := new(big.Int).Sqrt(n); new(big.Int).Mul(y, y).Cmp(n) == 0 {
			out = append(out, [2]int64{x, y.Int64()})
		}
	}
	return out
}
