// Package acf eliminates one quantifier in the theory of algebraically
// closed fields, as in Chapter 5 of F8. The polynomials have integer
// coefficients, so one output serves every characteristic.
package acf

import (
	"math/big"
	"sort"
	"strconv"
	"strings"
)

// term is c times the product of the y_i to the powers e[i].
type term struct {
	e []int
	c *big.Int
}

// Poly is a polynomial in the parameters y0, y1, ... with integer
// coefficients. The zero value is not ready for use; build polynomials with
// Int, Y and the arithmetic methods.
type Poly struct {
	t map[string]term
}

func trim(e []int) []int {
	n := len(e)
	for n > 0 && e[n-1] == 0 {
		n--
	}
	return append([]int(nil), e[:n]...)
}

func key(e []int) string {
	parts := make([]string, len(e))
	for i, k := range e {
		parts[i] = strconv.Itoa(k)
	}
	return strings.Join(parts, ",")
}

func newPoly() Poly { return Poly{t: map[string]term{}} }

// addTerm adds c y^e to p in place. The stored integers are never changed
// later, so two polynomials can share them.
func (p Poly) addTerm(e []int, c *big.Int) {
	if c.Sign() == 0 {
		return
	}
	e = trim(e)
	k := key(e)
	if old, ok := p.t[k]; ok {
		s := new(big.Int).Add(old.c, c)
		if s.Sign() == 0 {
			delete(p.t, k)
		} else {
			p.t[k] = term{old.e, s}
		}
		return
	}
	p.t[k] = term{e, new(big.Int).Set(c)}
}

func (p Poly) clone() Poly {
	r := newPoly()
	for k, v := range p.t {
		r.t[k] = v
	}
	return r
}

// Int returns the constant polynomial k.
func Int(k int64) Poly {
	p := newPoly()
	p.addTerm(nil, big.NewInt(k))
	return p
}

// Y returns the parameter y_i.
func Y(i int) Poly {
	e := make([]int, i+1)
	e[i] = 1
	p := newPoly()
	p.addTerm(e, big.NewInt(1))
	return p
}

// IsZero reports whether p is the zero polynomial.
func (p Poly) IsZero() bool { return len(p.t) == 0 }

// Const returns the value of p if p is a constant.
func (p Poly) Const() (*big.Int, bool) {
	if p.IsZero() {
		return new(big.Int), true
	}
	if v, ok := p.t[""]; ok && len(p.t) == 1 {
		return v.c, true
	}
	return nil, false
}

// Add returns p + q.
func (p Poly) Add(q Poly) Poly {
	r := p.clone()
	for _, v := range q.t {
		r.addTerm(v.e, v.c)
	}
	return r
}

// Neg returns -p.
func (p Poly) Neg() Poly {
	r := newPoly()
	for _, v := range p.t {
		r.addTerm(v.e, new(big.Int).Neg(v.c))
	}
	return r
}

// Sub returns p - q.
func (p Poly) Sub(q Poly) Poly { return p.Add(q.Neg()) }

// Mul returns p q.
func (p Poly) Mul(q Poly) Poly {
	r := newPoly()
	for _, u := range p.t {
		for _, v := range q.t {
			n := max(len(u.e), len(v.e))
			e := make([]int, n)
			for i := range e {
				if i < len(u.e) {
					e[i] += u.e[i]
				}
				if i < len(v.e) {
					e[i] += v.e[i]
				}
			}
			r.addTerm(e, new(big.Int).Mul(u.c, v.c))
		}
	}
	return r
}

// Eval returns the value of p at y = b. It panics if p has a parameter
// y_i with i >= len(b).
func (p Poly) Eval(b []*big.Int) *big.Int {
	s := new(big.Int)
	for _, v := range p.t {
		m := new(big.Int).Set(v.c)
		for i, k := range v.e {
			if k > 0 {
				m.Mul(m, new(big.Int).Exp(b[i], big.NewInt(int64(k)), nil))
			}
		}
		s.Add(s, m)
	}
	return s
}

