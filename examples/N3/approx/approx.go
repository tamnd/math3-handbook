// Package approx computes uniform approximations by polynomials, as in N3
// Chapter 14. SqrtIter runs the iteration p(n+1) = p(n) + (t - p(n)^2)/2,
// whose polynomials tend to sqrt(t) uniformly on [0, 1] (alg:sw-square-root).
// Remez finds the best uniform approximation of degree n to a function on
// [-1, 1] by the exchange algorithm of Remez (alg:sw-remez), and ChebInterp
// gives the polynomial that interpolates at the zeros of T(n+1), for
// comparison. Polynomials are stored by their coefficients in the basis of
// the Chebyshev polynomials T(0), ..., T(n).
package approx

import (
	"math"
	"sort"
)

// SqrtIter returns the values p(n)(t) at the given points t in [0, 1], and
// the largest error sqrt(t) - p(n)(t) over the points.
func SqrtIter(n int, ts []float64) ([]float64, float64) {
	p := make([]float64, len(ts))
	// region sqrt
	for k := 0; k < n; k++ {
		for i, t := range ts {
			p[i] += (t - p[i]*p[i]) / 2 // p(k+1) = p(k) + (t - p(k)^2)/2
		}
	}
	worst := 0.0
	for i, t := range ts {
		worst = math.Max(worst, math.Sqrt(t)-p[i]) // the error is >= 0
	}
	// endregion
	return p, worst
}

// Grid returns m+1 equally spaced points from a to b.
func Grid(a, b float64, m int) []float64 {
	g := make([]float64, m+1)
	for i := range g {
		g[i] = a + (b-a)*float64(i)/float64(m)
	}
	return g
}

// ChebVal evaluates sum c[k] T(k)(x) by the recurrence of Clenshaw.
func ChebVal(c []float64, x float64) float64 {
	b1, b2 := 0.0, 0.0
	for k := len(c) - 1; k >= 1; k-- {
		b1, b2 = 2*x*b1-b2+c[k], b1
	}
	return x*b1 - b2 + c[0]
}

// ChebInterp returns the coefficients of the polynomial of degree n that
// interpolates f at the n+1 zeros of T(n+1).
func ChebInterp(f func(float64) float64, n int) []float64 {
	m := n + 1
	c := make([]float64, m)
	for j := 0; j < m; j++ {
		th := math.Pi * (float64(j) + 0.5) / float64(m)
		fz := f(math.Cos(th))
		for k := 0; k < m; k++ {
			c[k] += 2 * fz * math.Cos(float64(k)*th) / float64(m)
		}
	}
	c[0] /= 2
	return c
}

// MaxErr returns the largest |f(x) - p(x)| over the points xs.
func MaxErr(f func(float64) float64, c []float64, xs []float64) float64 {
	worst := 0.0
	for _, x := range xs {
		worst = math.Max(worst, math.Abs(f(x)-ChebVal(c, x)))
	}
	return worst
}

// solve solves the square system A z = r by Gaussian elimination with
// partial pivoting. A and r are overwritten.
func solve(A [][]float64, r []float64) []float64 {
	n := len(r)
	for k := 0; k < n; k++ {
		piv := k
		for i := k + 1; i < n; i++ {
			if math.Abs(A[i][k]) > math.Abs(A[piv][k]) {
				piv = i
			}
		}
		A[k], A[piv] = A[piv], A[k]
		r[k], r[piv] = r[piv], r[k]
		for i := k + 1; i < n; i++ {
			m := A[i][k] / A[k][k]
			for j := k; j < n; j++ {
				A[i][j] -= m * A[k][j]
			}
			r[i] -= m * r[k]
		}
	}
	z := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := r[i]
		for j := i + 1; j < n; j++ {
			s -= A[i][j] * z[j]
		}
		z[i] = s / A[i][i]
	}
	return z
}

// levelled returns the polynomial p of degree n and the number E with
// p(x[i]) + (-1)^i E = f(x[i]) for the n+2 points of the reference x.
func levelled(f func(float64) float64, x []float64) ([]float64, float64) {
	n := len(x) - 2
	A := make([][]float64, n+2)
	r := make([]float64, n+2)
	for i, xi := range x {
		A[i] = make([]float64, n+2)
		for k := 0; k <= n; k++ {
			A[i][k] = math.Cos(float64(k) * math.Acos(xi)) // T(k)(x[i])
		}
		A[i][n+1] = 1 - 2*float64(i%2) // (-1)^i
		r[i] = f(xi)
	}
	z := solve(A, r)
	return z[:n+1], z[n+1]
}

// extremes splits the grid into the runs where e = f - p keeps one sign,
// and returns the point of largest |e| in each run. While there are more
// than n+2 runs it drops the end point with the smaller |e|, so that the
// signs still alternate.
func extremes(e []float64, xs []float64, n int) []float64 {
	var idx []int
	best := 0
	for i := 1; i <= len(e); i++ {
		if i == len(e) || (e[i] > 0) != (e[best] > 0) {
			idx = append(idx, best)
			best = i
			continue
		}
		if math.Abs(e[i]) > math.Abs(e[best]) {
			best = i
		}
	}
	for len(idx) > n+2 {
		if math.Abs(e[idx[0]]) < math.Abs(e[idx[len(idx)-1]]) {
			idx = idx[1:]
		} else {
			idx = idx[:len(idx)-1]
		}
	}
	pts := make([]float64, len(idx))
	for i, j := range idx {
		pts[i] = xs[j]
	}
	sort.Float64s(pts)
	return pts
}

// Result is the output of Remez.
type Result struct {
	Coef  []float64 // p in the basis T(0), ..., T(n)
	Level float64   // |E| for the last reference, a lower bound for E(n)(f)
	Err   float64   // the largest |f - p| on the grid, an upper bound
	Ref   []float64 // the last reference, n+2 points
	Iter  int       // the number of exchanges
}

// Remez returns the best uniform approximation of degree n to f on [-1, 1],
// computed on a grid of m+1 points, with the relative tolerance tol.
func Remez(f func(float64) float64, n, m int, tol float64) Result {
	xs := Grid(-1, 1, m)
	ref := make([]float64, n+2)
	for i := range ref {
		ref[i] = -math.Cos(math.Pi * float64(i) / float64(n+1)) // extremes of T(n+1)
	}
	e := make([]float64, len(xs))
	var res Result
	// region remez
	for it := 1; it <= 50; it++ {
		c, level := levelled(f, ref) // step 3: the levelled equations
		worst := 0.0
		for i, x := range xs {
			e[i] = f(x) - ChebVal(c, x)
			worst = math.Max(worst, math.Abs(e[i]))
		}
		res = Result{c, math.Abs(level), worst, ref, it}
		if worst <= (1+tol)*math.Abs(level) { // step 5: |E| <= E(n)(f) <= worst
			break
		}
		next := extremes(e, xs, n) // step 4: one extreme in each run of one sign
		if len(next) < n+2 {
			break // the grid is too coarse to see n+2 runs
		}
		ref = next // step 6: the exchange
	}
	// endregion
	return res
}
