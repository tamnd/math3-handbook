// Package lca computes the examples of N8 Chapter 10 on finite abelian groups:
// the characters of a product of cyclic groups (alg:pont-characters), the test
// of positive definiteness on Z/NZ (alg:pont-positive), and the transform on
// Z/NZ scaled to approximate the transform on the line (alg:pont-scaling).
//
// The transform on Z/NZ is the sum f^(l) = sum of f(j) exp(-2 pi i j l/N), with
// counting measure on the group and the mass 1/N at each point of the dual.
package lca

import "math"

// at returns the transform of f on Z/NZ, N = len(f), at the character l.
func at(f []complex128, l int) complex128 {
	n := len(f)
	var s complex128
	for j, v := range f {
		sin, cos := math.Sincos(-2 * math.Pi * float64(j*l%n) / float64(n))
		s += v * complex(cos, sin)
	}
	return s
}

// Characters returns the values at x of all characters of the product of the
// cyclic groups of the given orders. The entries of x are not negative.
func Characters(orders, x []int) []complex128 {
	m := 1
	for _, n := range orders {
		m *= n
	}
	vals := make([]complex128, m)
	// region characters
	for k := range vals {
		t, q := 0.0, k
		for i, n := range orders {
			t += float64(q%n*x[i]%n) / float64(n)
			q /= n
		}
		sin, cos := math.Sincos(2 * math.Pi * t)
		vals[k] = complex(cos, sin)
	}
	// endregion
	return vals
}

// Positive reports whether f is positive definite on Z/NZ, N = len(f), up to
// the tolerance tol in the transform.
func Positive(f []complex128, tol float64) bool {
	// region positive
	for l := range f {
		c := at(f, l)
		if math.Abs(imag(c)) > tol || real(c) < -tol {
			return false
		}
	}
	return true
	// endregion
}

// Scaled returns the approximations of the transform of f on the line at the
// points k/sqrt(n), -n/2 <= k < n/2, in this order, for even n.
func Scaled(f func(float64) complex128, n int) []complex128 {
	out := make([]complex128, n)
	// region scaling
	h := 1 / math.Sqrt(float64(n))
	y := make([]complex128, n)
	for j := -n / 2; j < n/2; j++ {
		y[(j+n)%n] = f(float64(j) * h)
	}
	for k := -n / 2; k < n/2; k++ {
		out[k+n/2] = complex(h, 0) * at(y, (k+n)%n)
	}
	// endregion
	return out
}
