// Package roth computes the numbers of the chapter on Roth's theorem: partial
// quotients of real algebraic numbers by exact polynomial arithmetic, the count
// of the integer points with a small weighted sum, and indices of polynomials.
package roth

import (
	"math"
	"math/big"
)

// region quotients

// PartialQuotients returns the first n partial quotients of the real root
// alpha > 1 of f, where f[i] is the coefficient of x^i. The polynomial must be
// irreducible of degree at least 2, with exactly one real root greater than 1.
// Each step replaces f by x^deg f(a + 1/x), whose only root greater than 1 is
// 1/(alpha - a), so no floating point number is ever used.
func PartialQuotients(f []int64, n int) []*big.Int {
	g := make([]*big.Int, len(f))
	for i, c := range f {
		g[i] = big.NewInt(c)
	}
	var a []*big.Int
	for len(a) < n {
		q := floorRoot(g)
		a = append(a, q)
		g = shift(g, q)
		for i, j := 0, len(g)-1; i < j; i, j = i+1, j-1 {
			g[i], g[j] = g[j], g[i] // x^deg g(1/x)
		}
	}
	return a
}

// endregion

// floorRoot returns the largest integer a >= 1 with a <= alpha. For x > 1
// the sign of g changes only at alpha, so a is found by doubling and halving.
func floorRoot(g []*big.Int) *big.Int {
	top := g[len(g)-1].Sign()              // the sign of g beyond alpha
	lo, hi := big.NewInt(1), big.NewInt(2) // sign(g(lo)) != top
	for sign(g, hi) != top {
		lo.Set(hi)
		hi.Lsh(hi, 1)
	}
	for new(big.Int).Sub(hi, lo).Cmp(big.NewInt(1)) > 0 {
		mid := new(big.Int).Add(lo, hi)
		mid.Rsh(mid, 1)
		if sign(g, mid) == top {
			hi = mid
		} else {
			lo = mid
		}
	}
	return lo
}

// sign returns the sign of g(x).
func sign(g []*big.Int, x *big.Int) int {
	v := new(big.Int)
	for i := len(g) - 1; i >= 0; i-- {
		v.Mul(v, x)
		v.Add(v, g[i])
	}
	return v.Sign()
}

// shift returns the coefficients of g(x + a), by repeated synthetic division.
func shift(g []*big.Int, a *big.Int) []*big.Int {
	h := make([]*big.Int, len(g))
	for i, c := range g {
		h[i] = new(big.Int).Set(c)
	}
	t := new(big.Int)
	for i := 0; i < len(h); i++ {
		for j := len(h) - 2; j >= i; j-- {
			h[j].Add(h[j], t.Mul(a, h[j+1]))
		}
	}
	return h
}

// Convergents returns the numerators and denominators of the convergents
// p_n/q_n = [a_0; a_1, ..., a_n].
func Convergents(a []*big.Int) (p, q []*big.Int) {
	p0, p1 := big.NewInt(0), big.NewInt(1)
	q0, q1 := big.NewInt(1), big.NewInt(0)
	for _, x := range a {
		p0, p1 = p1, new(big.Int).Add(new(big.Int).Mul(x, p1), p0)
		q0, q1 = q1, new(big.Int).Add(new(big.Int).Mul(x, q1), q0)
		p = append(p, p1)
		q = append(q, q1)
	}
	return p, q
}

// Exponent returns the exponent e with |alpha - p/q| = q^(-e), where alpha is
// given by a fraction P/Q that is much closer to alpha than p/q.
func Exponent(p, q, P, Q *big.Int) float64 {
	d := new(big.Rat).Sub(new(big.Rat).SetFrac(P, Q), new(big.Rat).SetFrac(p, q))
	return -logRat(d.Abs(d)) / logInt(q)
}

func logInt(x *big.Int) float64 {
	f, _ := new(big.Float).SetInt(x).Float64()
	if !math.IsInf(f, 0) {
		return math.Log(f)
	}
	s := x.BitLen() - 900
	f, _ = new(big.Float).SetInt(new(big.Int).Rsh(x, uint(s))).Float64()
	return math.Log(f) + float64(s)*math.Ln2
}

func logRat(x *big.Rat) float64 { return logInt(x.Num()) - logInt(x.Denom()) }
