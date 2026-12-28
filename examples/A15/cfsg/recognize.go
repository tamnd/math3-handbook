package cfsg

import (
	"fmt"
	"math/big"
	"math/rand/v2"
	"slices"
	"sort"

	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// root returns the largest integer x with x^k <= n.
func root(n *big.Int, k int) *big.Int {
	return largest(n, func(x *big.Int) *big.Int { return new(big.Int).Exp(x, big.NewInt(int64(k)), nil) })
}

// largest returns the largest integer x >= 1 with f(x) <= n, or 1 if there is
// none. The function f must increase.
func largest(n *big.Int, f func(*big.Int) *big.Int) *big.Int {
	x, bit := new(big.Int), 0
	for f(new(big.Int).Lsh(big.NewInt(1), uint(bit))).Cmp(n) <= 0 {
		bit++
	}
	for ; bit >= 0; bit-- {
		x.SetBit(x, bit, 1)
		if f(x).Cmp(n) > 0 {
			x.SetBit(x, bit, 0)
		}
	}
	if x.Sign() == 0 {
		return big.NewInt(1)
	}
	return x
}

// PrimePower returns the prime p and the exponent e with q = p^e, or e = 0 if
// q is not a power of a prime. For p above 2^64 the test of primality can be
// wrong with a very small probability.
func PrimePower(q *big.Int) (p *big.Int, e int) {
	for e = q.BitLen(); e > 0; e-- {
		p = root(q, e)
		if new(big.Int).Exp(p, big.NewInt(int64(e)), nil).Cmp(q) == 0 && p.ProbablyPrime(20) {
			return p, e
		}
	}
	return q, 0
}

// Recognize returns the nonabelian finite simple groups of order n
// (alg:cfsg-recognize). The answer is complete by thm:cfsg-classification.
func Recognize(n *big.Int) (names []string) {
	// region recognize
	for k, order := int64(5), big.NewInt(60); order.Cmp(n) <= 0; {
		if order.Cmp(n) == 0 {
			names = append(names, fmt.Sprintf("A_%d", k))
		}
		k++
		order = new(big.Int).Mul(order, big.NewInt(k))
	}
	for _, f := range families(n) {
		_, _, values := f.formula()
		for _, c := range values {
			product := new(big.Int).Mul(n, big.NewInt(int64(c)))
			q := largest(product, f.Universal)
			if f.Universal(q).Cmp(product) != 0 || f.Center(q) != c {
				continue
			}
			if p, e := PrimePower(q); e > 0 && f.allowed(q, p, e) {
				names = append(names, f.Name(q))
			}
		}
	}
	for _, s := range append(Sporadic(), Simple{"2F_4(2)'", Tits}) {
		if s.Order.Cmp(n) == 0 {
			names = append(names, s.Name)
		}
	}
	// endregion
	sort.Strings(names)
	return slices.Compact(names)
}

// NameGroup returns the names that fit a simple permutation group. The caller
// knows that the group is simple. For the order 20160 it looks for an element
// of order 15, which A_8 has and PSL_3(4) does not have.
func NameGroup(gens []perm.Perm, r *rand.Rand) []string {
	// region name
	g := permgroup.New(len(gens[0]), gens)
	names := Recognize(g.Order())
	if len(names) == 2 && names[0] == "A_8" {
		for range 100 {
			if g.Random(r).Order() == 15 {
				return names[:1]
			}
		}
		return names[1:] // wrong with probability (13/15)^100 at most
	}
	// endregion
	return names
}
