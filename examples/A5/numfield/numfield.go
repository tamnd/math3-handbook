// Package numfield computes with exact rationals in finite extensions of the
// rational numbers, as in Chapter 1 of A5. A simple field Q[x]/(m) is the
// case of one generator. An algebra with several generators, as
// Q[x, y]/(x^2 - 2, y^3 - 3), holds sums such as sqrt(2) + cbrt(3), and it
// is a field when the degrees of its generators multiply to its degree.
// The package gives the field operations, inverses by the extended
// Euclidean algorithm, the matrix of multiplication by an element, the norm
// and the trace, and the minimal polynomial of an element by the first
// linear dependence among its powers. Later chapters of A5 import it.
package numfield

import (
	"errors"
	"fmt"
	"math/big"
	"strings"

	"github.com/tamnd/math3-handbook/examples/A2/poly"
)

// Algebra is Q[x_1, ..., x_k]/(m_1(x_1), ..., m_k(x_k)) for monic
// polynomials m_i of degree d_i >= 1. Its basis is the monomials
// x_1^e_1 ... x_k^e_k with 0 <= e_i < d_i, ordered with e_1 changing
// fastest, so its dimension over Q is d_1 d_2 ... d_k.
type Algebra struct {
	mods  []poly.Poly
	names []string
	deg   []int
	dim   int
	red   [][]poly.Poly // red[i][e] is x_i^e reduced modulo m_i, for e < 2 d_i - 1
}

// Elem is an element of an algebra, by its coordinates in the basis.
type Elem []*big.Rat

// New returns the algebra of the given monic polynomials, the generator of
// the i-th written names[i]. It returns an error when a polynomial is not
// monic or has degree 0.
func New(names []string, mods ...poly.Poly) (*Algebra, error) {
	if len(names) != len(mods) || len(mods) == 0 {
		return nil, errors.New("numfield: one name for each polynomial")
	}
	a := &Algebra{names: names, dim: 1}
	for _, m := range mods {
		d := m.Degree()
		if d < 1 || m.Lead().Cmp(big.NewRat(1, 1)) != 0 {
			return nil, fmt.Errorf("numfield: %v is not monic of degree at least 1", m)
		}
		a.mods = append(a.mods, m)
		a.deg = append(a.deg, d)
		a.dim *= d
		r := make([]poly.Poly, 2*d-1)
		for e := range r {
			xe := make([]*big.Rat, e+1)
			for j := range xe {
				xe[j] = new(big.Rat)
			}
			xe[e].SetInt64(1)
			_, r[e] = poly.DivMod(poly.FromRats(xe), m)
		}
		a.red = append(a.red, r)
	}
	return a, nil
}

// Simple returns the field Q[x]/(m) with the generator written name.
func Simple(name string, m poly.Poly) (*Algebra, error) {
	return New([]string{name}, m)
}

// Dim returns the dimension of the algebra over Q.
func (a *Algebra) Dim() int { return a.dim }

// exps returns the exponents of the i-th basis monomial.
func (a *Algebra) exps(i int) []int {
	e := make([]int, len(a.deg))
	for k, d := range a.deg {
		e[k] = i % d
		i /= d
	}
	return e
}

// index returns the position of the monomial with the exponents e.
func (a *Algebra) index(e []int) int {
	i, s := 0, 1
	for k, d := range a.deg {
		i += e[k] * s
		s *= d
	}
	return i
}

// Zero returns 0.
func (a *Algebra) Zero() Elem {
	z := make(Elem, a.dim)
	for i := range z {
		z[i] = new(big.Rat)
	}
	return z
}

// Rat returns the rational number p/q as an element.
func (a *Algebra) Rat(p, q int64) Elem {
	z := a.Zero()
	z[0].SetFrac64(p, q)
	return z
}

// Gen returns the i-th generator x_i.
func (a *Algebra) Gen(i int) Elem {
	z := a.Zero()
	if a.deg[i] == 1 {
		z[0].Neg(a.mods[i].Coeff(0))
		return z
	}
	e := make([]int, len(a.deg))
	e[i] = 1
	z[a.index(e)].SetInt64(1)
	return z
}

