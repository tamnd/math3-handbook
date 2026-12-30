package hyperbolic

import (
	"fmt"
	"math/big"
	"strings"
)

// Poly is a polynomial in one variable t with rational coefficients. Poly[i]
// is the coefficient of t^i. The zero polynomial has length 0.
type Poly []*big.Rat

func rat(n int64) *big.Rat { return big.NewRat(n, 1) }

// NewPoly makes a polynomial from integer coefficients, constant term first.
func NewPoly(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, v := range c {
		p[i] = rat(v)
	}
	return p.trim()
}

// trim removes the zero leading coefficients.
func (p Poly) trim() Poly {
	n := len(p)
	for n > 0 && p[n-1].Sign() == 0 {
		n--
	}
	return p[:n]
}

// Deg returns the degree of p, and -1 for the zero polynomial.
func (p Poly) Deg() int { return len(p.trim()) - 1 }

func (p Poly) lead() *big.Rat {
	q := p.trim()
	return q[len(q)-1]
}

// String writes p as in 3t^2 - 12t + 11.
func (p Poly) String() string {
	p = p.trim()
	if len(p) == 0 {
		return "0"
	}
	var b strings.Builder
	for i := len(p) - 1; i >= 0; i-- {
		c := p[i]
		if c.Sign() == 0 {
			continue
		}
		switch {
		case b.Len() == 0 && c.Sign() < 0:
			b.WriteString("-")
		case b.Len() > 0 && c.Sign() < 0:
			b.WriteString(" - ")
		case b.Len() > 0:
			b.WriteString(" + ")
		}
		a := new(big.Rat).Abs(c)
		if i == 0 || a.Cmp(rat(1)) != 0 {
			b.WriteString(a.RatString())
		}
		switch {
		case i == 1:
			b.WriteString("t")
		case i > 1:
			fmt.Fprintf(&b, "t^%d", i)
		}
	}
	return b.String()
}

// Add returns p + q.
func Add(p, q Poly) Poly {
	r := make(Poly, max(len(p), len(q)))
	for i := range r {
		r[i] = new(big.Rat)
		if i < len(p) {
			r[i].Add(r[i], p[i])
		}
		if i < len(q) {
			r[i].Add(r[i], q[i])
		}
	}
	return r.trim()
}

// Scale returns c p.
func Scale(c *big.Rat, p Poly) Poly {
	r := make(Poly, len(p))
	for i := range p {
		r[i] = new(big.Rat).Mul(c, p[i])
	}
	return r.trim()
}

// Mul returns p q.
func Mul(p, q Poly) Poly {
	p, q = p.trim(), q.trim()
	if len(p) == 0 || len(q) == 0 {
		return Poly{}
	}
	r := make(Poly, len(p)+len(q)-1)
	for i := range r {
		r[i] = new(big.Rat)
	}
	t := new(big.Rat)
	for i := range p {
		for j := range q {
			r[i+j].Add(r[i+j], t.Mul(p[i], q[j]))
		}
	}
	return r.trim()
}

// Derivative returns p'.
func (p Poly) Derivative() Poly {
	p = p.trim()
	if len(p) <= 1 {
		return Poly{}
	}
	r := make(Poly, len(p)-1)
	for i := range r {
		r[i] = new(big.Rat).Mul(rat(int64(i+1)), p[i+1])
	}
	return r
}

// Eval returns p(t), by the rule of Horner.
func (p Poly) Eval(t *big.Rat) *big.Rat {
	s := new(big.Rat)
	for i := len(p) - 1; i >= 0; i-- {
		s.Mul(s, t)
		s.Add(s, p[i])
	}
	return s
}

// DivMod returns the quotient and the remainder of p divided by q. The
// polynomial q must not be zero.
func DivMod(p, q Poly) (Poly, Poly) {
	q = q.trim()
	if len(q) == 0 {
		panic("hyperbolic: division by the zero polynomial")
	}
	r := make(Poly, len(p))
	for i := range p {
		r[i] = new(big.Rat).Set(p[i])
	}
	r = r.trim()
	dq := len(q) - 1
	if len(r)-1 < dq {
		return Poly{}, r
	}
	quo := make(Poly, len(r)-dq)
	for i := range quo {
		quo[i] = new(big.Rat)
	}
	inv := new(big.Rat).Inv(q[dq])
	t := new(big.Rat)
	for len(r)-1 >= dq {
		k := len(r) - 1 - dq
		c := new(big.Rat).Mul(r[len(r)-1], inv)
		quo[k] = c
		for j := 0; j <= dq; j++ {
			r[k+j].Sub(r[k+j], t.Mul(c, q[j]))
		}
		r = r.trim()
	}
	return quo.trim(), r
}

func (p Poly) monic() Poly {
	p = p.trim()
	if len(p) == 0 {
		return p
	}
	return Scale(new(big.Rat).Inv(p.lead()), p)
}

// GCD returns the monic greatest common divisor of p and q, by the algorithm
// of Euclid.
func GCD(p, q Poly) Poly {
	p, q = p.trim(), q.trim()
	for len(q) > 0 {
		_, r := DivMod(p, q)
		p, q = q, r
	}
	return p.monic()
}

