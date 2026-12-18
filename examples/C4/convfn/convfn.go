// Package convfn has the programs of Chapter 2 of C4: a random test of convexity that looks for a pair of points
// where the inequality of convexity or the monotonicity of the gradient fails, the discrete convex conjugate of a
// function sampled on a grid, computed in linear time from the lower convex hull of its graph, and the constants
// mu and L of a quadratic function from the power method and inverse iteration of C1.
package convfn

import (
	"math"
	"math/rand"

	"github.com/tamnd/math3-handbook/examples/C1/eigen"
	"github.com/tamnd/math3-handbook/examples/C4/convex"
)

// Witness is a pair of points x, y and a weight t where a test of convexity fails. Gap is the amount by which the
// inequality fails: f((1-t)x + ty) - (1-t)f(x) - t f(y) for the test of values, and -<g(x) - g(y), x - y> for the
// test of gradients.
type Witness struct {
	X, Y []float64
	T    float64
	Gap  float64
}

// CheckConvex draws trials random pairs x, y in the box lo ≤ x ≤ hi and random weights t in [0, 1], and tests the
// inequality of convexity of f at them. When grad is not nil it also tests <grad(x) - grad(y), x - y> ≥ 0. It
// returns the pair with the largest failure larger than tol, or nil when every test passes.
func CheckConvex(f func([]float64) float64, grad func([]float64) []float64, lo, hi []float64, trials int,
	tol float64, rng *rand.Rand) *Witness {
	n := len(lo)
	point := func() []float64 {
		x := make([]float64, n)
		for i := range x {
			x[i] = lo[i] + rng.Float64()*(hi[i]-lo[i])
		}
		return x
	}
	var worst *Witness
	for k := 0; k < trials; k++ {
		// region check-convex
		x, y, t := point(), point(), rng.Float64()
		z := make([]float64, n)
		for i := range z {
			z[i] = (1-t)*x[i] + t*y[i]
		}
		gap := f(z) - (1-t)*f(x) - t*f(y) // > 0 when the chord lies below the graph at z
		if grad != nil {
			gx, gy := grad(x), grad(y)
			d := make([]float64, n)
			for i := range d {
				d[i] = x[i] - y[i]
				gx[i] -= gy[i]
			}
			gap = math.Max(gap, -convex.Dot(gx, d)) // > 0 when the gradient is not monotone
		}
		if gap > tol && (worst == nil || gap > worst.Gap) {
			worst = &Witness{X: x, Y: y, T: t, Gap: gap}
		}
		// endregion
	}
	return worst
}

// LowerHull returns the indices of the vertices of the lower convex hull of the points (x[i], f[i]), from left to
// right. The x[i] must increase.
func LowerHull(x, f []float64) []int {
	var h []int
	for i := range x {
		// pop the last vertex while it lies on or above the segment from the one before it to the new point
		for len(h) >= 2 {
			a, b := h[len(h)-2], h[len(h)-1]
			if (f[b]-f[a])*(x[i]-x[a]) >= (f[i]-f[a])*(x[b]-x[a]) {
				h = h[:len(h)-1]
			} else {
				break
			}
		}
		h = append(h, i)
	}
	return h
}

// Conjugate returns the discrete conjugate g[j] = max_i (s[j] x[i] - f[i]) of the samples f[i] = f(x[i]), at the
// slopes s[j]. Both x and s must increase. The maximum over i is attained at a vertex of the lower hull of the
// points (x[i], f[i]), and as s grows the maximizing vertex moves to the right, so one pass over the hull and the
// slopes gives all the values: the work is O(n + m) for n points and m slopes.
func Conjugate(x, f, s []float64) []float64 {
	h := LowerHull(x, f)
	g := make([]float64, len(s))
	k := 0
	for j, sj := range s {
		// region legendre
		// move right while the next edge of the hull is not steeper than s_j
		for k+1 < len(h) && f[h[k+1]]-f[h[k]] <= sj*(x[h[k+1]]-x[h[k]]) {
			k++
		}
		g[j] = sj*x[h[k]] - f[h[k]] // the line of slope s_j through the vertex h_k lies below all the points
		// endregion
	}
	return g
}

// Smoothness returns estimates of the constants mu and L of the quadratic f(x) = (1/2) x^T A x for a symmetric
// positive definite A: L is the largest eigenvalue of A, found by the power method, and mu is the smallest, found by
// inverse iteration with the shift 0. Both start from the vector of ones and take the given number of steps.
func Smoothness(A [][]float64, steps int) (mu, L float64) {
	n := len(A)
	x0 := make([]float64, n)
	for i := range x0 {
		x0[i] = 1
	}
	// region smoothness
	_, rq := eigen.Power(A, x0, steps) // Rayleigh quotients rise to the largest eigenvalue
	L = rq[len(rq)-1]
	_, rq = eigen.Inverse(A, 0, x0, steps) // inverse iteration converges to the smallest eigenvalue
	mu = rq[len(rq)-1]
	// endregion
	return mu, L
}