// String writes p with the parameters y0, y1, ... in a fixed order.
func (p Poly) String() string {
	if p.IsZero() {
		return "0"
	}
	keys := make([]string, 0, len(p.t))
	for k := range p.t {
		keys = append(keys, k)
	}
	sort.Strings(keys)
	var sb strings.Builder
	for j, k := range keys {
		v := p.t[k]
		c := new(big.Int).Set(v.c)
		switch {
		case j == 0 && c.Sign() < 0:
			sb.WriteString("-")
			c.Neg(c)
		case j > 0 && c.Sign() < 0:
			sb.WriteString(" - ")
			c.Neg(c)
		case j > 0:
			sb.WriteString(" + ")
		}
		var fs []string
		if c.Cmp(big.NewInt(1)) != 0 || len(v.e) == 0 {
			fs = append(fs, c.String())
		}
		for i, n := range v.e {
			switch {
			case n == 1:
				fs = append(fs, "y"+strconv.Itoa(i))
			case n > 1:
				fs = append(fs, "y"+strconv.Itoa(i)+"^"+strconv.Itoa(n))
			}
		}
		sb.WriteString(strings.Join(fs, "*"))
	}
	return sb.String()
}

// UPoly is a polynomial in x with coefficients in Poly, an element of
// Z[y][x]. Entry k is the coefficient of x^k, and the last entry is not
// zero. The zero polynomial is the empty slice and has degree -1.
type UPoly []Poly

func trimU(u []Poly) UPoly {
	n := len(u)
	for n > 0 && u[n-1].IsZero() {
		n--
	}
	return UPoly(u[:n])
}

// C returns the polynomial in x that is the constant a.
func C(a Poly) UPoly { return trimU([]Poly{a}) }

// X returns the polynomial x.
func X() UPoly { return UPoly{Int(0), Int(1)} }

// NewUPoly returns the polynomial in x with the coefficients a[0], a[1], ...
func NewUPoly(a ...Poly) UPoly { return trimU(append([]Poly(nil), a...)) }

// Deg returns the degree in x.
func (u UPoly) Deg() int { return len(u) - 1 }

// IsZero reports whether u is the zero polynomial.
func (u UPoly) IsZero() bool { return len(u) == 0 }

// Lead returns the leading coefficient of a nonzero u.
func (u UPoly) Lead() Poly { return u[len(u)-1] }

func (u UPoly) coef(k int) Poly {
	if k < len(u) {
		return u[k]
	}
	return Int(0)
}

// Add returns u + v.
func (u UPoly) Add(v UPoly) UPoly {
	r := make([]Poly, max(len(u), len(v)))
	for k := range r {
		r[k] = u.coef(k).Add(v.coef(k))
	}
	return trimU(r)
}

// Sub returns u - v.
func (u UPoly) Sub(v UPoly) UPoly {
	r := make([]Poly, max(len(u), len(v)))
	for k := range r {
		r[k] = u.coef(k).Sub(v.coef(k))
	}
	return trimU(r)
}

// Scale returns a u for a in Z[y].
func (u UPoly) Scale(a Poly) UPoly {
	r := make([]Poly, len(u))
	for k := range u {
		r[k] = u[k].Mul(a)
	}
	return trimU(r)
}

// Shift returns x^n u.
func (u UPoly) Shift(n int) UPoly {
	if u.IsZero() {
		return u
	}
	r := make([]Poly, n, n+len(u))
	for k := range r {
		r[k] = Int(0)
	}
	return UPoly(append(r, u...))
}

// Mul returns u v.
func (u UPoly) Mul(v UPoly) UPoly {
	var r UPoly
	for k := range u {
		r = r.Add(v.Scale(u[k]).Shift(k))
	}
	return r
}

// Pow returns u to the power n >= 0.
func (u UPoly) Pow(n int) UPoly {
	r := C(Int(1))
	for range n {
		r = r.Mul(u)
	}
	return r
}

// DropLead returns u minus its leading term, the polynomial p - c x^d of
// step 3.
func (u UPoly) DropLead() UPoly { return trimU(append([]Poly(nil), u[:len(u)-1]...)) }

// String writes u as a sum of terms (a)*x^k.
func (u UPoly) String() string {
	if u.IsZero() {
		return "0"
	}
	var fs []string
	for k := len(u) - 1; k >= 0; k-- {
		if u[k].IsZero() {
			continue
		}
		s := "(" + u[k].String() + ")"
		switch {
		case k == 1:
			s += "*x"
		case k > 1:
			s += "*x^" + strconv.Itoa(k)
		}
		fs = append(fs, s)
	}
	return strings.Join(fs, " + ")
}
