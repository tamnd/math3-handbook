// Package linearize computes the linearizing conjugacies of N10 Chapter 2.
// A Saddle is a planar map f(z) = Az + F(z) with A = diag(Ls, Lu),
// |Ls| < 1 < |Lu|. Conjugacy evaluates h = I + u with h∘f = A∘h, where u
// is the sum of the series that the contraction of the proof of the
// Hartman-Grobman theorem builds term by term (alg:hgr-conjugacy). Koenigs
// evaluates f^n(x)/λ^n, which tends to the linearizing function of a map of
// the line at an attracting fixed point with multiplier λ (alg:hgr-koenigs).
package linearize

import (
	"errors"
	"math"
	"math/cmplx"
)

// Vec is a point of the plane, in the coordinates in which A is diagonal:
// Vec[0] on the stable axis and Vec[1] on the unstable axis.
type Vec [2]float64

// Saddle is the map f(z) = (Ls z0, Lu z1) + F(z).
type Saddle struct {
	Ls, Lu float64
	F      func(Vec) Vec
}

// ErrNotSaddle reports multipliers that do not satisfy |Ls| < 1 < |Lu|.
var ErrNotSaddle = errors.New("linearize: need 0 < |Ls| < 1 < |Lu|")

// Check returns ErrNotSaddle unless 0 < |Ls| < 1 < |Lu|.
func (m Saddle) Check() error {
	if !(math.Abs(m.Ls) > 0 && math.Abs(m.Ls) < 1 && math.Abs(m.Lu) > 1) {
		return ErrNotSaddle
	}
	return nil
}

// Map returns f(z).
func (m Saddle) Map(z Vec) Vec {
	r := m.F(z)
	return Vec{m.Ls*z[0] + r[0], m.Lu*z[1] + r[1]}
}

// Inverse returns the w with f(w) = z, found by the iteration
// w <- A^{-1}(z - F(w)) from w = A^{-1}z. It converges when the Lipschitz
// constant of F on the region the iterates visit is below |Ls|.
func (m Saddle) Inverse(z Vec) Vec {
	w := Vec{z[0] / m.Ls, z[1] / m.Lu}
	for k := 0; k < 200; k++ {
		r := m.F(w)
		v := Vec{(z[0] - r[0]) / m.Ls, (z[1] - r[1]) / m.Lu}
		d := math.Max(math.Abs(v[0]-w[0]), math.Abs(v[1]-w[1]))
		w = v
		if d <= 1e-15*(1+math.Abs(w[0])+math.Abs(w[1])) {
			break
		}
	}
	return w
}

// Conjugacy returns h(z) = z + u(z), with n terms of each series:
//
//	u1(z) = sum_{k>=0} F1(f^k(z)) / Lu^(k+1),
//	u0(z) = -sum_{k>=1} Ls^(k-1) F0(f^{-k}(z)).
//
// These are the unstable and the stable parts of the bounded solution of
// F(z) + u(f(z)) = A u(z), which is the equation h∘f = A∘h for h = I + u.
// The truncation errors are of the order |Lu|^-n and |Ls|^n.
func (m Saddle) Conjugacy(z Vec, n int) Vec {
	// region conjugacy
	var u0, u1 float64
	w, q := z, 1/m.Lu
	for k := 0; k < n; k++ { // forward orbit: unstable part
		u1 += m.F(w)[1] * q
		w, q = m.Map(w), q/m.Lu
	}
	w, p := z, 1.0
	for k := 1; k <= n; k++ { // backward orbit: stable part
		w = m.Inverse(w)
		u0 -= p * m.F(w)[0]
		p *= m.Ls
	}
	return Vec{z[0] + u0, z[1] + u1}
	// endregion conjugacy
}

// Residual returns |h(f(z)) - A h(z)| in the maximum norm, the error of the
// functional equation at z.
func (m Saddle) Residual(z Vec, n int) float64 {
	a := m.Conjugacy(m.Map(z), n)
	b := m.Conjugacy(z, n)
	return math.Max(math.Abs(a[0]-m.Ls*b[0]), math.Abs(a[1]-m.Lu*b[1]))
}

// Bump is a C^1 cut-off function of r >= 0: 1 for r <= 1, 0 for r >= 2,
// and 1 - 3s^2 + 2s^3 with s = r - 1 in between.
func Bump(r float64) float64 {
	switch {
	case r <= 1:
		return 1
	case r >= 2:
		return 0
	}
	s := r - 1
	return 1 - 3*s*s + 2*s*s*s
}

// Koenigs returns f^n(x) / lambda^n.
func Koenigs(f func(float64) float64, lambda, x float64, n int) float64 {
	// region koenigs
	y, p := x, 1.0
	for k := 0; k < n; k++ {
		y = f(y)
		p *= lambda
	}
	return y / p
	// endregion koenigs
}

// Eig2 returns the eigenvalues of the 2 by 2 matrix with rows (a, b) and
// (c, d).
func Eig2(a, b, c, d float64) (complex128, complex128) {
	tr, det := a+d, a*d-b*c
	s := cmplx.Sqrt(complex(tr*tr/4-det, 0))
	return complex(tr/2, 0) + s, complex(tr/2, 0) - s
}

// Hyperbolic reports whether no eigenvalue of the 2 by 2 matrix has modulus
// within tol of 1.
func Hyperbolic(a, b, c, d, tol float64) bool {
	l1, l2 := Eig2(a, b, c, d)
	return math.Abs(cmplx.Abs(l1)-1) > tol && math.Abs(cmplx.Abs(l2)-1) > tol
}
