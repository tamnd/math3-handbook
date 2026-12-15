// Package contfrac computes continued fractions, their convergents, the
// periodic expansion of a square root and best approximations, for Chapter 7
// of T1.
package contfrac

import (
	"math"
	"math/big"
)

// region expand

// Expand returns the partial quotients of a/b for b > 0, by Euclid's
// algorithm. The last partial quotient is at least 2 unless a/b is an integer.
func Expand(a, b int64) []int64 {
	var out []int64
	for b != 0 {
		q := a / b
		if a%b != 0 && a < 0 {
			q-- // Go rounds toward zero; we want the floor
		}
		out = append(out, q)
		a, b = b, a-q*b
	}
	return out
}

// endregion

// ExpandRat returns the partial quotients of the rational x.
func ExpandRat(x *big.Rat) []*big.Int {
	a := new(big.Int).Set(x.Num())
	b := new(big.Int).Set(x.Denom())
	var out []*big.Int
	for b.Sign() != 0 {
		q, r := new(big.Int), new(big.Int)
		q.DivMod(a, b, r) // Euclidean division: 0 <= r < b
		out = append(out, q)
		a, b = b, r
	}
	return out
}

// region convergents

// Convergents returns the numerators p_n and the denominators q_n of the
// convergents of [a_0; a_1, ...], from p_{-1} = 1, q_{-1} = 0, p_0 = a_0 and
// q_0 = 1 by p_n = a_n p_{n-1} + p_{n-2} and q_n = a_n q_{n-1} + q_{n-2}.
func Convergents(a []*big.Int) (p, q []*big.Int) {
	p0, q0 := big.NewInt(1), big.NewInt(0)
	p1, q1 := new(big.Int).Set(a[0]), big.NewInt(1)
	p, q = []*big.Int{p1}, []*big.Int{q1}
	for _, an := range a[1:] {
		p2 := new(big.Int).Add(new(big.Int).Mul(an, p1), p0)
		q2 := new(big.Int).Add(new(big.Int).Mul(an, q1), q0)
		p0, q0, p1, q1 = p1, q1, p2, q2
		p, q = append(p, p2), append(q, q2)
	}
	return p, q
}

// endregion

// Ints turns small partial quotients into big integers.
func Ints(a []int64) []*big.Int {
	out := make([]*big.Int, len(a))
	for i, x := range a {
		out[i] = big.NewInt(x)
	}
	return out
}

// region sqrt

// Sqrt returns a_0 and one period of the expansion of the square root of d,
// for d > 0 not a square, by the recurrence m' = d_k a_k - m,
// d' = (d - m'^2)/d_k, a' = floor((a_0 + m')/d'), in integers only. The
// period ends at the first partial quotient 2 a_0.
func Sqrt(d int64) (int64, []int64) {
	a0 := int64(math.Sqrt(float64(d)))
	for a0*a0 > d {
		a0--
	}
	for (a0+1)*(a0+1) <= d {
		a0++
	}
	if a0*a0 == d {
		return a0, nil
	}
	var period []int64
	m, dk, a := int64(0), int64(1), a0
	for a != 2*a0 {
		m = dk*a - m
		dk = (d - m*m) / dk
		a = (a0 + m) / dk
		period = append(period, a)
	}
	return a0, period
}

// endregion

// region best

// Best returns the fraction p/q nearest to x among those with 1 <= q <= n.
// It walks the convergents until the next denominator exceeds n, then
// compares the last convergent with the best intermediate fraction
// (p_{k-1} + t p_k)/(q_{k-1} + t q_k).
func Best(x *big.Rat, n int64) *big.Rat {
	a := ExpandRat(x)
	N := big.NewInt(n)
	p0, q0 := big.NewInt(1), big.NewInt(0)
	p1, q1 := new(big.Int).Set(a[0]), big.NewInt(1)
	for _, an := range a[1:] {
		q2 := new(big.Int).Add(new(big.Int).Mul(an, q1), q0)
		if q2.Cmp(N) > 0 {
			break
		}
		p2 := new(big.Int).Add(new(big.Int).Mul(an, p1), p0)
		p0, q0, p1, q1 = p1, q1, p2, q2
	}
	best := new(big.Rat).SetFrac(p1, q1)
	t := new(big.Int).Quo(new(big.Int).Sub(N, q0), q1)
	if t.Sign() > 0 {
		pt := new(big.Int).Add(p0, new(big.Int).Mul(t, p1))
		qt := new(big.Int).Add(q0, new(big.Int).Mul(t, q1))
		cand := new(big.Rat).SetFrac(pt, qt)
		if dist(x, cand).Cmp(dist(x, best)) < 0 {
			best = cand
		}
	}
	return best
}

// endregion

func dist(x, y *big.Rat) *big.Rat {
	return new(big.Rat).Abs(new(big.Rat).Sub(x, y))
}
