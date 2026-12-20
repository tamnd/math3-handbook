package torus

import (
	"math"
	"math/cmplx"
)

// reduce returns a basis (w1, w2) of the same lattice with tau = w2/w1 in
// the fundamental domain |Re tau| <= 1/2, |tau| >= 1, by the moves
// tau -> tau - n and tau -> -1/tau.
func reduce(w1, w2 complex128) (complex128, complex128) {
	if imag(w2/w1) < 0 {
		w2 = -w2
	}
	for range 100 {
		n := math.Round(real(w2 / w1))
		w2 -= complex(n, 0) * w1
		if cmplx.Abs(w2) >= cmplx.Abs(w1) {
			break
		}
		w1, w2 = w2, -w1
	}
	return w1, w2
}

// sigma returns the sum of d^k over the divisors d of n.
func sigma(n, k int) float64 {
	s := 0.0
	for d := 1; d <= n; d++ {
		if n%d == 0 {
			s += math.Pow(float64(d), float64(k))
		}
	}
	return s
}

// region lattice
// LatticeInvariants returns g2 and g3 of the lattice Z w1 + Z w2. With
// tau = w2/w1 reduced and q = exp(2 pi i tau), it sums the q-series
// g2 = (2 pi/w1)^4 (1 + 240 sum sigma_3(n) q^n)/12 and
// g3 = (2 pi/w1)^6 (1 - 504 sum sigma_5(n) q^n)/216.
func LatticeInvariants(w1, w2 complex128) (g2, g3 complex128) {
	w1, w2 = reduce(w1, w2)
	q := cmplx.Exp(2i * math.Pi * w2 / w1) // |q| <= exp(-pi sqrt(3)) < 0.005
	var s3, s5 complex128
	qn := complex(1, 0)
	for n := 1; n < 100; n++ {
		qn *= q
		t := cmplx.Abs(qn) * math.Pow(float64(n), 6)
		if t < 1e-18 {
			break
		}
		s3 += complex(sigma(n, 3), 0) * qn
		s5 += complex(sigma(n, 5), 0) * qn
	}
	a := 2 * math.Pi / w1
	a2 := a * a
	g2 = a2 * a2 * (1 + 240*s3) / 12
	g3 = a2 * a2 * a2 * (1 - 504*s5) / 216
	return g2, g3
}

// endregion
