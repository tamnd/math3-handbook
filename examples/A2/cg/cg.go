package cg

// A2, Chapter 14: Numerical linear algebra. This file solves Ax = b for a
// symmetric positive definite A by the method of conjugate gradients
// (Section 14.4). Step k needs one product with A and keeps four vectors.

import "math"

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Solve runs conjugate gradients from x_0 = 0 until |r| <= tol |b| or for
// at most maxSteps steps. It calls visit (if not nil) with each iterate
// x_k, starting with x_0, and returns the last iterate and the residual
// norms |r_0|, |r_1|, ... .
func Solve(a [][]float64, b []float64, tol float64, maxSteps int, visit func(k int, x []float64)) ([]float64, []float64) {
	n := len(b)
	x := make([]float64, n)
	r := append([]float64(nil), b...)
	p := append([]float64(nil), b...)
	rr := dot(r, r)
	res := []float64{math.Sqrt(rr)}
	if visit != nil {
		visit(0, x)
	}
	stop := tol * math.Sqrt(dot(b, b))
	ap := make([]float64, n)
	// region cg
	for k := 1; k <= maxSteps && math.Sqrt(rr) > stop; k++ {
		for i := range a {
			ap[i] = dot(a[i], p)
		}
		alpha := rr / dot(p, ap) // the step that minimizes the A-norm of the error along p
		for i := range x {
			x[i] += alpha * p[i]
			r[i] -= alpha * ap[i]
		}
		rrNew := dot(r, r)
		beta := rrNew / rr // makes the next direction A-orthogonal to p
		for i := range p {
			p[i] = r[i] + beta*p[i]
		}
		rr = rrNew
		res = append(res, math.Sqrt(rr))
		if visit != nil {
			visit(k, x)
		}
	}
	// endregion
	return x, res
}

// ANorm returns the A-norm sqrt(e^T A e) of a vector e.
func ANorm(a [][]float64, e []float64) float64 {
	s := 0.0
	for i := range a {
		s += e[i] * dot(a[i], e)
	}
	return math.Sqrt(s)
}

// Bound returns the Chebyshev bound 2 ((sqrt(kappa) - 1)/(sqrt(kappa) + 1))^k
// on |e_k|_A / |e_0|_A.
func Bound(kappa float64, k int) float64 {
	s := math.Sqrt(kappa)
	return 2 * math.Pow((s-1)/(s+1), float64(k))
}
