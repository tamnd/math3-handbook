package torsion

import "math/big"

// Poly is a polynomial in x with integer coefficients; p[i] is the
// coefficient of x^i. The zero polynomial is the empty slice.
type Poly []*big.Int

// P builds a polynomial from its coefficients, the constant term first.
func P(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, v := range c {
		p[i] = big.NewInt(v)
	}
	return p.trim()
}

func (p Poly) trim() Poly {
	for len(p) > 0 && p[len(p)-1].Sign() == 0 {
		p = p[:len(p)-1]
	}
	return p
}

// Degree is the degree of p, and -1 for the zero polynomial.
func (p Poly) Degree() int { return len(p) - 1 }

// Lead is the leading coefficient of p, 0 for the zero polynomial.
func (p Poly) Lead() *big.Int {
	if len(p) == 0 {
		return new(big.Int)
	}
	return p[len(p)-1]
}

// Equal reports whether p and q are the same polynomial.
func (p Poly) Equal(q Poly) bool {
	p, q = p.trim(), q.trim()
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

func coef(p Poly, i int) *big.Int {
	if i < len(p) {
		return p[i]
	}
	return new(big.Int)
}

func add(p, q Poly) Poly {
	n := max(len(p), len(q))
	r := make(Poly, n)
	for i := range r {
		r[i] = new(big.Int).Add(coef(p, i), coef(q, i))
	}
	return r.trim()
}

func sub(p, q Poly) Poly {
	n := max(len(p), len(q))
	r := make(Poly, n)
	for i := range r {
		r[i] = new(big.Int).Sub(coef(p, i), coef(q, i))
	}
	return r.trim()
}

func mul(ps ...Poly) Poly {
	r := P(1)
	for _, q := range ps {
		if len(r) == 0 || len(q) == 0 {
			return Poly{}
		}
		s := make(Poly, len(r)+len(q)-1)
		for i := range s {
			s[i] = new(big.Int)
		}
		for i, u := range r {
			for j, v := range q {
				s[i+j].Add(s[i+j], new(big.Int).Mul(u, v))
			}
		}
		r = s.trim()
	}
	return r
}

// half divides every coefficient by 2; the recursion makes them all even.
func half(p Poly) Poly {
	r := make(Poly, len(p))
	for i, c := range p {
		r[i] = new(big.Int).Rsh(c, 1)
	}
	return r.trim()
}

// Eval is p(x) for a rational x.
func (p Poly) Eval(x *big.Rat) *big.Rat {
	r := new(big.Rat)
	for i := len(p) - 1; i >= 0; i-- {
		r.Mul(r, x)
		r.Add(r, new(big.Rat).SetInt(p[i]))
	}
	return r
}

// region division
// Psi returns q_0, ..., q_n for y^2 = f(x) = x^3 + ax + b, where the
// division polynomial is psi_m = q_m for m odd and psi_m = y q_m for m even.
// It runs the recursion of the text with y^2 replaced by f.
func Psi(a, b int64, n int) []Poly {
	f := P(b, a, 0, 1)
	q := []Poly{P(), P(1), P(2), P(-a*a, 12*b, 6*a, 0, 3),
		mul(P(4), P(-8*b*b-a*a*a, -4*a*b, -5*a*a, 20*b, 5*a, 0, 1))}
	for m := len(q); m <= n; m++ {
		k := m / 2
		if m%2 == 1 { // psi_{2k+1} = psi_{k+2} psi_k^3 - psi_{k-1} psi_{k+1}^3
			u := mul(q[k+2], q[k], q[k], q[k])
			v := mul(q[k-1], q[k+1], q[k+1], q[k+1])
			if k%2 == 0 { // psi_{k+2} and psi_k carry the factor y
				u = mul(u, f, f)
			} else {
				v = mul(v, f, f)
			}
			q = append(q, sub(u, v))
		} else { // 2y psi_{2k} = psi_k (psi_{k+2} psi_{k-1}^2 - psi_{k-2} psi_{k+1}^2)
			u := mul(q[k+2], q[k-1], q[k-1])
			v := mul(q[k-2], q[k+1], q[k+1])
			q = append(q, half(mul(q[k], sub(u, v))))
		}
	}
	return q[:n+1]
}

// endregion

// Phi returns phi_n = x psi_n^2 - psi_{n+1} psi_{n-1}, with y^2 replaced by
// f(x), for n >= 1. Then x(nP) = phi_n(x)/psi_n(x)^2 when nP != O, where
// psi_n(x)^2 means q_n^2 for n odd and f q_n^2 for n even.
func Phi(a, b int64, n int) Poly {
	q := Psi(a, b, n+1)
	f := P(b, a, 0, 1)
	x := P(0, 1)
	if n%2 == 1 {
		return sub(mul(x, q[n], q[n]), mul(f, q[n+1], q[n-1]))
	}
	return sub(mul(x, f, q[n], q[n]), mul(q[n+1], q[n-1]))
}

// PsiSquare is psi_n^2 as a polynomial in x: q_n^2 for n odd and f q_n^2
// for n even.
func PsiSquare(a, b int64, n int) Poly {
	q := Psi(a, b, n)[n]
	if n%2 == 1 {
		return mul(q, q)
	}
	return mul(P(b, a, 0, 1), q, q)
}
