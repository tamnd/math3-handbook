// Package quintic computes the numbers of Chapter 9 of A5, on the quintic
// and the Abel-Ruffini theorem. It counts the real roots of a polynomial with
// rational coefficients exactly, by Sturm sequences over big.Rat. It finds the
// order of the group that given permutations generate, with the
// Schreier-Sims algorithm of A3, and lists the transitive subgroups of S_5
// with their orders and whether they are solvable. It also searches the
// quintics x^5 + ax + b for those that the argument of Section 9.3 covers.
package quintic

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
	"github.com/tamnd/math3-handbook/examples/A3/schreiersims"
	"github.com/tamnd/math3-handbook/examples/A5/radicals"
)

// Poly is a polynomial with rational coefficients: p[i] is the coefficient
// of x^i. The zero polynomial is the empty slice.
type Poly []*big.Rat

// FromInts returns the polynomial c[0] + c[1] x + ... + c[n] x^n.
func FromInts(c ...int64) Poly {
	p := make(Poly, len(c))
	for i, a := range c {
		p[i] = big.NewRat(a, 1)
	}
	return p.trim()
}

func (p Poly) trim() Poly {
	for len(p) > 0 && p[len(p)-1].Sign() == 0 {
		p = p[:len(p)-1]
	}
	return p
}

// Degree returns the degree of p, and -1 for the zero polynomial.
func (p Poly) Degree() int { return len(p.trim()) - 1 }

// Eval returns p(x), by Horner's rule.
func (p Poly) Eval(x *big.Rat) *big.Rat {
	v := new(big.Rat)
	for i := len(p) - 1; i >= 0; i-- {
		v.Mul(v, x)
		v.Add(v, p[i])
	}
	return v
}

// Derivative returns p'.
func (p Poly) Derivative() Poly {
	if len(p) <= 1 {
		return nil
	}
	d := make(Poly, len(p)-1)
	for i := 1; i < len(p); i++ {
		d[i-1] = new(big.Rat).Mul(p[i], big.NewRat(int64(i), 1))
	}
	return d.trim()
}

// rem returns the remainder of a on division by b, for b nonzero.
func rem(a, b Poly) Poly {
	r := make(Poly, len(a))
	for i := range a {
		r[i] = new(big.Rat).Set(a[i])
	}
	r = r.trim()
	b = b.trim()
	lead := b[len(b)-1]
	for len(r) >= len(b) {
		q := new(big.Rat).Quo(r[len(r)-1], lead)
		shift := len(r) - len(b)
		for i, c := range b {
			t := new(big.Rat).Mul(q, c)
			r[i+shift].Sub(r[i+shift], t)
		}
		r = r[:len(r)-1].trim() // the top coefficient is now 0
	}
	return r
}

// Sturm returns the Sturm sequence of p: p_0 = p, p_1 = p', and
// p_{k+1} = -rem(p_{k-1}, p_k), until the remainder is 0.
func Sturm(p Poly) []Poly {
	// region sturm
	seq := []Poly{p.trim(), p.Derivative()}
	for {
		r := rem(seq[len(seq)-2], seq[len(seq)-1])
		if len(r) == 0 {
			break // the last entry is a gcd of p and p'
		}
		for i := range r {
			r[i].Neg(r[i]) // the next entry is minus the remainder
		}
		seq = append(seq, r)
	}
	// endregion
	return seq
}

// variations counts the sign changes in a list of signs, skipping zeros.
func variations(signs []int) int {
	v, last := 0, 0
	for _, s := range signs {
		if s == 0 {
			continue
		}
		if last != 0 && s != last {
			v++
		}
		last = s
	}
	return v
}

// signsAt returns the signs of the Sturm sequence at x.
func signsAt(seq []Poly, x *big.Rat) []int {
	s := make([]int, len(seq))
	for i, q := range seq {
		s[i] = q.Eval(x).Sign()
	}
	return s
}

// signsAtInfinity returns the signs of the Sturm sequence at +infinity, or
// at -infinity when neg is true: the sign of the leading coefficient, times
// (-1)^degree at -infinity.
func signsAtInfinity(seq []Poly, neg bool) []int {
	s := make([]int, len(seq))
	for i, q := range seq {
		s[i] = q[len(q)-1].Sign()
		if neg && q.Degree()%2 == 1 {
			s[i] = -s[i]
		}
	}
	return s
}

