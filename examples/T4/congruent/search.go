package congruent

import "math/big"

// divisors returns the positive divisors of n >= 1.
func divisors(n int64) []int64 {
	var ds []int64
	for d := int64(1); d <= n; d++ {
		if n%d == 0 {
			ds = append(ds, d)
		}
	}
	return ds
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// region search
// Search looks for a point (x, y) of E_n with y > 0, for squarefree n. It
// writes x = d u^2/t^2 with d a divisor of n up to sign, u, t >= 1 coprime,
// and tries the pairs with max(u, t) = 1, 2, ..., bound in turn. Then
// x^3 - n^2 x = d u^2 (d u^2 - n t^2)(d u^2 + n t^2)/t^6, so (x, y) is a point
// exactly when s = d (d u^2 - n t^2)(d u^2 + n t^2) is a square, and then
// y = u sqrt(s)/t^3. It reports false when the range has no point, which
// proves nothing.
func Search(n, bound int64) (x, y *big.Rat, ok bool) {
	var ds []int64
	for _, d := range divisors(n) {
		ds = append(ds, d, -d)
	}
	N := big.NewInt(n)
	for h := int64(1); h <= bound; h++ {
		for t := int64(1); t <= h; t++ {
			for u := int64(1); u <= h; u++ {
				if (u != h && t != h) || gcd(u, t) != 1 {
					continue
				}
				U, T := big.NewInt(u), big.NewInt(t)
				U2, T2 := new(big.Int).Mul(U, U), new(big.Int).Mul(T, T)
				nt2 := new(big.Int).Mul(N, T2)
				for _, d := range ds {
					D := big.NewInt(d)
					du2 := new(big.Int).Mul(D, U2)
					minus, plus := new(big.Int).Sub(du2, nt2), new(big.Int).Add(du2, nt2)
					if minus.Sign() == 0 || plus.Sign() == 0 {
						continue // x = n or x = -n
					}
					s := new(big.Int).Mul(D, minus)
					s.Mul(s, plus)
					if s.Sign() <= 0 {
						continue
					}
					r := new(big.Int).Sqrt(s)
					if new(big.Int).Mul(r, r).Cmp(s) != 0 {
						continue
					}
					x = new(big.Rat).SetFrac(du2, T2)
					y = new(big.Rat).SetFrac(new(big.Int).Mul(U, r), new(big.Int).Mul(T2, T))
					return x, y, true
				}
			}
		}
	}
	return nil, nil, false
}

// endregion
