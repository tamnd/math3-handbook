// Package splitting finds how a prime number splits in a number field Q(a),
// from the minimal polynomial of a modulo the prime, for Chapter 4 of T2.
package splitting

import "slices"

// Poly is a polynomial with integer coefficients. The coefficient of x^i is
// at index i, and the last coefficient is not 0. The zero polynomial is
// empty. A Poly modulo p has its coefficients in 0, ..., p-1.
type Poly []int64

func trim(f Poly) Poly {
	for len(f) > 0 && f[len(f)-1] == 0 {
		f = f[:len(f)-1]
	}
	return f
}

// Deg returns the degree of f, and -1 for the zero polynomial.
func (f Poly) Deg() int { return len(f) - 1 }

// Mod returns f modulo p.
func (f Poly) Mod(p int64) Poly {
	g := make(Poly, len(f))
	for i, c := range f {
		g[i] = ((c % p) + p) % p
	}
	return trim(g)
}

func (f Poly) at(i int) int64 {
	if i < len(f) {
		return f[i]
	}
	return 0
}

// Sub returns f - g.
func (f Poly) Sub(g Poly) Poly {
	h := make(Poly, max(len(f), len(g)))
	for i := range h {
		h[i] = f.at(i) - g.at(i)
	}
	return trim(h)
}

// Mul returns f g. The products must fit into 64 bits.
func (f Poly) Mul(g Poly) Poly {
	if len(f) == 0 || len(g) == 0 {
		return nil
	}
	h := make(Poly, len(f)+len(g)-1)
	for i, a := range f {
		for j, b := range g {
			h[i+j] += a * b
		}
	}
	return trim(h)
}

// inv returns the inverse of a modulo the prime p, for a not 0 modulo p.
func inv(a, p int64) int64 {
	r := int64(1)
	for n := p - 2; n > 0; n /= 2 {
		if n%2 == 1 {
			r = r * a % p
		}
		a = a * a % p
	}
	return r
}

// DivMod returns the quotient and the remainder of f by g modulo p, for g not
// 0 modulo p.
func (f Poly) DivMod(g Poly, p int64) (Poly, Poly) {
	g, r := g.Mod(p), f.Mod(p)
	c := inv(g[len(g)-1], p)
	q := make(Poly, max(len(r)-len(g)+1, 0))
	for len(r) >= len(g) {
		k, t := len(r)-len(g), r[len(r)-1]*c%p
		q[k] = t
		for i, b := range g {
			r[k+i] = ((r[k+i]-t*b)%p + p) % p
		}
		r = trim(r)
	}
	return q, r
}

// monic yields the monic polynomials of degree d modulo p.
func monic(d int, p int64) func(yield func(Poly) bool) {
	return func(yield func(Poly) bool) {
		h := make(Poly, d+1)
		h[d] = 1
		for {
			if !yield(slices.Clone(h)) {
				return
			}
			i := 0
			for i < d && h[i] == p-1 {
				h[i] = 0
				i++
			}
			if i == d {
				return
			}
			h[i]++
		}
	}
}

// A Factor is an irreducible monic polynomial H modulo p and its exponent E.
type Factor struct {
	H Poly
	E int
}

// Factorize returns the factors of the monic polynomial f modulo p, in the
// order of their degrees.
func Factorize(f Poly, p int64) []Factor {
	var list []Factor
	rest := f.Mod(p)
	for d := 1; 2*d <= rest.Deg(); d++ {
		for h := range monic(d, p) {
			e := 0
			for q, r := rest.DivMod(h, p); len(r) == 0; q, r = rest.DivMod(h, p) {
				rest = q
				e++
			}
			if e > 0 {
				list = append(list, Factor{h, e})
			}
			if 2*d > rest.Deg() {
				break
			}
		}
	}
	if rest.Deg() > 0 { // rest has no factor of a smaller degree
		if n := len(list); n > 0 && slices.Equal(list[n-1].H, rest) {
			list[n-1].E++
		} else {
			list = append(list, Factor{rest, 1})
		}
	}
	return list
}

// region factor
// Over returns the primes (p, H(a)) over p with their exponents E. The
// residue degree is the degree of H. It returns ok = false when p divides
// the index of a, and then the list says nothing.
func Over(f Poly, p int64) (list []Factor, ok bool) {
	list = Factorize(f, p)
	prod := Poly{1}
	for _, c := range list {
		for range c.E {
			prod = prod.Mul(c.H) // with integer coefficients
		}
	}
	u := f.Sub(prod)
	for i := range u {
		u[i] /= p // exact
	}
	for _, c := range list {
		if _, r := u.DivMod(c.H, p); c.E > 1 && len(r) == 0 {
			return nil, false
		}
	}
	return list, true
}

// endregion

// region frobenius
// Frobenius returns the lengths of the cycles in which a Frobenius element
// of p permutes the roots of the monic cubic f. The prime p must not divide
// the discriminant of f.
func Frobenius(f Poly, p int64) []int {
	pow, sq := Poly{1}, Poly{0, 1}
	for n := p; n > 0; n /= 2 { // pow = x^p mod f
		if n%2 == 1 {
			_, pow = pow.Mul(sq).DivMod(f, p)
		}
		_, sq = sq.Mul(sq).DivMod(f, p)
	}
	a, b := f.Mod(p), pow.Sub(Poly{0, 1}).Mod(p)
	for len(b) > 0 { // a becomes the gcd, with the roots of f in F_p
		_, r := a.DivMod(b, p)
		a, b = b, r
	}
	switch a.Deg() {
	case 3:
		return []int{1, 1, 1}
	case 1:
		return []int{1, 2}
	default:
		return []int{3}
	}
}

// endregion
