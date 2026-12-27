package rsa

import "math/big"

// Order returns the order of a modulo N by search: the least r >= 1 with
// a^r = 1 mod N. It gives up after limit products and then returns false. The
// search takes up to about N products, so it is for toy moduli only.
func Order(a, N *big.Int, limit int) (int, bool) {
	x := new(big.Int).Mod(a, N)
	y := new(big.Int).Set(x)
	for r := 1; r <= limit; r++ {
		if y.Cmp(one) == 0 {
			return r, true
		}
		y.Mul(y, x).Mod(y, N)
	}
	return 0, false
}

// region order-factoring

// FactorWithOrder makes one round of alg:rsac-order-factoring with the unit a:
// if the order r of a is even and y = a^(r/2) is not N - 1, it returns
// gcd(y - 1, N) and gcd(y + 1, N).
func FactorWithOrder(a, N *big.Int, limit int) (g1, g2 *big.Int, ok bool) {
	if g := new(big.Int).GCD(nil, nil, a, N); g.Cmp(one) > 0 {
		return g, new(big.Int).Div(N, g), true
	}
	r, found := Order(a, N, limit)
	if !found || r%2 != 0 {
		return nil, nil, false
	}
	y := new(big.Int).Exp(a, big.NewInt(int64(r/2)), N)
	if y.Cmp(new(big.Int).Sub(N, one)) == 0 {
		return nil, nil, false
	}
	g1 = new(big.Int).GCD(nil, nil, new(big.Int).Sub(y, one), N)
	g2 = new(big.Int).GCD(nil, nil, new(big.Int).Add(y, one), N)
	return g1, g2, true
}

// endregion
