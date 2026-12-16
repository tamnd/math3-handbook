// Package elliptic computes the Weierstrass function of a lattice by lattice
// sums with an error bound, and the real periods of a cubic by the
// arithmetic-geometric mean of Gauss.
package elliptic

import (
	"errors"
	"math"
	"math/cmplx"
)

// Lattice is the lattice spanned by two periods that are linearly independent
// over the reals.
type Lattice struct {
	W1, W2 complex128
}

// ErrDegenerate is returned when the periods are dependent over the reals.
var ErrDegenerate = errors.New("elliptic: the periods are dependent over the reals")

// ErrTooLarge is returned when z is too large for the cut-off n.
var ErrTooLarge = errors.New("elliptic: |z| is too large for the cut-off")

// height returns a number h with |m W1 + k W2| >= h max(|m|, |k|).
func (L Lattice) height() float64 {
	area := math.Abs(imag(cmplx.Conj(L.W1) * L.W2))
	return area / math.Max(cmplx.Abs(L.W1), cmplx.Abs(L.W2))
}

// region wp
// Wp returns the values of the Weierstrass function and of its derivative at
// z, summed over the lattice points m W1 + k W2 with max(|m|, |k|) <= n, and
// a bound for the error of each sum. The point z must not be a lattice point.
func (L Lattice) Wp(z complex128, n int) (p, dp complex128, errP, errD float64, err error) {
	h := L.height()
	if h == 0 {
		return 0, 0, 0, 0, ErrDegenerate
	}
	if 2*cmplx.Abs(z) > float64(n)*h {
		return 0, 0, 0, 0, ErrTooLarge
	}
	p = 1 / (z * z)
	dp = -2 / (z * z * z)
	for m := -n; m <= n; m++ {
		for k := -n; k <= n; k++ {
			if m == 0 && k == 0 {
				continue
			}
			w := complex(float64(m), 0)*L.W1 + complex(float64(k), 0)*L.W2
			d := z - w
			p += 1/(d*d) - 1/(w*w)
			dp += -2 / (d * d * d)
		}
	}
	// The terms for w and -w together are at most 104/9 |z|^2/|w|^4 and
	// 832/27 |z|/|w|^4 when |w| >= 2|z|; ring j has 4j pairs, |w| >= j h.
	a := cmplx.Abs(z)
	tail := 1 / (2 * math.Pow(float64(n), 2) * math.Pow(h, 4))
	errP = 4 * 104.0 / 9 * a * a * tail
	errD = 4 * 832.0 / 27 * a * tail
	return p, dp, errP, errD, nil
}

// endregion

// G returns the Eisenstein sum of the lattice points w != 0 of w^(-k) with
// max(|m|, |k|) <= n, for an even k >= 4, and a bound for the error.
func (L Lattice) G(k, n int) (g complex128, bound float64) {
	for a := -n; a <= n; a++ {
		for b := -n; b <= n; b++ {
			if a == 0 && b == 0 {
				continue
			}
			w := complex(float64(a), 0)*L.W1 + complex(float64(b), 0)*L.W2
			g += 1 / cmplx.Pow(w, complex(float64(k), 0))
		}
	}
	h := L.height()
	bound = 8 / (math.Pow(h, float64(k)) * float64(k-2) * math.Pow(float64(n), float64(k-2)))
	return g, bound
}

// Invariants returns g2 = 60 G4 and g3 = 140 G6.
func (L Lattice) Invariants(n int) (g2, g3 complex128) {
	g4, _ := L.G(4, n)
	g6, _ := L.G(6, n)
	return 60 * g4, 140 * g6
}

// region agm
// AGM returns the arithmetic-geometric mean of a > 0 and b > 0 and the
// number of steps until the two means agree to the precision of float64.
func AGM(a, b float64) (m float64, steps int) {
	for steps = 0; steps < 64; steps++ {
		if math.Abs(a-b) <= 4e-16*a {
			break
		}
		a, b = (a+b)/2, math.Sqrt(a*b)
	}
	return a, steps
}

// RealHalfPeriod returns the integral of 1/sqrt(4(x-e1)(x-e2)(x-e3)) over
// [e1, infinity), for real roots e1 > e2 > e3. It is the real half period
// of the lattice whose cubic has these roots.
func RealHalfPeriod(e1, e2, e3 float64) float64 {
	m, _ := AGM(math.Sqrt(e1-e3), math.Sqrt(e1-e2))
	return math.Pi / (2 * m)
}

// endregion

// K returns the complete elliptic integral of the first kind,
// the integral of 1/sqrt(1 - k^2 sin^2 t) over [0, pi/2], for 0 <= k < 1.
func K(k float64) float64 {
	m, _ := AGM(1, math.Sqrt(1-k*k))
	return math.Pi / (2 * m)
}
