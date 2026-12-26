package eulermac

import (
	"math"
	"math/big"
	"math/cmplx"
)

// LogGamma returns Log Gamma(z) for z outside (-inf, 0], and a bound for the
// error of the Stirling series with seven terms. It first shifts z to the right
// until the real part is at least 8.
func LogGamma(z complex128) (w complex128, bound float64) {
	for real(z) < 8 {
		w -= cmplx.Log(z)
		z++
	}
	w += (z-0.5)*cmplx.Log(z) - z + complex(0.5*math.Log(2*math.Pi), 0)
	const m = 8
	p := 1 / z
	for j := 1; j < m; j++ {
		w += complex(b2[j]/float64(2*j*(2*j-1)), 0) * p
		p /= z * z
	}
	sec := 1 / math.Cos(cmplx.Phase(z)/2)
	return w, math.Abs(b2[m]) / (2 * m * (2*m - 1)) * cmplx.Abs(p) * math.Pow(sec, 2*m)
}

// StirlingTerm returns the term B_{2j} / (2j (2j-1) x^{2j-1}) as a fraction.
func StirlingTerm(b []*big.Rat, x int64, j int) *big.Rat {
	p := new(big.Int).Exp(big.NewInt(x), big.NewInt(int64(2*j-1)), nil)
	p.Mul(p, big.NewInt(int64(2*j*(2*j-1))))
	return new(big.Rat).Quo(b[2*j], new(big.Rat).SetInt(p))
}

// StirlingSum returns the sum of the first n terms at the positive integer x.
func StirlingSum(x int64, n int) *big.Rat {
	b, s := Bernoulli(2*n), new(big.Rat)
	for j := 1; j <= n; j++ {
		s.Add(s, StirlingTerm(b, x, j))
	}
	return s
}