// FromPoly returns p(x_1) for a polynomial p with rational coefficients.
func (a *Algebra) FromPoly(p poly.Poly) Elem {
	z := a.Zero()
	x := a.Gen(0)
	for i := p.Degree(); i >= 0; i-- {
		z = a.Add(a.Mul(z, x), a.scalar(p.Coeff(i)))
	}
	return z
}

func (a *Algebra) scalar(c *big.Rat) Elem {
	z := a.Zero()
	z[0].Set(c)
	return z
}

// Add returns u + v.
func (a *Algebra) Add(u, v Elem) Elem {
	z := a.Zero()
	for i := range z {
		z[i].Add(u[i], v[i])
	}
	return z
}

// Sub returns u - v.
func (a *Algebra) Sub(u, v Elem) Elem {
	z := a.Zero()
	for i := range z {
		z[i].Sub(u[i], v[i])
	}
	return z
}

// Scale returns c u.
func (a *Algebra) Scale(c *big.Rat, u Elem) Elem {
	z := a.Zero()
	for i := range z {
		z[i].Mul(c, u[i])
	}
	return z
}

// Mul returns u v. The product of two basis monomials is x_k^(e_k + f_k)
// in each variable, and red reduces each power modulo m_k; the product of
// the reduced powers over k is a sum of basis monomials.
func (a *Algebra) Mul(u, v Elem) Elem {
	z := a.Zero()
	t := new(big.Rat)
	for i, ui := range u {
		if ui.Sign() == 0 {
			continue
		}
		ei := a.exps(i)
		for j, vj := range v {
			if vj.Sign() == 0 {
				continue
			}
			ej := a.exps(j)
			c := new(big.Rat).Mul(ui, vj)
			// region arith
			// the coefficients of x^(e_i + e_j), one variable at a time
			terms := map[int]*big.Rat{0: c}
			stride := 1
			for k, d := range a.deg {
				r := a.red[k][ei[k]+ej[k]]
				next := map[int]*big.Rat{}
				for pos, w := range terms {
					for s := 0; s <= r.Degree(); s++ {
						if r[s].Sign() == 0 {
							continue
						}
						q := pos + s*stride
						if next[q] == nil {
							next[q] = new(big.Rat)
						}
						next[q].Add(next[q], t.Mul(w, r[s]))
					}
				}
				terms = next
				stride *= d
			}
			// endregion
			for pos, w := range terms {
				z[pos].Add(z[pos], w)
			}
		}
	}
	return z
}

// Pow returns u^n for n >= 0.
func (a *Algebra) Pow(u Elem, n int) Elem {
	z := a.Rat(1, 1)
	for ; n > 0; n-- {
		z = a.Mul(z, u)
	}
	return z
}

// Equal reports whether u = v.
func (a *Algebra) Equal(u, v Elem) bool {
	for i := range u {
		if u[i].Cmp(v[i]) != 0 {
			return false
		}
	}
	return true
}

// IsZero reports whether u = 0.
func (a *Algebra) IsZero(u Elem) bool {
	for _, c := range u {
		if c.Sign() != 0 {
			return false
		}
	}
	return true
}

// ErrNotInvertible is returned for an element with no inverse.
var ErrNotInvertible = errors.New("numfield: the element has no inverse")

// InvEuclid returns the inverse of u in a simple field Q[x]/(m), by the
// extended Euclidean algorithm: if s m + t g = 1 for the polynomial g of u,
// then t(x) g(x) = 1 in Q[x]/(m).
func (a *Algebra) InvEuclid(u Elem) (Elem, error) {
	if len(a.mods) != 1 {
		return nil, errors.New("numfield: InvEuclid needs a simple field")
	}
	// region inverse
	g := poly.FromRats(u)
	d, _, t := poly.ExtGCD(a.mods[0], g)
	if d.Degree() != 0 {
		return nil, ErrNotInvertible
	}
	return a.FromPoly(t), nil
	// endregion
}

// Matrix returns the matrix of the linear map v -> u v on the basis: its
// column j is the coordinates of u times the j-th basis monomial.
func (a *Algebra) Matrix(u Elem) [][]*big.Rat {
	m := make([][]*big.Rat, a.dim)
	for i := range m {
		m[i] = make([]*big.Rat, a.dim)
	}
	// region matrix
	for j := 0; j < a.dim; j++ {
		b := a.Zero()
		b[j].SetInt64(1)
		c := a.Mul(u, b)
		for i := range m {
			m[i][j] = c[i]
		}
	}
	// endregion
	return m
}

