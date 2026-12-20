package ecfp

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T1/factor"
	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// ErrNoMultiple is returned when no M in the Hasse interval has MP = O, which
// happens only when the point is not on the curve or p is not prime.
var ErrNoMultiple = errors.New("ecfp: no multiple of the point in the Hasse interval")

// Over is the curve over F_p, with the arithmetic of package ellcurve.
func (c Curve) Over(p int64) *ellcurve.Curve[*big.Int] {
	return ellcurve.NewFp(p, c.A1, c.A2, c.A3, c.A4, c.A6)
}

// Hasse returns the interval [p + 1 - W, p + 1 + W] with W = floor(2 sqrt p),
// which holds #E(F_p) by Hasse's bound.
func Hasse(p int64) (lo, hi int64) {
	w := isqrt(4 * p)
	return p + 1 - w, p + 1 + w
}

func isqrt(n int64) int64 {
	r := int64(0)
	for (r+1)*(r+1) <= n {
		r++
	}
	return r
}

func key(P ellcurve.Point[*big.Int]) string {
	if P.Inf {
		return "O"
	}
	return P.X.String() + "," + P.Y.String()
}

// region order
// Multiple finds M in the Hasse interval with MP = O. It stores the baby
// steps jP for 0 <= j < m, with m^2 >= 2W + 1, and walks the giant steps
// Q = (p + 1 - W + km)P for 0 <= k < m until -Q is a baby step jP. Then
// (p + 1 - W + km + j)P = O. It uses about 2m additions and two products.
func Multiple(E *ellcurve.Curve[*big.Int], p int64, P ellcurve.Point[*big.Int]) (int64, error) {
	lo, hi := Hasse(p)
	m := isqrt(hi - lo)
	if m*m < hi-lo+1 {
		m++
	}
	baby := map[string]int64{}
	R := E.O()
	for j := range m {
		if _, ok := baby[key(R)]; !ok {
			baby[key(R)] = j
		}
		var err error
		if R, err = E.Add(R, P); err != nil {
			return 0, err
		}
	}
	Q, err := E.Mul(lo, P)
	if err != nil {
		return 0, err
	}
	G, err := E.Mul(m, P)
	if err != nil {
		return 0, err
	}
	for k := range m {
		if j, ok := baby[key(E.Neg(Q))]; ok {
			return lo + k*m + j, nil
		}
		if Q, err = E.Add(Q, G); err != nil {
			return 0, err
		}
	}
	return 0, ErrNoMultiple
}

// Order is the order of P: it takes a multiple M from Multiple and divides
// out each prime l of M while (M/l)P is still O.
func Order(E *ellcurve.Curve[*big.Int], p int64, P ellcurve.Point[*big.Int]) (int64, error) {
	M, err := Multiple(E, p, P)
	if err != nil {
		return 0, err
	}
	for _, l := range factor.Factor(uint64(M)) {
		R, err := E.Mul(M/int64(l), P)
		if err != nil {
			return 0, err
		}
		if R.Inf {
			M /= int64(l)
		}
	}
	return M, nil
}

// endregion
