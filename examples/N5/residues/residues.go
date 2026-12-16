// Package residues computes residues by the trapezoid rule on a small circle,
// and real integrals over the line both by the residue theorem and by direct
// quadrature, as in N5 Chapter 6 (alg:res-numeric). The two values of an
// integral check each other.
package residues

import (
	"math"
	"math/cmplx"
)

// Func is a complex function of a complex variable.
type Func func(z complex128) complex128

// Residue returns the trapezoid sum with n points for (1/(2 pi i)) times the
// integral of f over the circle C(a, rho). When f has an isolated singularity
// at a and no other singularity in the closed disc of radius rho about a, this
// is an approximation of Res(f, a). With w_k = rho e^{2 pi i k/n} the sum is
// (1/n) sum_k f(a + w_k) w_k.
func Residue(f Func, a complex128, rho float64, n int) complex128 {
	// region residue
	var s complex128
	for k := 0; k < n; k++ {
		w := cmplx.Rect(rho, 2*math.Pi*float64(k)/float64(n))
		s += f(a+w) * w
	}
	return s / complex(float64(n), 0)
	// endregion
}

// LineByResidues returns 2 pi i times the sum of the residues of f at the
// given poles, each residue computed by Residue with the radius rho and n
// points. For a rational function f with no real poles that decays like
// 1/x^2, and with the poles of the upper half plane, this is the integral of f
// over the real line (prop:res-rational).
func LineByResidues(f Func, poles []complex128, rho float64, n int) complex128 {
	// region line
	var s complex128
	for _, a := range poles {
		s += Residue(f, a, rho, n)
	}
	return complex(0, 2*math.Pi) * s
	// endregion
}

// Simpson returns the composite Simpson sum with m pieces (m is made even)
// for the integral of the real function g over [a, b].
func Simpson(g func(x float64) float64, a, b float64, m int) float64 {
	if m%2 == 1 {
		m++
	}
	h := (b - a) / float64(m)
	s := g(a) + g(b)
	for j := 1; j < m; j++ {
		if j%2 == 1 {
			s += 4 * g(a+float64(j)*h)
		} else {
			s += 2 * g(a+float64(j)*h)
		}
	}
	return s * h / 3
}

// RootsOfMinusOne returns the n roots of z^n = -1, e^{i pi (2k + 1)/n} for
// k = 0, ..., n - 1, the poles of 1/(1 + z^n).
func RootsOfMinusOne(n int) []complex128 {
	out := make([]complex128, n)
	for k := range out {
		out[k] = cmplx.Exp(complex(0, math.Pi*float64(2*k+1)/float64(n)))
	}
	return out
}

// UpperHalf returns the points of zs with a positive imaginary part.
func UpperHalf(zs []complex128) []complex128 {
	var out []complex128
	for _, z := range zs {
		if imag(z) > 0 {
			out = append(out, z)
		}
	}
	return out
}
