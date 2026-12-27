// Package leviproblem has two numerical examples about the Levi problem: the
// best uniform approximation of 1/z by polynomials on an arc of the unit
// circle, and winding numbers on the torus for the second Cousin problem.
package leviproblem

import (
	"math"
	"math/cmplx"
)

// region basis

// orthonormal makes the functions z, z², ..., z^n orthonormal on the points z
// with the weights w. Each new function is z times the one before it, and
// two rounds of projections keep the rounding errors small.
func orthonormal(z []complex128, w []float64, n int) [][]complex128 {
	basis := make([][]complex128, 0, n)
	for j := range n {
		v := append([]complex128(nil), z...)
		if j > 0 {
			for i := range v {
				v[i] *= basis[j-1][i]
			}
		}
		for range 2 {
			project(v, basis, w)
		}
		c := complex(1/math.Sqrt(norm2(v, w)), 0)
		for i := range v {
			v[i] *= c
		}
		basis = append(basis, v)
	}
	return basis
}

// project subtracts from v its projection to the span of the basis.
func project(v []complex128, basis [][]complex128, w []float64) {
	for _, q := range basis {
		var c complex128
		for i := range v {
			c += complex(w[i], 0) * cmplx.Conj(q[i]) * v[i]
		}
		for i := range v {
			v[i] -= c * q[i]
		}
	}
}

func norm2(v []complex128, w []float64) float64 {
	s := 0.0
	for i, x := range v {
		a := cmplx.Abs(x)
		s += w[i] * a * a
	}
	return s
}

// endregion

// region approx

// Arc returns n points exp(iθ) with |θ| ≤ alpha. They are closer together
// near the two ends of the arc.
func Arc(alpha float64, n int) []complex128 {
	z := make([]complex128, n)
	for i := range z {
		z[i] = cmplx.Rect(1, alpha*math.Cos(math.Pi*float64(i)/float64(n-1)))
	}
	return z
}

// Approx encloses the least value of max |1/z - P(z)| on the points z with
// |z| = 1, for polynomials P of degree at most m: low ≤ value ≤ high. It
// stops when high is at most low·(1+tol). On |z| = 1 the error is
// |1 - zP(z)|. In each step a least squares problem gives a P. Then the
// weights grow where the error is large.
func Approx(z []complex128, m int, tol float64) (low, high float64) {
	w := make([]float64, len(z))
	for i := range w {
		w[i] = 1 / float64(len(z))
	}
	rest := make([]complex128, len(z))
	for range 10000 {
		for i := range rest {
			rest[i] = 1
		}
		project(rest, orthonormal(z, w, m+1), w)
		// The total weight is 1, so a mean value is at most the maximum.
		low = max(low, math.Sqrt(norm2(rest, w)))
		high = 0
		sum := 0.0
		for i, r := range rest {
			high = max(high, cmplx.Abs(r))
			w[i] *= cmplx.Abs(r)
			sum += w[i]
		}
		if high <= low*(1+tol) {
			break
		}
		for i := range w {
			w[i] /= sum
		}
	}
	return low, high
}

// endregion
