// Package artinian splits Artinian rings into their local factors: Z/n by the prime powers that divide n, and
// F_p[x]/(f) by the factorization of f, each with its idempotent. It also finds the length of k[x_1, ..., x_n]/I for
// a monomial ideal I of finite colength, by counting the standard monomials.
package artinian

import "github.com/tamnd/math3-handbook/examples/A7/rings"

// This file serves A7, Chapter 3, "Noetherian and Artinian rings".

// Factor is the local factor Z/Q of Z/n, with Q = P^E, and Idem is the idempotent of Z/n that is 1 modulo Q and
// 0 modulo n/Q.
type Factor struct{ P, E, Q, Idem int }

// inverse returns u with a u = 1 modulo m, for a prime to m, by the extended Euclidean algorithm.
func inverse(a, m int) int {
	r0, r1, u0, u1 := m, ((a%m)+m)%m, 0, 1
	for r1 != 0 {
		t := r0 / r1
		r0, r1, u0, u1 = r1, r0-t*r1, u1, u0-t*u1
	}
	return ((u0 % m) + m) % m
}

// SplitZn returns the local factors of Z/n for n >= 2, one for each prime that divides n.
func SplitZn(n int) []Factor {
	var fs []Factor
	ps := rings.PrimeFactors(n)
	// region split-zn
	for i, q := range rings.PrimePowers(n) {
		e := 0
		for r := q; r > 1; r /= ps[i] {
			e++
		}
		m := n / q           // the product of the other prime powers
		u := inverse(m%q, q) // m u = 1 modulo q, by the Chinese remainder theorem
		idem := m * u % n    // 1 modulo q and 0 modulo m
		fs = append(fs, Factor{P: ps[i], E: e, Q: q, Idem: idem})
	}
	// endregion
	return fs
}

// Idempotents returns the 2^r idempotents of Z/n, the sums of the idempotents of the sets of local factors.
func Idempotents(n int) []int {
	es := []int{0}
	for _, f := range SplitZn(n) {
		for _, e := range es {
			es = append(es, (e+f.Idem)%n)
		}
	}
	return es
}

// Poly is a polynomial over F_p, with Poly[i] the coefficient of x^i. The zero polynomial is empty.
type Poly []int

func trim(a Poly) Poly {
	for len(a) > 0 && a[len(a)-1] == 0 {
		a = a[:len(a)-1]
	}
	return a
}

func norm(a Poly, p int) Poly {
	b := make(Poly, len(a))
	for i, c := range a {
		b[i] = ((c % p) + p) % p
	}
	return trim(b)
}

func sub(a, b Poly, p int) Poly {
	c := make(Poly, max(len(a), len(b)))
	copy(c, a)
	for i, x := range b {
		c[i] -= x
	}
	return norm(c, p)
}

func mul(a, b Poly, p int) Poly {
	if len(a) == 0 || len(b) == 0 {
		return nil
	}
	c := make(Poly, len(a)+len(b)-1)
	for i, x := range a {
		for j, y := range b {
			c[i+j] += x * y % p
		}
	}
	return norm(c, p)
}

// divmod returns the quotient and the remainder of a by b, for b nonzero.
func divmod(a, b Poly, p int) (Poly, Poly) {
	r := append(Poly(nil), a...)
	if len(r) < len(b) {
		return nil, r
	}
	q := make(Poly, len(r)-len(b)+1)
	lead := inverse(b[len(b)-1], p)
	for len(r) >= len(b) {
		c := r[len(r)-1] * lead % p
		d := len(r) - len(b)
		q[d] = c
		for i, x := range b {
			r[d+i] = ((r[d+i]-c*x)%p + p) % p
		}
		r = trim(r)
	}
	return norm(q, p), r
}

