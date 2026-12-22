package zeta

import (
	"math"
	"math/cmplx"
)

// StirlingMain returns (z - 1/2) log z - z + log(2π)/2, the main term of thm:anzf-stirling for log Γ(z), with the
// principal value of log z.
func StirlingMain(z complex128) complex128 {
	return (z-0.5)*cmplx.Log(z) - z + complex(math.Log(2*math.Pi)/2, 0)
}

// LogGamma returns the holomorphic logarithm of Γ on the plane without (-∞, 0] that is real for z > 0. It moves z to
// the right with Γ(z+1) = zΓ(z) and then uses Stirling's formula with ten terms of the series in 1/z.
func LogGamma(z complex128) complex128 {
	// region loggamma
	var shift complex128
	for real(z) < 12 {
		shift += cmplx.Log(z)
		z++
	}
	sum, p := StirlingMain(z), 1/z
	for k := 1; k <= 10; k++ {
		sum += complex(Bernoulli(2*k)/float64(2*k*(2*k-1)), 0) * p
		p /= z * z
	}
	return sum - shift
	// endregion
}

// Gamma returns Γ(z) for z not in (-∞, 0].
func Gamma(z complex128) complex128 { return cmplx.Exp(LogGamma(z)) }

// Factor returns X(s) with ζ(s) = X(s)ζ(1 - s), for s not in {1, 3, 5, ...}.
func Factor(s complex128) complex128 {
	switch {
	case math.Abs(imag(s)) >= 1:
		return cmplx.Exp((s-0.5)*complex(math.Log(math.Pi), 0) + LogGamma((1-s)/2) - LogGamma(s/2))
	case real(s) > 0.5:
		return 1 / Factor(1-s)
	}
	return 2 * Power(2*math.Pi, 1-s) * cmplx.Sin(s*complex(math.Pi/2, 0)) * Gamma(1-s)
}

// Xi returns Riemann's function ξ(s) = s(s-1)/2 · π^{-s/2} Γ(s/2) ζ(s).
func Xi(s complex128) complex128 {
	if real(s) < 0.5 {
		s = 1 - s
	}
	if s == 1 {
		return 0.5
	}
	return (s - 1) * Zeta(s) * cmplx.Exp(LogGamma(s/2+1)-s*complex(math.Log(math.Pi)/2, 0))
}
