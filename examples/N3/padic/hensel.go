package padic

import (
	"errors"
	"math/big"
)

// SqrtLift lifts a square root of a modulo an odd prime p to square roots
// modulo p^2, ..., p^k, as in N3 Chapter 3 (alg:cmpl-hensel). It starts from
// x1 with x1^2 = a (mod p) and p not dividing 2 x1, and returns x_1, ..., x_k
// with x_j^2 = a (mod p^j), 0 <= x_j < p^j and x_(j+1) = x_j (mod p^j).
func SqrtLift(a *big.Int, x1 int64, p int64, k int) ([]*big.Int, error) {
	P := big.NewInt(p)
	if p == 2 || !P.ProbablyPrime(20) {
		return nil, errors.New("padic: p must be an odd prime")
	}
	x := new(big.Int).Mod(big.NewInt(x1), P)
	if x.Sign() == 0 {
		return nil, errors.New("padic: p divides x1")
	}
	r := new(big.Int).Sub(new(big.Int).Mul(x, x), a)
	if new(big.Int).Mod(r, P).Sign() != 0 {
		return nil, errors.New("padic: x1 is not a square root of a modulo p")
	}
	out := []*big.Int{new(big.Int).Set(x)}
	pj := new(big.Int).Set(P) // p^j
	c, t, inv := new(big.Int), new(big.Int), new(big.Int)
	for j := 1; j < k; j++ {
		// region lift
		// x^2 - a = p^j c; find t with x + t p^j a root modulo p^(j+1).
		c.Mul(x, x).Sub(c, a).Quo(c, pj)
		inv.ModInverse(t.Lsh(x, 1), P) // the inverse of 2x modulo p
		t.Mul(c, inv).Neg(t).Mod(t, P) // t = -c / (2x) modulo p
		x.Add(x, t.Mul(t, pj))
		pj.Mul(pj, P)
		// endregion
		out = append(out, new(big.Int).Set(x))
	}
	return out, nil
}

// Digits returns the first k digits of the integer x >= 0 in base p, the
// lowest digit first.
func Digits(x *big.Int, p int64, k int) []int64 {
	P := big.NewInt(p)
	m, r := new(big.Int).Set(x), new(big.Int)
	d := make([]int64, k)
	for i := range d {
		m.QuoRem(m, P, r)
		d[i] = r.Int64()
	}
	return d
}
