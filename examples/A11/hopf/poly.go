package hopf

import (
	"sort"
	"strings"
)

// Term is c x^e, with the exponent vector e.
type Term[E any] struct {
	Exp  []int
	Coef E
}

// Poly is a polynomial as a list of terms with nonzero coefficients, the largest monomial first in the graded reverse
// lexicographic order. The functions of this package never change the terms of a polynomial in place.
type Poly[E any] []Term[E]

// Ring is the polynomial ring in the variables x_0, ..., x_(N-1) over the field F.
type Ring[E any] struct {
	F Field[E]
	N int
}

// cmpMono compares two monomials in the graded reverse lexicographic order: first the total degree, and for equal
// degrees the monomial with the smaller exponent at the last place where they differ is the larger one.
func cmpMono(a, b []int) int {
	da, db := 0, 0
	for i := range a {
		da += a[i]
		db += b[i]
	}
	if da != db {
		if da > db {
			return 1
		}
		return -1
	}
	for i := len(a) - 1; i >= 0; i-- {
		if a[i] != b[i] {
			if a[i] < b[i] {
				return 1
			}
			return -1
		}
	}
	return 0
}

func monoKey(e []int) string {
	var b strings.Builder
	for _, x := range e {
		b.WriteRune(rune(x + 1))
	}
	return b.String()
}

func (R Ring[E]) zeroExp() []int { return make([]int, R.N) }

// Const returns the constant polynomial c.
func (R Ring[E]) Const(c E) Poly[E] {
	if R.F.IsZero(c) {
		return nil
	}
	return Poly[E]{{R.zeroExp(), c}}
}

// Var returns the variable x_i.
func (R Ring[E]) Var(i int) Poly[E] {
	e := R.zeroExp()
	e[i] = 1
	return Poly[E]{{e, R.F.One()}}
}

// Int returns the constant polynomial n.
func (R Ring[E]) Int(n int64) Poly[E] { return R.Const(R.F.Int(n)) }

// Add returns p + q, by a merge of the two sorted lists.
func (R Ring[E]) Add(p, q Poly[E]) Poly[E] {
	out := make(Poly[E], 0, len(p)+len(q))
	i, j := 0, 0
	for i < len(p) && j < len(q) {
		switch cmpMono(p[i].Exp, q[j].Exp) {
		case 1:
			out = append(out, p[i])
			i++
		case -1:
			out = append(out, q[j])
			j++
		default:
			c := R.F.Add(p[i].Coef, q[j].Coef)
			if !R.F.IsZero(c) {
				out = append(out, Term[E]{p[i].Exp, c})
			}
			i++
			j++
		}
	}
	out = append(out, p[i:]...)
	return append(out, q[j:]...)
}

// Scale returns c p.
func (R Ring[E]) Scale(p Poly[E], c E) Poly[E] {
	if R.F.IsZero(c) {
		return nil
	}
	out := make(Poly[E], len(p))
	for i, t := range p {
		out[i] = Term[E]{t.Exp, R.F.Mul(c, t.Coef)}
	}
	return out
}

// Neg returns -p.
func (R Ring[E]) Neg(p Poly[E]) Poly[E] { return R.Scale(p, R.F.Neg(R.F.One())) }

// Sub returns p - q.
func (R Ring[E]) Sub(p, q Poly[E]) Poly[E] { return R.Add(p, R.Neg(q)) }

// MulTerm returns c x^e p. Multiplication by a monomial keeps the order of the terms.
func (R Ring[E]) MulTerm(p Poly[E], c E, e []int) Poly[E] {
	if R.F.IsZero(c) {
		return nil
	}
	out := make(Poly[E], len(p))
	for i, t := range p {
		x := make([]int, R.N)
		for k := range x {
			x[k] = t.Exp[k] + e[k]
		}
		out[i] = Term[E]{x, R.F.Mul(c, t.Coef)}
	}
	return out
}

// fromMap turns collected terms into a sorted polynomial.
func (R Ring[E]) fromMap(m map[string]*Term[E]) Poly[E] {
	out := make(Poly[E], 0, len(m))
	for _, t := range m {
		if !R.F.IsZero(t.Coef) {
			out = append(out, *t)
		}
	}
	sort.Slice(out, func(i, j int) bool { return cmpMono(out[i].Exp, out[j].Exp) > 0 })
	return out
}

// Mul returns p q.
func (R Ring[E]) Mul(p, q Poly[E]) Poly[E] {
	m := make(map[string]*Term[E])
	for _, s := range p {
		for _, t := range q {
			x := make([]int, R.N)
			for k := range x {
				x[k] = s.Exp[k] + t.Exp[k]
			}
			c := R.F.Mul(s.Coef, t.Coef)
			key := monoKey(x)
			if u, ok := m[key]; ok {
				u.Coef = R.F.Add(u.Coef, c)
			} else {
				m[key] = &Term[E]{x, c}
			}
		}
	}
	return R.fromMap(m)
}

// Pow returns p^n for n >= 0.
func (R Ring[E]) Pow(p Poly[E], n int) Poly[E] {
	r := R.Const(R.F.One())
	for n > 0 {
		if n&1 == 1 {
			r = R.Mul(r, p)
		}
		p = R.Mul(p, p)
		n >>= 1
	}
	return r
}

// Eval returns the value of p at the point x.
func (R Ring[E]) Eval(p Poly[E], x []E) E {
	s := R.F.Zero()
	for _, t := range p {
		v := t.Coef
		for k, e := range t.Exp {
			for ; e > 0; e-- {
				v = R.F.Mul(v, x[k])
			}
		}
		s = R.F.Add(s, v)
	}
	return s
}

// Diff returns the partial derivative of p with respect to x_i.
func (R Ring[E]) Diff(p Poly[E], i int) Poly[E] {
	m := make(map[string]*Term[E])
	for _, t := range p {
		if t.Exp[i] == 0 {
			continue
		}
		x := append([]int(nil), t.Exp...)
		x[i]--
		m[monoKey(x)] = &Term[E]{x, R.F.Mul(R.F.Int(int64(t.Exp[i])), t.Coef)}
	}
	return R.fromMap(m)
}

// Compose substitutes the polynomial img[k] of the ring S for the variable x_k of p.
func (R Ring[E]) Compose(p Poly[E], img []Poly[E], S Ring[E]) Poly[E] {
	powers := make([][]Poly[E], R.N)
	pw := func(k, e int) Poly[E] {
		for len(powers[k]) <= e {
			if len(powers[k]) == 0 {
				powers[k] = append(powers[k], S.Const(S.F.One()))
			} else {
				powers[k] = append(powers[k], S.Mul(powers[k][len(powers[k])-1], img[k]))
			}
		}
		return powers[k][e]
	}
	var out Poly[E]
	for _, t := range p {
		v := S.Const(t.Coef)
		for k, e := range t.Exp {
			if e > 0 {
				v = S.Mul(v, pw(k, e))
			}
		}
		out = S.Add(out, v)
	}
	return out
}

// Shift returns p as a polynomial of the ring S, with x_k of R sent to x_(k+off) of S.
func (R Ring[E]) Shift(p Poly[E], off int, S Ring[E]) Poly[E] {
	out := make(Poly[E], len(p))
	for i, t := range p {
		x := make([]int, S.N)
		copy(x[off:], t.Exp)
		out[i] = Term[E]{x, t.Coef}
	}
	return out
}
