// Package pell solves the Pell equation x^2 - d y^2 = 1 by continued
// fractions and by the chakravala method, for Chapter 8 of T1.
package pell

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T1/contfrac"
)

// region fundamental

// Fundamental returns the fundamental solution (x, y) of x^2 - d y^2 = 1 for
// d > 0 not a square. With k the length of the period of the square root of
// d, it is the convergent p_{k-1}/q_{k-1} if k is even and p_{2k-1}/q_{2k-1}
// if k is odd.
func Fundamental(d int64) (x, y *big.Int) {
	a0, period := contfrac.Sqrt(d)
	k := len(period)
	a := []int64{a0}
	a = append(a, period...)
	if k%2 == 1 {
		a = append(a, period...)
	}
	p, q := contfrac.Convergents(contfrac.Ints(a[:len(a)-1]))
	return p[len(p)-1], q[len(q)-1]
}

// endregion

// NegativeSolvable reports whether x^2 - d y^2 = -1 has a solution, that is,
// whether the period of the square root of d has odd length.
func NegativeSolvable(d int64) bool {
	_, period := contfrac.Sqrt(d)
	return len(period)%2 == 1
}

// Step is one triple (a, b, k) of the chakravala, with a^2 - d b^2 = k.
type Step struct {
	A, B *big.Int
	K    int64
}

// region chakravala

// Chakravala runs Bhaskara's cyclic method for d > 0 not a square. It starts
// from the integer a nearest to the square root of d, with b = 1 and
// k = a^2 - d. Each step picks m > 0 with k | a + bm and |m^2 - d| least,
// and replaces (a, b, k) by ((am + db)/|k|, (a + bm)/|k|, (m^2 - d)/k).
// It stops at k = 1 and returns all the triples.
func Chakravala(d int64) []Step {
	r, _ := contfrac.Sqrt(d)
	a := r
	if (r+1)*(r+1)-d < d-r*r {
		a = r + 1
	}
	steps := []Step{{big.NewInt(a), big.NewInt(1), a*a - d}}
	D := big.NewInt(d)
	for steps[len(steps)-1].K != 1 {
		s := steps[len(steps)-1]
		k := s.K
		ak := abs(k)
		K := big.NewInt(ak)
		// m = -a b^(-1) mod |k|; b and k are coprime
		res := big.NewInt(0)
		if ak > 1 {
			inv := new(big.Int).ModInverse(new(big.Int).Mod(s.B, K), K)
			res.Mul(inv, s.A).Neg(res).Mod(res, K)
		}
		rm := res.Int64()
		m := r - ((r-rm)%ak+ak)%ak // largest m <= r in the class of rm
		if m <= 0 || abs(m*m-d) > abs((m+ak)*(m+ak)-d) {
			m += ak
		}
		M := big.NewInt(m)
		na := new(big.Int).Mul(s.A, M)
		na.Add(na, new(big.Int).Mul(D, s.B)).Quo(na, K)
		nb := new(big.Int).Mul(s.B, M)
		nb.Add(nb, s.A).Quo(nb, K)
		steps = append(steps, Step{na, nb, (m*m - d) / k})
	}
	return steps
}

// endregion

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}
