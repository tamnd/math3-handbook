// Package height computes heights on elliptic curves over the rationals: the
// height of a rational number, the naive height of a point, the canonical
// height as the limit of h(2^n P)/4^n, and the map alpha of the descent by
// 2-isogeny on y^2 = x^3 + ax^2 + bx.
//
// This is the package of T4, Chapter 4. The points and their sums come from
// the package ellcurve of Chapter 2:
//
//	E := ellcurve.NewQ(0, 0, 1, -1, 0)   // y^2 + y = x^3 - x
//	P := E.PointInt(0, 0)
//	Q, _ := E.Mul(5, P)                  // (1/4, -5/8)
//	h := height.Naive(Q)                 // log 4
//	hs, _ := height.Canonical(E, P, 12)  // h(2^n P)/4^n, near 0.0511
package height

import (
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// LogAbs is log |n| for a nonzero integer n, also when n has more bits than a
// float64 can hold.
func LogAbs(n *big.Int) float64 {
	k := n.BitLen()
	if k <= 1000 {
		f, _ := new(big.Float).SetInt(n).Float64()
		return math.Log(math.Abs(f))
	}
	top := new(big.Int).Rsh(new(big.Int).Abs(n), uint(k-60))
	f, _ := new(big.Float).SetInt(top).Float64()
	return math.Log(f) + float64(k-60)*math.Ln2
}

// region naive
// Height is h(r) = log max(|p|, q) for r = p/q in lowest terms, q > 0.
func Height(r *big.Rat) float64 {
	p, q := new(big.Int).Abs(r.Num()), r.Denom() // big.Rat keeps p/q reduced
	if p.Cmp(q) > 0 {
		return LogAbs(p)
	}
	return LogAbs(q)
}

// Naive is the naive height h(P) = h(x(P)), with h(O) = 0.
func Naive(P ellcurve.Point[*big.Rat]) float64 {
	if P.Inf {
		return 0
	}
	return Height(P.X)
}

// endregion
