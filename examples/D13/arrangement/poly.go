package arrangement

import (
	"fmt"
	"strings"
)

// Poly is a polynomial in t with integer coefficients; p[i] is the coefficient of t^i.
type Poly []int64

// trim removes the zero coefficients at the top.
func (p Poly) trim() Poly {
	for len(p) > 0 && p[len(p)-1] == 0 {
		p = p[:len(p)-1]
	}
	return p
}

// Sub returns p - q.
func (p Poly) Sub(q Poly) Poly {
	r := make(Poly, max(len(p), len(q)))
	copy(r, p)
	for i, v := range q {
		r[i] -= v
	}
	return r.trim()
}

// Mul returns p q.
func (p Poly) Mul(q Poly) Poly {
	if len(p) == 0 || len(q) == 0 {
		return nil
	}
	r := make(Poly, len(p)+len(q)-1)
	for i, u := range p {
		for j, v := range q {
			r[i+j] += u * v
		}
	}
	return r.trim()
}

// Shift returns t^k p.
func (p Poly) Shift(k int) Poly {
	if len(p) == 0 {
		return nil
	}
	return append(make(Poly, k), p...)
}

// Eval returns p(t).
func (p Poly) Eval(t int64) int64 {
	var s int64
	for i := len(p) - 1; i >= 0; i-- {
		s = s*t + p[i]
	}
	return s
}

// Equal reports whether p = q.
func (p Poly) Equal(q Poly) bool {
	p, q = p.trim(), q.trim()
	if len(p) != len(q) {
		return false
	}
	for i := range p {
		if p[i] != q[i] {
			return false
		}
	}
	return true
}

// Roots returns the product of the factors t - r for r in rs.
func Roots(rs ...int64) Poly {
	p := Poly{1}
	for _, r := range rs {
		p = p.Mul(Poly{-r, 1})
	}
	return p
}

// T returns t^k.
func T(k int) Poly { return Poly{1}.Shift(k) }

// String writes the polynomial with the highest power first, as t^3 - 4t^2 + 6t - 3.
func (p Poly) String() string {
	p = p.trim()
	if len(p) == 0 {
		return "0"
	}
	var sb strings.Builder
	for i := len(p) - 1; i >= 0; i-- {
		c := p[i]
		if c == 0 {
			continue
		}
		if sb.Len() > 0 {
			if c < 0 {
				sb.WriteString(" - ")
				c = -c
			} else {
				sb.WriteString(" + ")
			}
		} else if c < 0 {
			sb.WriteString("-")
			c = -c
		}
		if c != 1 || i == 0 {
			fmt.Fprintf(&sb, "%d", c)
		}
		switch {
		case i == 1:
			sb.WriteString("t")
		case i > 1:
			fmt.Fprintf(&sb, "t^%d", i)
		}
	}
	return sb.String()
}
