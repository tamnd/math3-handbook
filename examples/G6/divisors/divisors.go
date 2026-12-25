// Package divisors computes divisors and spaces L(D), the algorithms of G6
// Chapter 5. Basis gives a basis of L(n oo) on a surface y^2 = h(x) with
// deg h = 2g + 1 (alg:divl-basis). Rational gives the divisor of a rational
// function on the sphere, and Hyperelliptic that of a function a(x) + b(x) y
// on y^2 = h(x) (alg:divl-divisor). The multiplicities are exact, and only the
// roots are computed in floating point.
package divisors

import (
	"errors"
	"math"
	"math/big"
	"math/cmplx"
)

// region basis

// Monomial is the function x^I y^J on a surface y^2 = h(x).
type Monomial struct{ I, J int }

// Pole returns the order of the pole of m at oo when deg h = 2g + 1.
func (m Monomial) Pole(g int) int { return 2*m.I + (2*g+1)*m.J }

// Basis returns the functions x^i y^j that form a basis of L(n oo) on
// y^2 = h(x) with deg h = 2g + 1, by increasing order of the pole.
func Basis(g, n int) []Monomial {
	var b []Monomial
	for m := 0; m <= n; m++ {
		if m%2 == 0 {
			b = append(b, Monomial{m / 2, 0})
		} else if m >= 2*g+1 {
			b = append(b, Monomial{(m - 2*g - 1) / 2, 1})
		}
	}
	return b
}

// endregion

// Poly is a polynomial with rational coefficients, the constant term first.
// The last coefficient is not zero, and the zero polynomial is empty.
type Poly []*big.Rat

// NewPoly returns the polynomial with the given integer coefficients, the
// constant term first.
func NewPoly(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, v := range c {
		p[i] = new(big.Rat).SetInt64(v)
	}
	return p.trim()
}

func (p Poly) trim() Poly {
	for len(p) > 0 && p[len(p)-1].Sign() == 0 {
		p = p[:len(p)-1]
	}
	return p
}

// Deg returns the degree of p, and -1 for the zero polynomial.
func (p Poly) Deg() int { return len(p) - 1 }

func (p Poly) sub(q Poly) Poly {
	r := make(Poly, max(len(p), len(q)))
	for i := range r {
		r[i] = new(big.Rat)
		if i < len(p) {
			r[i].Add(r[i], p[i])
		}
		if i < len(q) {
			r[i].Sub(r[i], q[i])
		}
	}
	return r.trim()
}

func (p Poly) mul(q Poly) Poly {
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
	return r.trim()
}

// divmod returns the quotient and the remainder of p by q != 0.
func (p Poly) divmod(q Poly) (quo, rem Poly) {
	rem = p.sub(nil)
	quo = make(Poly, max(0, len(p)-len(q)+1))
	for i := range quo {
		quo[i] = new(big.Rat)
	}
	for len(rem) >= len(q) {
		k := len(rem) - len(q)
		c := new(big.Rat).Quo(rem[len(rem)-1], q[len(q)-1])
		quo[k] = c
		shift := make(Poly, k+1)
		for i := range shift {
			shift[i] = new(big.Rat)
		}
		shift[k] = c
		rem = rem.sub(shift.mul(q))
	}
	return quo.trim(), rem
}

// gcd returns the monic greatest common divisor of p and q, not both zero.
func gcd(p, q Poly) Poly {
	for len(q) > 0 {
		_, r := p.divmod(q)
		p, q = q, r
	}
	lead := Poly{new(big.Rat).Inv(p[len(p)-1])}
	return p.mul(lead)
}

func (p Poly) diff() Poly {
	if len(p) < 2 {
		return nil
	}
	r := make(Poly, len(p)-1)
	for i := range r {
		r[i] = new(big.Rat).Mul(p[i+1], new(big.Rat).SetInt64(int64(i+1)))
	}
	return r.trim()
}

// at returns the value of p at z.
func (p Poly) at(z complex128) complex128 {
	var s complex128
	for i := len(p) - 1; i >= 0; i-- {
		c, _ := p[i].Float64()
		s = s*z + complex(c, 0)
	}
	return s
}

// Squarefree returns polynomials s[1], s[2], ... without multiple roots, such
// that the roots of s[k] are the roots of p != 0 of multiplicity k. The entry
// s[0] is not used.
func Squarefree(p Poly) []Poly {
	s := []Poly{nil}
	c := gcd(p, p.diff())
	w, _ := p.divmod(c)
	for w.Deg() > 0 {
		y := gcd(w, c)
		z, _ := w.divmod(y)
		s = append(s, z)
		w = y
		c, _ = c.divmod(y)
	}
	return s
}