// CountRoots returns the number of distinct real roots of p in (a, b], by
// Sturm's theorem. It assumes that p is nonzero and a < b.
func CountRoots(p Poly, a, b *big.Rat) int {
	// region count
	seq := Sturm(p)
	return variations(signsAt(seq, a)) - variations(signsAt(seq, b))
	// endregion
}

// RealRoots returns the number of distinct real roots of p.
func RealRoots(p Poly) int {
	seq := Sturm(p)
	return variations(signsAtInfinity(seq, true)) - variations(signsAtInfinity(seq, false))
}

// Eisenstein returns the least prime q for which the integer polynomial
// c[0] + c[1] x + ... + c[n] x^n satisfies Eisenstein's criterion: q divides
// c[0], ..., c[n-1], q does not divide c[n] and q^2 does not divide c[0]. It
// returns 0 if there is none.
func Eisenstein(c []int64) int64 {
	n := len(c) - 1
	c0 := c[0]
	if c0 < 0 {
		c0 = -c0
	}
	for q := int64(2); q <= c0; q++ {
		if c0%q != 0 || !isPrime(q) {
			continue
		}
		ok := c[n]%q != 0 && c[0]%(q*q) != 0
		for i := 1; i < n && ok; i++ {
			ok = c[i]%q == 0
		}
		if ok {
			return q
		}
	}
	return 0
}

func isPrime(q int64) bool {
	if q < 2 {
		return false
	}
	for d := int64(2); d*d <= q; d++ {
		if q%d == 0 {
			return false
		}
	}
	return true
}

// Trinomial is a quintic x^5 + Ax + B with an Eisenstein prime Q.
type Trinomial struct{ A, B, Q int64 }

// Search returns the quintics x^5 + ax + b with |a|, |b| <= m that are
// Eisenstein at some prime and have exactly three real roots. Each has the
// Galois group S_5 over Q, by thm:quin-prime-two-nonreal.
func Search(m int64) []Trinomial {
	var out []Trinomial
	for a := -m; a <= m; a++ {
		for b := -m; b <= m; b++ {
			c := []int64{b, a, 0, 0, 0, 1}
			q := Eisenstein(c)
			if q == 0 {
				continue
			}
			if RealRoots(FromInts(c...)) == 3 {
				out = append(out, Trinomial{a, b, q})
			}
		}
	}
	return out
}

// GroupOrder returns the order of the subgroup of S_n generated by the
// permutations gens, written in cycle notation with the points 1, ..., n.
func GroupOrder(n int, gens ...string) *big.Int {
	// region generate
	ps := make([]perm.Perm, len(gens))
	for i, g := range gens {
		ps[i] = perm.MustParse(g, n)
	}
	return schreiersims.New(n, ps).Order() // the product of the orbit sizes
	// endregion
}

// Transitive is a transitive subgroup of S_5, given by generators.
type Transitive struct {
	Name string
	Gens []string
}

// S5Transitive lists the transitive subgroups of S_5 up to conjugacy
// (thm:quin-transitive-s5). The points 1, ..., 5 stand for 0, ..., 4 in Z/5,
// so that (1 2 3 4 5) is k -> k + 1, (2 5)(3 4) is k -> -k and (2 3 5 4) is
// k -> 2k.
var S5Transitive = []Transitive{
	{"C5", []string{"(1 2 3 4 5)"}},
	{"D5", []string{"(1 2 3 4 5)", "(2 5)(3 4)"}},
	{"F20", []string{"(1 2 3 4 5)", "(2 3 5 4)"}},
	{"A5", []string{"(1 2 3 4 5)", "(1 2 3)"}},
	{"S5", []string{"(1 2 3 4 5)", "(1 2)"}},
}

// Solvable reports whether the subgroup of S_n generated by gens is
// solvable, by its derived series (alg:solv-derived-series).
func Solvable(n int, gens ...string) bool {
	ps := make([]radicals.Perm, len(gens))
	for i, g := range gens {
		ps[i] = radicals.Perm(perm.MustParse(g, n))
	}
	d := radicals.DerivedSeries(n, ps)
	return d[len(d)-1] == 1
}
