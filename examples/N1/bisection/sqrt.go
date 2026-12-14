// Package bisection holds the bisection examples of N1.
package bisection

import "math/big"

// SqrtBisect runs bisection on exact rationals for the square root of x.
// It starts from [a, b] with a*a < x <= b*b and halves the interval n times.
// It returns the n+1 intervals [a_k, b_k], each as a pair {a_k, b_k};
// each holds the square root of x and is half as long as the one before.
func SqrtBisect(x, a, b *big.Rat, n int) [][2]*big.Rat {
	two := big.NewRat(2, 1)
	// region bisect
	lo, hi := new(big.Rat).Set(a), new(big.Rat).Set(b)
	out := [][2]*big.Rat{{lo, hi}}
	for k := 0; k < n; k++ {
		m := new(big.Rat).Add(lo, hi)
		m.Quo(m, two) // the midpoint
		sq := new(big.Rat).Mul(m, m)
		if sq.Cmp(x) < 0 {
			lo = m // m*m < x: the root lies to the right of m
		} else {
			hi = m // m*m >= x: the root is m or lies to its left
		}
		out = append(out, [2]*big.Rat{lo, hi})
	}
	return out
	// endregion
}

// SqrtDigits returns the square root of the integer x >= 1, rounded to d
// decimal places. It bisects [0, x] until the interval is shorter than
// 10^-(d+2). The rounding of the left end is then the rounding of the root,
// unless the root lies within 10^-(d+2) of a point where the rounding changes.
func SqrtDigits(x int64, d int) string {
	xr := big.NewRat(x, 1)
	tol := new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Exp(big.NewInt(10), big.NewInt(int64(d+2)), nil))
	lo, hi := big.NewRat(0, 1), big.NewRat(x, 1)
	if x == 1 {
		return big.NewRat(1, 1).FloatString(d)
	}
	for {
		w := new(big.Rat).Sub(hi, lo)
		if w.Cmp(tol) < 0 {
			return lo.FloatString(d)
		}
		iv := SqrtBisect(xr, lo, hi, 1)
		lo, hi = iv[1][0], iv[1][1]
	}
}
