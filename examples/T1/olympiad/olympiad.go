// Package olympiad checks the tools of Chapter 12 of T1 by computer: the
// lifting the exponent lemma, the tree of Markov triples and the primitive
// prime divisors of a^n - b^n (Zsigmondy's theorem).
package olympiad

import (
	"cmp"
	"math/big"
	"slices"

	"github.com/tamnd/math3-handbook/examples/T1/factor"
)

// V returns v_p(x), the exponent of the prime p in the integer x != 0.
func V(x *big.Int, p int64) int {
	q, r, bp := new(big.Int).Abs(x), new(big.Int), big.NewInt(p)
	k := 0
	for {
		q.QuoRem(q, bp, r)
		if r.Sign() != 0 {
			return k
		}
		k++
	}
}

// diff returns a^n - b^n as a big integer.
func diff(a, b int64, n int) *big.Int {
	x := new(big.Int).Exp(big.NewInt(a), big.NewInt(int64(n)), nil)
	y := new(big.Int).Exp(big.NewInt(b), big.NewInt(int64(n)), nil)
	return x.Sub(x, y)
}

// region lte-check

// LTE compares the two sides of the lifting the exponent lemma for an odd
// prime p with p | a - b and p ∤ ab: it returns v_p(a^n - b^n) and
// v_p(a - b) + v_p(n). The lemma says that they are equal.
func LTE(a, b int64, n int, p int64) (left, right int) {
	left = V(diff(a, b, n), p)
	right = V(big.NewInt(a-b), p) + V(big.NewInt(int64(n)), p)
	return left, right
}

// LTETwo does the same for p = 2, with a and b odd and n even: the right
// side is v_2(a - b) + v_2(a + b) + v_2(n) - 1.
func LTETwo(a, b int64, n int) (left, right int) {
	left = V(diff(a, b, n), 2)
	right = V(big.NewInt(a-b), 2) + V(big.NewInt(a+b), 2) + V(big.NewInt(int64(n)), 2) - 1
	return left, right
}

// endregion

// region markov

// Triple is a solution x <= y <= z of x^2 + y^2 + z^2 = 3xyz.
type Triple [3]int64

// Markov returns the Markov triples with largest entry at most limit. It
// starts at (1, 1, 1) and jumps each entry to its other root:
// z -> 3xy - z, and likewise for x and y. A jump that makes the largest
// entry larger leads to a child in the tree.
func Markov(limit int64) []Triple {
	sorted := func(x, y, z int64) Triple {
		t := Triple{x, y, z}
		slices.Sort(t[:])
		return t
	}
	seen := map[Triple]bool{{1, 1, 1}: true}
	queue := []Triple{{1, 1, 1}}
	for len(queue) > 0 {
		t := queue[0]
		queue = queue[1:]
		x, y, z := t[0], t[1], t[2]
		for _, u := range []Triple{
			sorted(3*y*z-x, y, z), sorted(x, 3*x*z-y, z), sorted(x, y, 3*x*y-z),
		} {
			if u[2] <= limit && !seen[u] {
				seen[u] = true
				queue = append(queue, u)
			}
		}
	}
	out := make([]Triple, 0, len(seen))
	for t := range seen {
		out = append(out, t)
	}
	slices.SortFunc(out, func(s, t Triple) int {
		return cmp.Or(cmp.Compare(s[2], t[2]), cmp.Compare(s[1], t[1]), cmp.Compare(s[0], t[0]))
	})
	return out
}

// endregion

// region zsigmondy

// Primitive returns the primitive prime divisors of a^n - b^n for
// a > b >= 1 with gcd(a, b) = 1: the primes that divide a^n - b^n and no
// a^k - b^k with 1 <= k < n. It divides out the common factors with
// a^k - b^k for every proper divisor k of n; what is left has only
// primitive prime factors, which it finds with factor.Factor. The part left
// must be below 2^63.
func Primitive(a, b int64, n int) []uint64 {
	m := diff(a, b, n)
	g := new(big.Int)
	for k := 1; k < n; k++ {
		if n%k != 0 {
			continue
		}
		d := diff(a, b, k)
		for g.GCD(nil, nil, m, d).Cmp(big.NewInt(1)) != 0 {
			m.Quo(m, g)
		}
	}
	if !m.IsUint64() || m.Uint64() >= 1<<63 {
		panic("olympiad: primitive part too large")
	}
	ps := factor.Factor(m.Uint64())
	return slices.Compact(ps)
}

// endregion
