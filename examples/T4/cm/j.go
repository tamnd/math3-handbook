package cm

import (
	"errors"
	"math/big"
)

// nTerms is the number of terms of the q-expansion used. For a reduced form,
// |q| <= e^(-pi sqrt 3) < 0.0044, and c_n |q|^n < 2^(-400) for n >= 80.
const nTerms = 90

// JCoefficients returns c_{-1}, c_0, c_1, ..., c_{n-2}, the coefficients of
// j = 1/q + 744 + 196884 q + ..., from j = E_4^3 / (q prod (1 - q^n)^24).
func JCoefficients(n int) []*big.Int {
	sigma := func(m, k int) *big.Int {
		s := new(big.Int)
		for d := 1; d <= m; d++ {
			if m%d == 0 {
				s.Add(s, new(big.Int).Exp(big.NewInt(int64(d)), big.NewInt(int64(k)), nil))
			}
		}
		return s
	}
	mul := func(x, y []*big.Int) []*big.Int {
		z := make([]*big.Int, n)
		for i := range z {
			z[i] = new(big.Int)
			for k := 0; k <= i; k++ {
				z[i].Add(z[i], new(big.Int).Mul(x[k], y[i-k]))
			}
		}
		return z
	}
	e4 := make([]*big.Int, n) // E_4 = 1 + 240 sum sigma_3(m) q^m
	e4[0] = big.NewInt(1)
	for m := 1; m < n; m++ {
		e4[m] = new(big.Int).Mul(big.NewInt(240), sigma(m, 3))
	}
	// F = prod (1 - q^m)^(-24) satisfies m f_m = 24 sum_{k=1}^m sigma_1(k) f_{m-k}.
	f := make([]*big.Int, n)
	f[0] = big.NewInt(1)
	for m := 1; m < n; m++ {
		s := new(big.Int)
		for k := 1; k <= m; k++ {
			s.Add(s, new(big.Int).Mul(sigma(k, 1), f[m-k]))
		}
		f[m] = s.Div(s.Mul(s, big.NewInt(24)), big.NewInt(int64(m)))
	}
	return mul(mul(mul(e4, e4), e4), f)
}

// ErrNotReduced reports a form that J does not accept.
var ErrNotReduced = errors.New("cm: J needs a reduced positive definite form")

// region j
// J returns j(tau_f) for a reduced form f by the q-expansion, with prec bits.
func J(f Form, prec uint) (Complex, error) {
	if f.A <= 0 || Reduce(f) != f {
		return Complex{}, ErrNotReduced
	}
	w := prec + 64 // guard bits
	p := pi(w)
	r := newF(w).Sqrt(newF(w).SetInt64(-f.Disc()))
	r.Quo(r.Mul(r, p), newF(w).SetInt64(f.A))
	r.Quo(newF(w).SetInt64(1), expPos(r, w)) // |q|
	theta := newF(w).Quo(newF(w).Mul(p, newF(w).SetInt64(-f.B)), newF(w).SetInt64(f.A))
	c, s := cosSin(theta, w)
	q := Complex{newF(w).Mul(r, c), newF(w).Mul(r, s)}
	coef := JCoefficients(nTerms)
	sum := cInv(q, w) // the term 1/q
	sum.Re.Add(sum.Re, newF(w).SetInt(coef[1]))
	qn := q
	for n := 2; n < nTerms; n++ {
		sum = cAdd(sum, cScale(qn, newF(w).SetInt(coef[n]), w), w)
		qn = cMul(qn, q, w)
	}
	return Complex{newF(prec).Set(sum.Re), newF(prec).Set(sum.Im)}, nil
}

// endregion