// invMod returns u with a u = 1 modulo m, for a prime to m in F_p[x].
func invMod(a, m Poly, p int) Poly {
	r0, r1, u0, u1 := m, norm(a, p), Poly(nil), Poly{1}
	for len(r1) > 0 {
		t, r := divmod(r0, r1, p)
		r0, r1, u0, u1 = r1, r, u1, sub(u0, mul(t, u1, p), p)
	}
	c := inverse(r0[0], p) // r0 is a nonzero constant
	_, u := divmod(mul(u0, Poly{c}, p), m, p)
	return u
}

// monic returns the monic polynomial of degree d over F_p with number c, read in base p from the constant term up.
func monic(d, c, p int) Poly {
	g := make(Poly, d+1)
	for i := 0; i < d; i++ {
		g[i], c = c%p, c/p
	}
	g[d] = 1
	return g
}

// PolyFactor is the local factor F_p[x]/(G^E) of F_p[x]/(f), for an irreducible factor G of f. Its residue field is
// F_p[x]/(G), of degree len(G) - 1 over F_p. Idem is the idempotent of F_p[x]/(f) that is 1 modulo G^E and 0 modulo
// f/G^E.
type PolyFactor struct {
	G    Poly
	E    int
	Idem Poly
}

// SplitPoly returns the local factors of F_p[x]/(f), for a prime p and a monic f of degree at least 1.
func SplitPoly(p int, f Poly) []PolyFactor {
	f = norm(f, p)
	var fs []PolyFactor
	// region split-poly
	rest := f
	for d := 1; 2*d <= len(rest)-1; d++ {
		pd := 1
		for i := 0; i < d; i++ {
			pd *= p
		}
		for c := 0; c < pd; c++ { // every monic g of degree d; one that divides rest is irreducible
			g, e := monic(d, c, p), 0
			for {
				q, r := divmod(rest, g, p)
				if len(r) > 0 {
					break
				}
				rest, e = q, e+1
			}
			if e > 0 {
				fs = append(fs, PolyFactor{G: g, E: e})
			}
		}
	}
	if len(rest) > 1 { // what is left has no factor of degree at most half its own, so it is irreducible
		fs = append(fs, PolyFactor{G: rest, E: 1})
	}
	for i := range fs {
		q := Poly{1}
		for j := 0; j < fs[i].E; j++ {
			q = mul(q, fs[i].G, p)
		}
		m, _ := divmod(f, q, p)                                  // f = q m with q and m coprime
		_, fs[i].Idem = divmod(mul(m, invMod(m, q, p), p), f, p) // 1 modulo q and 0 modulo m
	}
	// endregion
	return fs
}

// IsIdempotent reports e^2 = e in F_p[x]/(f).
func IsIdempotent(p int, f, e Poly) bool {
	_, r := divmod(mul(e, e, p), f, p)
	return len(sub(r, e, p)) == 0
}

// Length returns the length of k[x_1, ..., x_n]/I over k[x_1, ..., x_n], for the proper monomial ideal I with
// the exponent vectors gens. It is the number of standard monomials, the monomials that no generator divides. The
// second result is false when the length is infinite, that is, when some x_i has no power in I.
func Length(n int, gens [][]int) (int, bool) {
	// region length
	bound := make([]int, n) // x_i^bound[i] is the least power of x_i in I
	for _, g := range gens {
		for i := 0; i < n; i++ {
			pure := g[i] > 0
			for j := 0; j < n; j++ {
				pure = pure && (j == i || g[j] == 0)
			}
			if pure && (bound[i] == 0 || g[i] < bound[i]) {
				bound[i] = g[i]
			}
		}
	}
	total := 1
	for _, b := range bound {
		if b == 0 {
			return 0, false // no power of this variable lies in I
		}
		total *= b
	}
	count := 0
	m := make([]int, n)
	for c := 0; c < total; c++ { // every monomial with m[i] < bound[i]
		for i, r := 0, c; i < n; i++ {
			m[i], r = r%bound[i], r/bound[i]
		}
		standard := true
		for _, g := range gens {
			divides := true
			for i := 0; i < n; i++ {
				divides = divides && g[i] <= m[i]
			}
			standard = standard && !divides
		}
		if standard {
			count++
		}
	}
	// endregion
	return count, true
}
