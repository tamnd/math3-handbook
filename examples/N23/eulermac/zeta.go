package eulermac

import (
	"math"
	"math/cmplx"
)

// head returns Z_0(s), the first N-1 terms of the series with half of the term
// number N and the integral of the rest.
func head(s complex128, N int) complex128 {
	var z complex128
	for n := 1; n < N; n++ {
		z += cmplx.Exp(-s * complex(math.Log(float64(n)), 0))
	}
	p := cmplx.Exp(-s * complex(math.Log(float64(N)), 0))
	return z + p/2 + p*complex(float64(N), 0)/(s-1)
}

// first returns T_1(s).
func first(s complex128, N int) complex128 {
	return s / 12 * cmplx.Exp(-(s+1)*complex(math.Log(float64(N)), 0))
}

// ratio returns the quotient T_{m+2}(s) / T_{m+1}(s).
func ratio(s complex128, N, m int) complex128 {
	c := b2[m+2] / (b2[m+1] * float64(2*m+3) * float64(2*m+4) * float64(N) * float64(N))
	return complex(c, 0) * (s + complex(float64(2*m+1), 0)) * (s + complex(float64(2*m+2), 0))
}

// Zeta returns an approximation of zeta(s) for Re s > 0, s != 1, with a bound
// for its error that is at most eps. It uses at most J corrections, J <= 38.
func Zeta(s complex128, eps float64, J int) (complex128, float64) {
	N := int(math.Ceil((cmplx.Abs(s) + 2*float64(J)) / math.Pi))
	for ; ; N *= 2 {
		z, t := head(s, N), first(s, N)
		// region loop
		for m := 0; m <= J; m++ {
			k := float64(2*m + 1)
			bound := cmplx.Abs(s+complex(k, 0)) / (real(s) + k) * cmplx.Abs(t)
			if bound <= eps {
				return z, bound
			}
			z += t
			t *= ratio(s, N, m) // from T_{m+1} to T_{m+2}
		}
		// endregion
	}
}

// ZetaApprox returns Z_m(s) for the given N, and the bound for its error. The
// bound needs Re s > -2m-1.
func ZetaApprox(s complex128, N, m int) (z complex128, bound float64) {
	z, t := head(s, N), first(s, N)
	for j := 0; j < m; j++ {
		z += t
		t *= ratio(s, N, j)
	}
	k := float64(2*m + 1)
	return z, cmplx.Abs(s+complex(k, 0)) / (real(s) + k) * cmplx.Abs(t)
}
