package simulate

import "math/big"

// Poly holds the coefficients a_0, ..., a_n of
// p(s) = a_0 s^n + a_1 s^(n-1) + ... + a_n.
type Poly []*big.Rat

// coef returns a_k, and 0 outside 0 <= k <= n.
func (p Poly) coef(k int) *big.Rat {
	if k < 0 || k >= len(p) {
		return new(big.Rat)
	}
	return p[k]
}

// RouthStep returns q = p - (a_0 / a_1) s O(s), the polynomial of Routh's
// step, where O(s) = a_1 s^(n-1) + a_3 s^(n-3) + ... . It needs a_1 != 0.
// region routh
func RouthStep(p Poly) Poly {
	c := new(big.Rat).Quo(p[0], p[1])
	q := make(Poly, len(p)-1)
	for j := 1; j < len(p); j++ {
		q[j-1] = new(big.Rat).Set(p[j])
		if j%2 == 0 {
			q[j-1].Sub(q[j-1], new(big.Rat).Mul(c, p.coef(j+1)))
		}
	}
	return q
}

// endregion routh

// Hurwitz reports whether p, with a_0 > 0, is a Hurwitz polynomial. It
// applies Routh's step until the degree is 0, and it also returns the
// second coefficients a_1 of the steps.
func Hurwitz(p Poly) (bool, []*big.Rat) {
	var seconds []*big.Rat
	for len(p) > 1 {
		seconds = append(seconds, p[1])
		if p[1].Sign() <= 0 {
			return false, seconds
		}
		p = RouthStep(p)
	}
	return true, seconds
}

// Minors returns the leading principal minors Delta_1, ..., Delta_n of the
// matrix of coefficients H(p), whose entry in row i and column j is a_(2j - i).
func Minors(p Poly) []*big.Rat {
	n := len(p) - 1
	out := make([]*big.Rat, n)
	for k := 1; k <= n; k++ {
		H := make([][]*big.Rat, k)
		for i := 1; i <= k; i++ {
			H[i-1] = make([]*big.Rat, k)
			for j := 1; j <= k; j++ {
				H[i-1][j-1] = new(big.Rat).Set(p.coef(2*j - i))
			}
		}
		out[k-1] = det(H)
	}
	return out
}

// det returns the determinant of a square matrix by exact elimination.
func det(H [][]*big.Rat) *big.Rat {
	k := len(H)
	d := big.NewRat(1, 1)
	for c := 0; c < k; c++ {
		r := c
		for r < k && H[r][c].Sign() == 0 {
			r++
		}
		if r == k {
			return new(big.Rat)
		}
		if r != c {
			H[r], H[c] = H[c], H[r]
			d.Neg(d)
		}
		d.Mul(d, H[c][c])
		for i := c + 1; i < k; i++ {
			f := new(big.Rat).Quo(H[i][c], H[c][c])
			for j := c; j < k; j++ {
				H[i][j].Sub(H[i][j], new(big.Rat).Mul(f, H[c][j]))
			}
		}
	}
	return d
}

// Ints turns integer coefficients into a Poly.
func Ints(a ...int64) Poly {
	p := make(Poly, len(a))
	for i, x := range a {
		p[i] = big.NewRat(x, 1)
	}
	return p
}
