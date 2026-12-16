// Package zeta computes the gamma function of a complex variable by the
// Lanczos approximation with the reflection formula (alg:gz-lanczos), and the
// Riemann zeta function by the alternating series with the acceleration of
// Borwein (alg:gz-zeta), as in N5 Chapter 12. With the Hardy Z function it
// locates the first zeros of zeta on the critical line.
package zeta

import (
	"math"
	"math/cmplx"
)

// The Lanczos coefficients for g = 7 and nine terms.
var lanczos = [...]float64{
	0.99999999999980993,
	676.5203681218851,
	-1259.1392167224028,
	771.32342877765313,
	-176.61502916214059,
	12.507343278686905,
	-0.13857109526572012,
	9.9843695780195716e-6,
	1.5056327351493116e-7,
}

const lanczosG = 7.0

// Gamma returns Γ(z) for z not an integer n <= 0. For Re z >= 1/2 it uses the
// Lanczos series; for Re z < 1/2 it uses Γ(z)Γ(1 - z) = π/sin(πz).
func Gamma(z complex128) complex128 {
	// region reflection
	if real(z) < 0.5 {
		return complex(math.Pi, 0) / (cmplx.Sin(complex(math.Pi, 0)*z) * Gamma(1-z))
	}
	// endregion
	// region lanczos
	z -= 1
	x := complex(lanczos[0], 0)
	for i := 1; i < len(lanczos); i++ {
		x += complex(lanczos[i], 0) / (z + complex(float64(i), 0))
	}
	t := z + complex(lanczosG+0.5, 0)
	return complex(math.Sqrt(2*math.Pi), 0) * cmplx.Pow(t, z+0.5) * cmplx.Exp(-t) * x
	// endregion
}

// weights returns d_0, ..., d_n of Borwein's method, where
// d_k = n sum_{i=0}^{k} (n + i - 1)! 4^i / ((n - i)! (2i)!).
func weights(n int) []float64 {
	d := make([]float64, n+1)
	term, sum := 1.0, 0.0 // the term i = 0 is n (n-1)!/n! = 1
	for i := 0; i <= n; i++ {
		if i > 0 {
			// the ratio of the term i to the term i - 1
			term *= float64(n+i-1) * 4 * float64(n-i+1) / (float64(2*i) * float64(2*i-1))
		}
		sum += term
		d[i] = sum
	}
	return d
}

// Eta returns the alternating sum η(s) = sum_{k>=1} (-1)^{k+1} k^{-s},
// accelerated by Borwein's weights with n terms. The error is at most about
// 3 (3 + √8)^{-n} (1 + 2|Im s|) e^{π|Im s|/2} for Re s >= 1/2.
func Eta(s complex128, n int) complex128 {
	// region eta
	d := weights(n)
	var sum complex128
	for k := 0; k < n; k++ {
		e := complex((d[n]-d[k])/d[n], 0)
		if k%2 == 1 {
			e = -e
		}
		sum += e * cmplx.Pow(complex(float64(k+1), 0), -s)
	}
	return sum
	// endregion
}

// Zeta returns ζ(s) for s != 1. For Re s >= 1/2 it divides η(s) by
// 1 - 2^{1-s}; for Re s < 1/2 it uses the functional equation
// ζ(s) = 2^s π^{s-1} sin(πs/2) Γ(1 - s) ζ(1 - s). At the points where
// 1 - 2^{1-s} = 0 with s != 1 the division fails; they lie on Re s = 1.
func Zeta(s complex128, n int) complex128 {
	if real(s) < 0.5 {
		f := cmplx.Pow(2, s) * cmplx.Pow(complex(math.Pi, 0), s-1) *
			cmplx.Sin(complex(math.Pi/2, 0)*s) * Gamma(1-s)
		return f * Zeta(1-s, n)
	}
	return Eta(s, n) / (1 - cmplx.Pow(2, 1-s))
}

// HardyZ returns Z(t) = e^{iθ(t)} ζ(1/2 + it), which is real for real t,
// where e^{iθ(t)} = π^{-it/2} Γ(1/4 + it/2)/|Γ(1/4 + it/2)|.
func HardyZ(t float64, n int) float64 {
	g := Gamma(complex(0.25, t/2))
	phase := g / complex(cmplx.Abs(g), 0) * cmplx.Exp(complex(0, -t/2*math.Log(math.Pi)))
	return real(phase * Zeta(complex(0.5, t), n))
}

// CriticalZeros returns the points of [t0, t1] where Z changes sign on a grid
// of step h, each refined by 50 bisections.
func CriticalZeros(t0, t1, h float64, n int) []float64 {
	var zs []float64
	a, fa := t0, HardyZ(t0, n)
	for b := t0 + h; b <= t1; b += h {
		fb := HardyZ(b, n)
		if fa*fb < 0 {
			lo, hi, flo := a, b, fa
			for i := 0; i < 50; i++ {
				m := (lo + hi) / 2
				fm := HardyZ(m, n)
				if flo*fm <= 0 {
					hi = m
				} else {
					lo, flo = m, fm
				}
			}
			zs = append(zs, (lo+hi)/2)
		}
		a, fa = b, fb
	}
	return zs
}
