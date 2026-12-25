package logarithms

import "math/big"

// Quotients returns the partial quotients that all numbers of the interval
// share, for a positive x.
func Quotients(x Iv) []*big.Int {
	var a []*big.Int
	n1, d1, n2, d2 := x.Lo, one, x.Hi, one
	for d1.Sign() > 0 && d2.Sign() > 0 {
		q1, r1 := new(big.Int).QuoRem(n1, d1, new(big.Int))
		q2, r2 := new(big.Int).QuoRem(n2, d2, new(big.Int))
		if q1.Cmp(q2) != 0 {
			break
		}
		a = append(a, q1)
		n1, d1, n2, d2 = d1, r1, d2, r2
	}
	return a
}

// Denominator returns the first denominator of a convergent of x that is
// greater than the bound.
func Denominator(x Iv, bound *big.Int) *big.Int {
	// q0 and q1 are the last two denominators, q_(-1) = 0 and q_(-2) = 1.
	q0, q1 := new(big.Int), big.NewInt(1)
	for _, a := range Quotients(x) {
		q0, q1 = new(big.Int).Add(new(big.Int).Mul(a, q0), q1), q0
		if q0.Cmp(bound) > 0 {
			return q0
		}
	}
	panic("logarithms: not enough partial quotients")
}

// region reduce

// Reduce returns a number n0. For n0 < n <= m there are no integers k with
// |n tau - k + nu| < A B^(-n). It fails if the number eps is not positive.
func Reduce(tau, nu Iv, m, q *big.Int, a, logB Iv) (n0 int64, eps Iv, ok bool) {
	eps = Dist(nu.Times(q)).Sub(Dist(tau.Times(q)).Times(m))
	if !eps.Positive() {
		return 0, eps, false
	}
	x := a.Times(q).Div(eps).Log().Div(logB)
	return ceilDiv(x.Hi, one).Int64() - 1, eps, true
}

// endregion

// Matveev returns the constant 1.4 * 30^(n+3) * n^4.5 * d^2 * (1 + log d) *
// A_1 ... A_n of the theorem for a real field of degree d.
func Matveev(d int64, a ...Iv) Iv {
	n := int64(len(a))
	c := Frac(14, 10)
	for i := int64(0); i < n+3; i++ {
		c = c.Mul(Int(30))
	}
	c = c.Mul(Int(n * n * n * n)).Mul(Int(n).Sqrt())
	c = c.Mul(Int(d * d)).Mul(Int(1).Add(Int(d).Log()))
	for _, x := range a {
		c = c.Mul(x)
	}
	return c
}

// FirstBound says that n*s <= t + c*(1 + log n) is impossible for every
// real n >= m. The left side minus the right side increases for n >= c/s.
func FirstBound(s, t, c Iv, m *big.Int) bool {
	x := Iv{new(big.Int).Mul(m, one), new(big.Int).Mul(m, one)}
	right := t.Add(c.Mul(Int(1).Add(x.Log())))
	return right.Less(x.Mul(s)) && c.Less(x.Mul(s))
}
