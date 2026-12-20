package ecc

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

var one = big.NewInt(1)

// region ecm
// ECMCurve runs Lenstra's method on y^2 = x^3 + ax + b over Z/nZ, with b
// chosen so that P = (x0, y0) lies on the curve. It computes Q = k!P for
// k = 2, ..., bound and stops when a denominator d has gcd(d, n) > 1. It
// returns a proper factor of n and the k where it appeared, or nil when
// the bound is reached or the gcd is n itself.
func ECMCurve(n *big.Int, a, x0, y0 int64, bound int) (*big.Int, int) {
	m := ellcurve.ModBig(n)
	x, y := m.Int(x0), m.Int(y0)
	b := m.Sub(m.Mul(y, y), m.Add(m.Mul(m.Mul(x, x), x), m.Mul(m.Int(a), x)))
	E := ellcurve.Short(m, m.Int(a), b)
	Q := E.Point(x, y)
	for k := 2; k <= bound; k++ {
		var err error
		Q, _, _, err = DoubleAdd(E, big.NewInt(int64(k)), Q)
		var bad *ellcurve.NotInvertibleError
		if errors.As(err, &bad) {
			if bad.Factor.Cmp(n) == 0 {
				return nil, k // every prime of n at once: try another curve
			}
			return bad.Factor, k
		}
		if Q.Inf {
			return nil, k
		}
	}
	return nil, bound
}

// endregion

// ECM tries the curves y^2 = x^3 + ax + 1 with the point (0, 1), for
// a = 1, 2, ..., curves, each with the given bound. The values of a stand
// in for random choices and make the runs reproducible. It returns a
// proper factor of n, the curve a that found it and the step k, or nil.
func ECM(n *big.Int, bound, curves int) (*big.Int, int, int) {
	four, twentySeven := big.NewInt(4), big.NewInt(27)
	for a := 1; a <= curves; a++ {
		// a curve singular modulo some prime p of n is skipped unless the
		// discriminant 4a^3 + 27 already gives a factor
		disc := new(big.Int).Mul(four, big.NewInt(int64(a*a*a)))
		disc.Add(disc, twentySeven)
		if g := new(big.Int).GCD(nil, nil, disc, n); g.Cmp(one) != 0 {
			if g.Cmp(n) != 0 {
				return g, a, 0
			}
			continue
		}
		if f, k := ECMCurve(n, int64(a), 0, 1, bound); f != nil {
			return f, a, k
		}
	}
	return nil, 0, 0
}
