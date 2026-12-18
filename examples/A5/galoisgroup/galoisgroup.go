// Package galoisgroup computes Galois groups of polynomials over Q, as in
// Chapter 10 of A5. It finds the discriminant of a monic polynomial in Z[x]
// from the resultant of f and f', decides the group of an irreducible cubic
// or quartic from the discriminant and the resolvent cubic, and lists the
// degrees of the factors of f modulo primes, with their shares, by
// distinct-degree factorization over F_p.
package galoisgroup

import (
	"errors"
	"math/big"
	"sort"
	"strconv"
	"strings"

	"github.com/tamnd/math3-handbook/examples/A2/poly"
	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
	"github.com/tamnd/math3-handbook/examples/A4/zpoly"
	"github.com/tamnd/math3-handbook/examples/A5/symmetric"
)

// Derivative returns f'.
func Derivative(f zpoly.Poly) zpoly.Poly {
	c := f.Coeffs()
	if len(c) <= 1 {
		return zpoly.Zero()
	}
	d := make([]*big.Int, len(c)-1)
	for i := 1; i < len(c); i++ {
		d[i-1] = new(big.Int).Mul(c[i], big.NewInt(int64(i)))
	}
	return zpoly.FromBig(d)
}

func toRat(f zpoly.Poly) poly.Poly {
	c := f.Coeffs()
	r := make([]*big.Rat, len(c))
	for i, a := range c {
		r[i] = new(big.Rat).SetInt(a)
	}
	return poly.FromRats(r)
}

// Disc returns the discriminant of a monic f in Z[x] of degree n >= 2, the
// product of (a_i - a_j)^2 over the pairs i < j of roots.
func Disc(f zpoly.Poly) *big.Int {
	if !f.IsMonic() || f.Deg() < 2 {
		panic("galoisgroup: Disc needs a monic polynomial of degree at least 2")
	}
	// region discriminant
	n := f.Deg()
	r := symmetric.Resultant(toRat(f), toRat(Derivative(f))) // prod f'(a_i)
	if (n*(n-1)/2)%2 == 1 {
		r.Neg(r) // the sign (-1)^(n(n-1)/2)
	}
	// endregion
	return new(big.Int).Set(r.Num())
}

// ResolventCubic returns the resolvent cubic of the monic quartic
// x^4 + a x^3 + b x^2 + c x + d, whose roots are a1a2 + a3a4, a1a3 + a2a4
// and a1a4 + a2a3:
// x^3 - b x^2 + (ac - 4d) x - (a^2 d - 4bd + c^2).
func ResolventCubic(f zpoly.Poly) zpoly.Poly {
	if !f.IsMonic() || f.Deg() != 4 {
		panic("galoisgroup: ResolventCubic needs a monic quartic")
	}
	a, b, c, d := f.Coeff(3), f.Coeff(2), f.Coeff(1), f.Coeff(0)
	m := func(x ...*big.Int) *big.Int {
		r := big.NewInt(1)
		for _, y := range x {
			r.Mul(r, y)
		}
		return r
	}
	four := big.NewInt(4)
	c1 := new(big.Int).Sub(m(a, c), m(four, d))
	c0 := new(big.Int).Sub(m(a, a, d), m(four, b, d))
	c0.Add(c0, m(c, c)).Neg(c0)
	return zpoly.FromBig([]*big.Int{c0, c1, new(big.Int).Neg(b), big.NewInt(1)})
}

// IsSquare reports whether the rational number r is the square of a
// rational number.
func IsSquare(r *big.Rat) bool {
	if r.Sign() < 0 {
		return false
	}
	sq := func(n *big.Int) bool {
		s := new(big.Int).Sqrt(n)
		return s.Mul(s, s).Cmp(n) == 0
	}
	return sq(r.Num()) && sq(r.Denom())
}

// inQSqrt reports whether sqrt(u) lies in Q(sqrt(delta)), that is, whether
// u is 0, a square, or a square times delta.
func inQSqrt(u, delta *big.Rat) bool {
	return u.Sign() == 0 || IsSquare(u) || IsSquare(new(big.Rat).Mul(u, delta))
}

// distinct returns the rational roots of f without repetition.
func distinct(f zpoly.Poly) []*big.Rat {
	var out []*big.Rat
	for _, r := range zpoly.RationalRoots(f) {
		seen := false
		for _, s := range out {
			if s.Cmp(r) == 0 {
				seen = true
			}
		}
		if !seen {
			out = append(out, r)
		}
	}
	return out
}

