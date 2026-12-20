package cm

import (
	"errors"
	"math/big"
)

// ErrPrecision reports a product whose coefficients are not near integers.
var ErrPrecision = errors.New("cm: coefficients not within 1/4 of integers; raise the precision")

// region hilbert
// Hilbert returns the coefficients h_0, ..., h_k of the Hilbert class
// polynomial H_d(x) = h_0 + h_1 x + ... + x^k, k = h(d), as the product of
// x - j(tau_f) over the reduced forms f, rounded to integers.
func Hilbert(d int64, prec uint) ([]*big.Int, error) {
	fs, err := ReducedForms(d)
	if err != nil {
		return nil, err
	}
	zero := func() Complex { return Complex{newF(prec), newF(prec)} }
	poly := []Complex{{newF(prec).SetInt64(1), newF(prec)}} // the constant 1
	for _, f := range fs {
		j, err := J(f, prec)
		if err != nil {
			return nil, err
		}
		minusJ := Complex{newF(prec).Neg(j.Re), newF(prec).Neg(j.Im)}
		next := make([]Complex, len(poly)+1)
		next[0] = zero()
		for i, c := range poly { // next = poly * (x - j)
			next[i+1] = c
			next[i] = cAdd(next[i], cMul(c, minusJ, prec), prec)
		}
		poly = next
	}
	quarter := big.NewFloat(0.25)
	out := make([]*big.Int, len(poly))
	for i, c := range poly {
		half := big.NewFloat(0.5)
		if c.Re.Sign() < 0 {
			half.Neg(half)
		}
		out[i], _ = newF(prec).Add(c.Re, half).Int(nil)
		diff := newF(prec).Sub(c.Re, newF(prec).SetInt(out[i]))
		if diff.Abs(diff).Cmp(quarter) > 0 || newF(prec).Abs(c.Im).Cmp(quarter) > 0 {
			return nil, ErrPrecision
		}
	}
	return out, nil
}

// endregion