// Norm returns the norm of u, the determinant of its matrix, by Gaussian
// elimination with exact rationals.
func (a *Algebra) Norm(u Elem) *big.Rat {
	m := a.Matrix(u)
	n := len(m)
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
		inv := new(big.Rat).Inv(m[c][c])
		for r := c + 1; r < n; r++ {
			f := new(big.Rat).Mul(m[r][c], inv)
			for k := c; k < n; k++ {
				m[r][k].Sub(m[r][k], new(big.Rat).Mul(f, m[c][k]))
			}
		}
	}
	return det
}

// Trace returns the trace of u, the trace of its matrix.
func (a *Algebra) Trace(u Elem) *big.Rat {
	m := a.Matrix(u)
	t := new(big.Rat)
	for i := range m {
		t.Add(t, m[i][i])
	}
	return t
}

// MinPoly returns the minimal polynomial of u over Q: the monic polynomial
// of least degree with p(u) = 0. It row reduces the powers 1, u, u^2, ...
// and stops at the first power that is a combination of the earlier ones.
// Each row keeps the combination of powers that it is, so the dependence
// gives the coefficients of p.
func (a *Algebra) MinPoly(u Elem) poly.Poly {
	type row struct {
		v     Elem      // a vector in the algebra
		comb  poly.Poly // v = comb(u)
		pivot int
	}
	var rows []row
	pw := a.Rat(1, 1)
	for k := 0; ; k++ {
		xk := make([]*big.Rat, k+1)
		for i := range xk {
			xk[i] = new(big.Rat)
		}
		xk[k].SetInt64(1)
		// region minpoly
		v, comb := pw, poly.FromRats(xk)
		for _, r := range rows {
			if c := v[r.pivot]; c.Sign() != 0 {
				f := new(big.Rat).Set(c)
				v = a.Sub(v, a.Scale(f, r.v))
				comb = poly.Sub(comb, poly.Scale(f, r.comb))
			}
		}
		p := 0
		for p < len(v) && v[p].Sign() == 0 {
			p++
		}
		if p == len(v) {
			return poly.Monic(comb)
		}
		f := new(big.Rat).Inv(v[p])
		rows = append(rows, row{a.Scale(f, v), poly.Scale(f, comb), p})
		// endregion
		pw = a.Mul(pw, u)
	}
}

// Inv returns the inverse of u in any algebra of the package, by the
// minimal polynomial: if p(u) = 0 with p(0) != 0, then
// u (p(u) - p(0))/u = -p(0), which gives u^-1 as a polynomial in u.
func (a *Algebra) Inv(u Elem) (Elem, error) {
	p := a.MinPoly(u)
	c0 := p.Coeff(0)
	if c0.Sign() == 0 {
		return nil, ErrNotInvertible
	}
	// u^-1 = -(p_1 + p_2 u + ... + p_n u^(n-1)) / p_0
	z := a.Zero()
	for i := p.Degree(); i >= 1; i-- {
		z = a.Add(a.Mul(z, u), a.scalar(p.Coeff(i)))
	}
	return a.Scale(new(big.Rat).Neg(new(big.Rat).Inv(c0)), z), nil
}

// String writes u in the basis, as "1/2 + 3 a - b c".
func (a *Algebra) String(u Elem) string {
	var parts []string
	for i, c := range u {
		if c.Sign() == 0 {
			continue
		}
		mono := a.monomial(i)
		s := c.RatString()
		switch {
		case mono == "":
		case s == "1":
			s = mono
		case s == "-1":
			s = "-" + mono
		default:
			s += " " + mono
		}
		parts = append(parts, s)
	}
	if len(parts) == 0 {
		return "0"
	}
	out := parts[0]
	for _, p := range parts[1:] {
		if strings.HasPrefix(p, "-") {
			out += " - " + p[1:]
		} else {
			out += " + " + p
		}
	}
	return out
}

func (a *Algebra) monomial(i int) string {
	var f []string
	for k, e := range a.exps(i) {
		switch e {
		case 0:
		case 1:
			f = append(f, a.names[k])
		default:
			f = append(f, fmt.Sprintf("%s^%d", a.names[k], e))
		}
	}
	return strings.Join(f, " ")
}
