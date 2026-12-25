package sparse

import (
	"math"
	"math/cmplx"
)

// Dot returns the inner product of u and v, conjugate linear in u.
func Dot(u, v []complex128) complex128 {
	var s complex128
	for i := range u {
		s += cmplx.Conj(u[i]) * v[i]
	}
	return s
}

// Norm returns the Euclidean norm of u.
func Norm(u []complex128) float64 { return math.Sqrt(real(Dot(u, u))) }

// sub subtracts c times q from u in place.
func sub(u []complex128, c complex128, q []complex128) {
	for i := range u {
		u[i] -= c * q[i]
	}
}

// Coherence returns the largest size of an inner product of two different columns.
func Coherence(a [][]complex128) float64 {
	mu := 0.0
	for i := range a {
		for j := range i {
			mu = max(mu, cmplx.Abs(Dot(a[i], a[j])))
		}
	}
	return mu
}

// Apply returns Ax, where a holds the columns of A.
func Apply(a [][]complex128, x []complex128) []complex128 {
	y := make([]complex128, len(a[0]))
	for j, c := range x {
		if c != 0 {
			sub(y, -c, a[j])
		}
	}
	return y
}

// region pursuit

// Pursuit runs orthogonal matching pursuit on y with the unit columns a,
// for at most k steps, and stops when the residual or its largest product with
// a column has size at most tol.
func Pursuit(a [][]complex128, y []complex128, k int, tol float64) []complex128 {
	r := append([]complex128(nil), y...)
	var set []int           // the chosen columns
	var q, t [][]complex128 // a[set[l]] is the sum of t[l][i] q[i]
	var c []complex128      // c[i] is the product of q[i] and y
	for len(set) < k && Norm(r) > tol {
		best, size := 0, -1.0
		for j := range a {
			if p := cmplx.Abs(Dot(a[j], r)); p > size {
				best, size = j, p
			}
		}
		if size <= tol {
			break // the residual is orthogonal to all columns
		}
		u, row := append([]complex128(nil), a[best]...), []complex128(nil)
		for _, qi := range q {
			p := Dot(qi, u)
			sub(u, p, qi)
			row = append(row, p)
		}
		d := complex(Norm(u), 0)
		for i := range u {
			u[i] /= d
		}
		p := Dot(u, r)
		sub(r, p, u)
		set, q, t, c = append(set, best), append(q, u), append(t, append(row, d)), append(c, p)
	}
	x := make([]complex128, len(a))
	for l := len(set) - 1; l >= 0; l-- { // back substitution
		x[set[l]] = c[l] / t[l][l]
		for i := range l {
			c[i] -= x[set[l]] * t[l][i]
		}
	}
	return x
}

// endregion pursuit