// Factor is one part of a square-free decomposition: the square-free
// polynomial Part divides p exactly Mult times.
type Factor struct {
	Part Poly
	Mult int
}

// SquareFree returns the square-free decomposition of Yun of p != 0: p is a
// constant times the product of Part^Mult over the factors, the parts are
// monic, square-free and pairwise coprime, and parts equal to 1 are left out.
// The real roots of a part are the real roots of p of multiplicity Mult.
func SquareFree(p Poly) []Factor {
	p = p.trim()
	if len(p) == 0 {
		panic("hyperbolic: square-free decomposition of the zero polynomial")
	}
	var out []Factor
	if p.Deg() == 0 {
		return out
	}
	dp := p.Derivative()
	a := GCD(p, dp)
	b, _ := DivMod(p, a)
	c, _ := DivMod(dp, a)
	d := Add(c, Scale(rat(-1), b.Derivative()))
	for i := 1; b.Deg() > 0; i++ {
		a = GCD(b, d)
		if a.Deg() > 0 {
			out = append(out, Factor{a, i})
		}
		b, _ = DivMod(b, a)
		c, _ = DivMod(d, a)
		d = Add(c, Scale(rat(-1), b.Derivative()))
	}
	return out
}

// Sturm returns the Sturm sequence of p: f_0 = p, f_1 = p' and
// f_{i+1} = -(the remainder of f_{i-1} divided by f_i), up to the last term
// that is not zero.
func Sturm(p Poly) []Poly {
	p = p.trim()
	seq := []Poly{p}
	if len(p) == 0 {
		return seq
	}
	for q := p.Derivative(); len(q) > 0; {
		seq = append(seq, q)
		_, r := DivMod(seq[len(seq)-2], q)
		q = Scale(rat(-1), r)
	}
	return seq
}

func changes(signs []int) int {
	n, last := 0, 0
	for _, s := range signs {
		if s == 0 {
			continue
		}
		if last != 0 && s != last {
			n++
		}
		last = s
	}
	return n
}

// varInf counts the changes of sign of the sequence at +infinity (side = 1)
// or at -infinity (side = -1).
func varInf(seq []Poly, side int) int {
	s := make([]int, len(seq))
	for i, f := range seq {
		s[i] = f.lead().Sign()
		if side < 0 && f.Deg()%2 == 1 {
			s[i] = -s[i]
		}
	}
	return changes(s)
}

// varAt counts the changes of sign of the sequence at t.
func varAt(seq []Poly, t *big.Rat) int {
	s := make([]int, len(seq))
	for i, f := range seq {
		s[i] = f.Eval(t).Sign()
	}
	return changes(s)
}

// CountDistinct returns the number of distinct real roots of p != 0, by the
// theorem of Sturm: V(-infinity) - V(+infinity).
func CountDistinct(p Poly) int {
	seq := Sturm(p)
	return varInf(seq, -1) - varInf(seq, 1)
}

// CountReal returns the number of real roots of p != 0, each counted with its
// multiplicity. It applies CountDistinct to the parts of SquareFree(p).
func CountReal(p Poly) int {
	n := 0
	for _, f := range SquareFree(p) {
		n += f.Mult * CountDistinct(f.Part)
	}
	return n
}

// cauchy returns 1 + max |a_i / a_n|; every complex root has smaller modulus.
func cauchy(p Poly) *big.Rat {
	p = p.trim()
	m := new(big.Rat)
	t := new(big.Rat)
	for _, c := range p[:len(p)-1] {
		t.Quo(c, p[len(p)-1])
		t.Abs(t)
		if t.Cmp(m) > 0 {
			m.Set(t)
		}
	}
	return m.Add(m, rat(1))
}

// split returns a point of (a, b) that is not a root of p: the midpoint, or
// else a + (b - a)/q for q = 3, 4, ... (p has only finitely many roots).
func split(p Poly, a, b *big.Rat) *big.Rat {
	w := new(big.Rat).Sub(b, a)
	for q := int64(2); ; q++ {
		c := new(big.Rat).Mul(w, big.NewRat(1, q))
		c.Add(c, a)
		if p.Eval(c).Sign() != 0 {
			return c
		}
	}
}

// RealRoots returns the real roots of a square-free polynomial p, in
// increasing order, each to within tol > 0. It isolates the roots by
// bisection, with the Sturm count V(a) - V(b) of the roots in (a, b].
func RealRoots(p Poly, tol *big.Rat) []float64 {
	p = p.trim()
	if p.Deg() < 1 {
		return nil
	}
	seq := Sturm(p)
	var out []float64
	var isolate func(a, b *big.Rat, n int)
	isolate = func(a, b *big.Rat, n int) {
		if n == 0 {
			return
		}
		if n == 1 && new(big.Rat).Sub(b, a).Cmp(tol) < 0 {
			mid := new(big.Rat).Add(a, b)
			f, _ := mid.Quo(mid, rat(2)).Float64()
			out = append(out, f)
			return
		}
		c := split(p, a, b)
		k := varAt(seq, a) - varAt(seq, c)
		isolate(a, c, k)
		isolate(c, b, n-k)
	}
	m := cauchy(p)
	lo := new(big.Rat).Neg(m)
	isolate(lo, m, varAt(seq, lo)-varAt(seq, m))
	return out
}