// Group returns the name of the Galois group over Q of a monic irreducible
// cubic or quartic f in Z[x]: A3 or S3 for a cubic, and S4, A4, D4, C4 or
// V4 for a quartic. It does not test irreducibility.
func Group(f zpoly.Poly) (string, error) {
	if !f.IsMonic() || (f.Deg() != 3 && f.Deg() != 4) {
		return "", errors.New("galoisgroup: Group needs a monic cubic or quartic")
	}
	delta := new(big.Rat).SetInt(Disc(f))
	if delta.Sign() == 0 {
		return "", errors.New("galoisgroup: f has a repeated root")
	}
	square := IsSquare(delta)
	if f.Deg() == 3 {
		if square {
			return "A3", nil
		}
		return "S3", nil
	}
	// region quartic
	roots := distinct(ResolventCubic(f))
	switch len(roots) {
	case 0: // the resolvent cubic is irreducible
		if square {
			return "A4", nil
		}
		return "S4", nil
	case 3: // it splits
		return "V4", nil
	}
	// One rational root t = a1a2 + a3a4: G lies in D4, and G = C4 exactly
	// when f factors over Q(sqrt(delta)), that is, when both
	// y^2 - t y + d (roots a1a2, a3a4) and y^2 + a y + (b - t)
	// (roots a1 + a2, a3 + a4) split over Q(sqrt(delta)).
	t := roots[0]
	a, b, d := new(big.Rat).SetInt(f.Coeff(3)), new(big.Rat).SetInt(f.Coeff(2)), new(big.Rat).SetInt(f.Coeff(0))
	u1 := new(big.Rat).Mul(t, t)
	u1.Sub(u1, new(big.Rat).Mul(big.NewRat(4, 1), d)) // t^2 - 4d
	u2 := new(big.Rat).Sub(b, t)
	u2.Mul(u2, big.NewRat(-4, 1)).Add(u2, new(big.Rat).Mul(a, a)) // a^2 - 4(b - t)
	if inQSqrt(u1, delta) && inQSqrt(u2, delta) {
		return "C4", nil
	}
	return "D4", nil
	// endregion
}

// FactorDegrees returns the degrees of the irreducible factors of the monic
// f modulo the prime p, in increasing order, by distinct-degree
// factorization. f modulo p must have no repeated factor, which holds when
// p does not divide the discriminant.
func FactorDegrees(f zpoly.Poly, p int) []int {
	// region patterns
	g := f.Reduce(p)
	x := fpoly.X(p)
	h := x // h = x^(p^d) mod g
	var out []int
	for d := 1; 2*d <= g.Deg(); d++ {
		h = fpoly.PowMod(h, p, g)
		c := fpoly.GCD(g, h.Sub(x)) // the product of the factors of degree d
		for k := 0; k < c.Deg()/d; k++ {
			out = append(out, d)
		}
		if c.Deg() > 0 {
			g, _ = g.DivMod(c)
			h = h.Mod(g)
		}
	}
	if g.Deg() > 0 {
		out = append(out, g.Deg()) // no factor of degree <= deg g / 2 is left
	}
	// endregion
	sort.Ints(out)
	return out
}

// Pattern writes a list of degrees as "1+2".
func Pattern(ds []int) string {
	s := make([]string, len(ds))
	for i, d := range ds {
		s[i] = strconv.Itoa(d)
	}
	return strings.Join(s, "+")
}

// Primes returns the first n primes.
func Primes(n int) []int {
	var ps []int
	for m := 2; len(ps) < n; m++ {
		prime := true
		for _, p := range ps {
			if p*p > m {
				break
			}
			if m%p == 0 {
				prime = false
				break
			}
		}
		if prime {
			ps = append(ps, m)
		}
	}
	return ps
}

// Shares counts the factor patterns of the monic f modulo the first n
// primes, leaving out the primes that divide its discriminant. It returns
// the counts and the number of primes used.
func Shares(f zpoly.Poly, n int) (map[string]int, int) {
	delta := Disc(f)
	counts := map[string]int{}
	used := 0
	for _, p := range Primes(n) {
		if new(big.Int).Mod(delta, big.NewInt(int64(p))).Sign() == 0 {
			continue
		}
		counts[Pattern(FactorDegrees(f, p))]++
		used++
	}
	return counts, used
}
