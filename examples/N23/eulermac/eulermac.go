// Package eulermac computes sums, the zeta function and the logarithm of the
// gamma function by the methods of volume N23, Chapter 2. Each approximation
// comes with a bound for its error. The bounds do not include rounding.
//
// Corrected is the Euler-Maclaurin formula for a sum of a real function. Zeta
// is Algorithm alg:eums-zeta, and ZetaApprox is Z_m(s) for given N and m.
// LogGamma shifts the argument to the right and then uses the Stirling series.
// StirlingSum gives the partial sums of this series with many digits.
//
// LogGamma returns the holomorphic logarithm, which is real for z > 0. It is
// not the principal logarithm of the gamma function.
package eulermac

import (
	"math"
	"math/big"
)

// maxJ is the largest number of corrections in the functions for float64.
const maxJ = 40

// b2 holds B_0, B_2, B_4, ... as floating point numbers.
var b2 = func() []float64 {
	b := make([]float64, maxJ+3)
	for j, r := range Bernoulli(2 * (len(b) - 1)) {
		if j%2 == 0 {
			b[j/2], _ = r.Float64()
		}
	}
	return b
}()

// Bernoulli returns the Bernoulli numbers B_0, ..., B_n with B_1 = -1/2. It
// uses the recursion sum_{k<=m} binom(m+1, k) B_k = 0 for m >= 1.
func Bernoulli(n int) []*big.Rat {
	b := []*big.Rat{big.NewRat(1, 1)}
	for m := 1; m <= n; m++ {
		s := new(big.Rat)
		for k, bk := range b {
			c := new(big.Rat).SetInt(new(big.Int).Binomial(int64(m+1), int64(k)))
			s.Add(s, c.Mul(c, bk))
		}
		b = append(b, s.Mul(s, big.NewRat(-1, int64(m+1))))
	}
	return b
}

// Corrected returns an approximation of f(a) + f(a+1) + ... + f(b) from the
// integral of f over [a, b] and the derivatives f', f”', f^(5), ... in odd.
// All but the last one give corrections. The last one gives the first omitted
// term, and this is the bound if the derivatives of even order 2m+2 and 2m+4
// have the same constant sign on [a, b].
func Corrected(f func(float64) float64, integral float64, odd []func(float64) float64, a, b float64) (sum, bound float64) {
	sum = integral + (f(a)+f(b))/2
	factorial := 1.0
	for i, d := range odd {
		j := i + 1
		factorial *= float64(2*j-1) * float64(2*j)
		t := b2[j] / factorial * (d(b) - d(a))
		if j == len(odd) {
			return sum, math.Abs(t)
		}
		sum += t
	}
	return sum, math.Inf(1)
}
