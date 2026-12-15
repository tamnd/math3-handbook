package lanczos

// A2, Chapter 14: Numerical linear algebra. This file runs the Lanczos
// method on a real symmetric matrix (Section 14.4). After k steps the
// numbers alpha and beta form a symmetric tridiagonal k x k matrix T_k,
// and the eigenvalues of T_k, the Ritz values, approach the extreme
// eigenvalues of the matrix.

import (
	"errors"
	"math"
	"sort"
)

// ErrShape reports a matrix that is not square or a start vector of the
// wrong length or of length 0.
var ErrShape = errors.New("lanczos: bad shape or zero start vector")

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Lanczos runs at most k steps from v and returns the diagonal alpha and
// the off-diagonal beta of T_k. With reorth it orthogonalizes each new
// vector again against all earlier ones, which costs more but keeps the
// basis orthonormal in floating point. It stops early when beta is 0 up to rounding,
// since then the Krylov subspace is invariant.
func Lanczos(a [][]float64, v []float64, k int, reorth bool) (alpha, beta []float64, err error) {
	n := len(a)
	if n == 0 || len(v) != n {
		return nil, nil, ErrShape
	}
	for _, row := range a {
		if len(row) != n {
			return nil, nil, ErrShape
		}
	}
	norm := math.Sqrt(dot(v, v))
	if norm == 0 {
		return nil, nil, ErrShape
	}
	q := make([]float64, n)
	for i := range q {
		q[i] = v[i] / norm
	}
	basis := [][]float64{q}
	prev := make([]float64, n)
	b := 0.0
	// region lanczos
	for j := 0; j < k; j++ {
		w := make([]float64, n)
		for i := range a {
			w[i] = dot(a[i], q)
		}
		size := math.Sqrt(dot(w, w))
		al := dot(w, q)
		for i := range w {
			w[i] -= al*q[i] + b*prev[i]
		}
		if reorth {
			for _, u := range basis {
				d := dot(w, u)
				for i := range w {
					w[i] -= d * u[i]
				}
			}
		}
		alpha = append(alpha, al)
		b = math.Sqrt(dot(w, w))
		if j == k-1 || b <= 1e-12*size { // beta is 0 up to rounding
			break
		}
		beta = append(beta, b)
		prev = q
		q = make([]float64, n)
		for i := range q {
			q[i] = w[i] / b
		}
		basis = append(basis, q)
	}
	// endregion
	return alpha, beta, nil
}

// count returns the number of eigenvalues of T less than x, by the signs
// of the pivots of T - xI (Sylvester's law of inertia).
func count(alpha, beta []float64, x float64) int {
	c := 0
	d := 1.0
	for i := range alpha {
		b2 := 0.0
		if i > 0 {
			b2 = beta[i-1] * beta[i-1]
		}
		d = alpha[i] - x - b2/d
		if d == 0 {
			d = 1e-300
		}
		if d < 0 {
			c++
		}
	}
	return c
}

// Ritz returns the eigenvalues of the symmetric tridiagonal matrix with
// the diagonal alpha and the off-diagonal beta, in increasing order, by
// bisection on the counts of count.
func Ritz(alpha, beta []float64) []float64 {
	k := len(alpha)
	lo, hi := math.Inf(1), math.Inf(-1)
	for i := range alpha { // Gershgorin bounds
		r := 0.0
		if i > 0 {
			r += math.Abs(beta[i-1])
		}
		if i < k-1 {
			r += math.Abs(beta[i])
		}
		lo = math.Min(lo, alpha[i]-r)
		hi = math.Max(hi, alpha[i]+r)
	}
	vals := make([]float64, k)
	for m := 0; m < k; m++ { // the eigenvalue number m: count(x) <= m < count(y)
		x, y := lo, hi
		for it := 0; it < 200 && y-x > 1e-15*math.Max(1, math.Abs(x)+math.Abs(y)); it++ {
			mid := (x + y) / 2
			if count(alpha, beta, mid) <= m {
				x = mid
			} else {
				y = mid
			}
		}
		vals[m] = (x + y) / 2
	}
	sort.Float64s(vals)
	return vals
}