// roots returns the roots of p, which has no multiple root, by the method of
// Weierstrass and Durand-Kerner followed by Newton steps.
func roots(p Poly) []complex128 {
	n := p.Deg()
	if n < 1 {
		return nil
	}
	lead, _ := p[n].Float64()
	radius := 0.0
	for _, c := range p[:n] {
		v, _ := c.Float64()
		radius = math.Max(radius, math.Abs(v/lead))
	}
	z := make([]complex128, n)
	for k := range z {
		z[k] = cmplx.Rect(1+radius/2, 2*math.Pi*float64(k)/float64(n)+0.4)
	}
	for it := 0; it < 2000; it++ {
		move := 0.0
		for k := range z {
			d := complex(lead, 0)
			for j := range z {
				if j != k {
					d *= z[k] - z[j]
				}
			}
			step := p.at(z[k]) / d
			z[k] -= step
			move = math.Max(move, cmplx.Abs(step))
		}
		if move < 1e-14 {
			break
		}
	}
	dp := p.diff()
	for k := range z {
		for i := 0; i < 3; i++ {
			z[k] -= p.at(z[k]) / dp.at(z[k])
		}
	}
	return z
}

// Point is a point (X, Y) of a surface y^2 = h(x), or the point X of the
// sphere with Y = 0, or the point oo if Inf is set.
type Point struct {
	X, Y complex128
	Inf  bool
}

// Term is a point with its coefficient in a divisor.
type Term struct {
	P Point
	N int
}

// Divisor is a list of different points with coefficients that are not 0.
type Divisor []Term

// Degree returns the sum of the coefficients.
func (d Divisor) Degree() int {
	s := 0
	for _, t := range d {
		s += t.N
	}
	return s
}

// add adds n p to d, where points closer than 1e-7 count as equal.
func (d Divisor) add(p Point, n int) Divisor {
	for i, t := range d {
		if t.P.Inf == p.Inf && cmplx.Abs(t.P.X-p.X) < 1e-7 && cmplx.Abs(t.P.Y-p.Y) < 1e-7 {
			d[i].N += n
			if d[i].N == 0 {
				d = append(d[:i], d[i+1:]...)
			}
			return d
		}
	}
	if n == 0 {
		return d
	}
	return append(d, Term{p, n})
}

// ErrZero reports a function that is 0 or not defined.
var ErrZero = errors.New("divisors: zero polynomial")

// Rational returns the divisor of p/q on the sphere.
func Rational(p, q Poly) (Divisor, error) {
	if len(p) == 0 || len(q) == 0 {
		return nil, ErrZero
	}
	c := gcd(p, q)
	p, _ = p.divmod(c)
	q, _ = q.divmod(c)
	var d Divisor
	for i, f := range []Poly{p, q} {
		for k, s := range Squarefree(f) {
			for _, r := range roots(s) {
				d = d.add(Point{X: r}, (1-2*i)*k) // the poles count negative
			}
		}
	}
	return d.add(Point{Inf: true}, q.Deg()-p.Deg()), nil
}

// Hyperelliptic returns the divisor of a(x) + b(x) y on the surface
// y^2 = h(x), where h has odd degree and no multiple root.
func Hyperelliptic(a, b, h Poly) (Divisor, error) {
	if len(a) == 0 && len(b) == 0 {
		return nil, ErrZero
	}
	if h.Deg() < 1 || h.Deg()%2 == 0 || gcd(h, h.diff()).Deg() > 0 {
		return nil, errors.New("divisors: h needs odd degree and distinct roots")
	}
	g := gcd(a, b)
	a1, _ := a.divmod(g)
	b1, _ := b.divmod(g)
	var d Divisor
	for m, s := range Squarefree(g) {
		if len(s) == 0 {
			continue
		}
		over := gcd(s, h) // the common roots, where the two points agree
		rest, _ := s.divmod(over)
		for _, r := range roots(over) {
			d = d.add(Point{X: r}, 2*m)
		}
		for _, r := range roots(rest) {
			y := cmplx.Sqrt(h.at(r))
			d = d.add(Point{X: r, Y: y}, m)
			d = d.add(Point{X: r, Y: -y}, m)
		}
	}
	for k, s := range Squarefree(a1.mul(a1).sub(b1.mul(b1).mul(h))) {
		for _, r := range roots(s) {
			d = d.add(Point{X: r, Y: -a1.at(r) / b1.at(r)}, k)
		}
	}
	pole := 0
	if len(a) > 0 {
		pole = 2 * a.Deg()
	}
	if len(b) > 0 {
		pole = max(pole, 2*b.Deg()+h.Deg())
	}
	return d.add(Point{Inf: true}, -pole), nil
}
