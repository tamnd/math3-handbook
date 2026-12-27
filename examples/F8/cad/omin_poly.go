// Package cad has the program of F8 Chapter 13: a cell decomposition of the
// plane that is compatible with the zero sets and the positive sets of
// finitely many polynomials in x and y with rational coefficients.
//
// All numbers are exact. A real algebraic number is a pair of a polynomial and
// an interval with rational ends (type Alg). The roots are counted with the
// Sturm chains of the package rcf, which belongs to Chapter 6.
package cad

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F8/rcf"
)

// A Poly2 is a polynomial in y whose coefficients are polynomials in x. The
// entry i is the coefficient of y^i. The last entry is not zero, so the zero
// polynomial is the empty slice. The functions never change a Poly2.
type Poly2 []rcf.Poly

func trim(p Poly2) Poly2 {
	n := len(p)
	for n > 0 && p[n-1].Deg() < 0 {
		n--
	}
	return p[:n]
}

// deg is the degree in y, with -1 for the zero polynomial.
func (p Poly2) deg() int { return len(p) - 1 }

func (p Poly2) lead() rcf.Poly { return p[len(p)-1] }

// at returns p(x, y) for a rational number y, a polynomial in x.
func (p Poly2) at(y *big.Rat) rcf.Poly {
	s := rcf.P()
	for i := len(p) - 1; i >= 0; i-- {
		s = s.Scale(y).Add(p[i])
	}
	return s
}

func (p Poly2) deriv() Poly2 {
	if len(p) < 2 {
		return nil
	}
	d := make(Poly2, len(p)-1)
	for i := range d {
		d[i] = p[i+1].Scale(big.NewRat(int64(i+1), 1))
	}
	return d
}

func (p Poly2) mul(q Poly2) Poly2 {
	if len(p) == 0 || len(q) == 0 {
		return nil
	}
	r := make(Poly2, len(p)+len(q)-1)
	for i := range p {
		for j := range q {
			r[i+j] = r[i+j].Add(p[i].Mul(q[j]))
		}
	}
	return r
}

// sub returns a p - b y^k q.
func sub(a rcf.Poly, p Poly2, b rcf.Poly, k int, q Poly2) Poly2 {
	r := make(Poly2, max(len(p), len(q)+k))
	for i := range r {
		r[i] = rcf.P()
		if i < len(p) {
			r[i] = a.Mul(p[i])
		}
		if i >= k && i-k < len(q) {
			r[i] = r[i].Sub(b.Mul(q[i-k]))
		}
	}
	return trim(r)
}

// gcd returns the monic greatest common divisor of two polynomials in x.
func gcd(p, q rcf.Poly) rcf.Poly {
	for q.Deg() >= 0 {
		p, q = q, p.Rem(q)
	}
	if p.Deg() < 0 {
		return p
	}
	return p.Scale(new(big.Rat).Inv(p.Lead()))
}

func quo(p, q rcf.Poly) rcf.Poly {
	s, r := p.DivMod(q)
	if r.Deg() >= 0 {
		panic("cad: the division is not exact")
	}
	return s
}

// squarefree returns the product of the different irreducible factors of p.
func squarefree(p rcf.Poly) rcf.Poly {
	if p.Deg() < 1 {
		return rcf.P(1)
	}
	return quo(p, gcd(p, p.Deriv()))
}

// content returns the gcd of the coefficients of p, a monic polynomial in x.
func (p Poly2) content() rcf.Poly {
	c := rcf.P()
	for _, a := range p {
		c = gcd(c, a)
	}
	return c
}

// primitive returns p divided by its content.
func (p Poly2) primitive() Poly2 {
	c := p.content()
	r := make(Poly2, len(p))
	for i := range p {
		r[i] = quo(p[i], c)
	}
	return r
}

// divide returns s and r with c p = s q + r, where c is a power of the leading
// coefficient of q and the degree of r in y is smaller than the one of q.
func divide(p, q Poly2) (s, r Poly2) {
	s, r = make(Poly2, max(0, len(p)-len(q)+1)), p
	for len(r) >= len(q) {
		k, b := len(r)-len(q), r.lead()
		for i := range s {
			s[i] = s[i].Mul(q.lead())
		}
		s[k] = s[k].Add(b)
		r = sub(q.lead(), r, b, k, q)
	}
	return trim(s), r
}

// gcd2 returns the primitive gcd of two primitive polynomials.
func gcd2(p, q Poly2) Poly2 {
	for len(q) > 0 {
		_, r := divide(p, q)
		p, q = q, r.primitive()
	}
	return p
}

func quo2(p, q Poly2) Poly2 {
	s, r := divide(p, q)
	if len(r) > 0 {
		panic("cad: the division is not exact")
	}
	return s.primitive()
}

// Resultant returns the resultant of p and q with respect to y, the
// determinant of the matrix of Sylvester. Both degrees in y are at least 1.
func Resultant(p, q Poly2) rcf.Poly {
	m, n := p.deg(), q.deg()
	a := make([][]rcf.Poly, m+n)
	for i := range a {
		a[i] = make([]rcf.Poly, m+n)
		for j := range a[i] {
			a[i][j] = rcf.P()
			if i < n && 0 <= j-i && j-i <= m {
				a[i][j] = p[m-(j-i)]
			}
			if k := j - (i - n); i >= n && 0 <= k && k <= n {
				a[i][j] = q[n-k]
			}
		}
	}
	return det(a)
}

// det computes a determinant by the elimination of Bareiss, in which each
// division is exact.
func det(a [][]rcf.Poly) rcf.Poly {
	n, prev, sign := len(a), rcf.P(1), int64(1)
	for k := 0; k < n-1; k++ {
		r := k
		for r < n && a[r][k].Deg() < 0 {
			r++
		}
		if r == n {
			return rcf.P()
		}
		if r != k {
			a[r], a[k], sign = a[k], a[r], -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				t := a[i][j].Mul(a[k][k]).Sub(a[i][k].Mul(a[k][j]))
				a[i][j] = quo(t, prev)
			}
		}
		prev = a[k][k]
	}
	return a[n-1][n-1].Scale(big.NewRat(sign, 1))
}
