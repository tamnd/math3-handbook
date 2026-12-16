package approx

import "math"

// This file has the Remez algorithm of Section 4.4.

// Remez returns the best approximation p of degree n to f on [a, b] in the max norm, as Chebyshev coefficients of
// p on [a, b] (evaluate with EvalOn), with the levelled error E of the last reference and the largest error of p.
// It starts from the n+2 Chebyshev extrema and stops when the two errors agree to rel or after steps steps.
func Remez(f func(float64) float64, n int, a, b float64, steps int, rel float64) (c []float64, lev, maxErr float64) {
	s := func(x float64) float64 { return (2*x - a - b) / (b - a) }
	m := n + 2
	ref := make([]float64, m)
	for i := range ref {
		ref[i] = (a+b)/2 - (b-a)/2*math.Cos(float64(i)*math.Pi/float64(n+1))
	}
	// region remez
	for it := 0; it < steps; it++ {
		// solve p(x_i) + (-1)^i E = f(x_i), i = 0, ..., n+1, for p and E
		A := make([][]float64, m)
		r := make([]float64, m)
		for i, x := range ref {
			A[i] = append(ChebyshevT(n, s(x)), float64(1-2*(i%2)))
			r[i] = f(x)
		}
		sol := solve(A, r)
		c, lev = sol[:n+1], sol[n+1]
		e := func(x float64) float64 { return f(x) - Clenshaw(c, s(x)) }
		// e changes sign between neighbouring points of the reference: one zero in each gap
		z := []float64{a}
		for i := 0; i+1 < m; i++ {
			z = append(z, bisect(e, ref[i], ref[i+1]))
		}
		z = append(z, b)
		// the new reference: the point of largest |e| between neighbouring zeros
		maxErr = 0
		for i := range ref {
			ref[i] = argmaxAbs(e, z[i], z[i+1])
			maxErr = math.Max(maxErr, math.Abs(e(ref[i])))
		}
		if maxErr-math.Abs(lev) <= rel*maxErr {
			break
		}
	}
	// endregion
	return c, lev, maxErr
}

// EvalOn returns the value at x in [a, b] of the Chebyshev sum c for the interval [a, b].
func EvalOn(c []float64, a, b, x float64) float64 {
	return Clenshaw(c, (2*x-a-b)/(b-a))
}

// bisect returns a zero of e in [lo, hi], where e(lo) and e(hi) have opposite signs.
func bisect(e func(float64) float64, lo, hi float64) float64 {
	elo := e(lo)
	for k := 0; k < 100 && hi-lo > 1e-15*math.Max(1, math.Abs(lo)); k++ {
		mid := (lo + hi) / 2
		if em := e(mid); (em < 0) == (elo < 0) {
			lo, elo = mid, em
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// argmaxAbs returns the point of [lo, hi] where |e| is largest: the best of 200 samples, refined by golden section.
func argmaxAbs(e func(float64) float64, lo, hi float64) float64 {
	const k = 200
	best, bx := -1.0, lo
	for i := 0; i <= k; i++ {
		x := lo + (hi-lo)*float64(i)/k
		if v := math.Abs(e(x)); v > best {
			best, bx = v, x
		}
	}
	u, w := math.Max(lo, bx-(hi-lo)/k), math.Min(hi, bx+(hi-lo)/k)
	g := (math.Sqrt(5) - 1) / 2
	for it := 0; it < 60; it++ {
		x1, x2 := w-g*(w-u), u+g*(w-u)
		if math.Abs(e(x1)) > math.Abs(e(x2)) {
			w = x2
		} else {
			u = x1
		}
	}
	if x := (u + w) / 2; math.Abs(e(x)) > best {
		return x
	}
	return bx
}

// solve solves A x = r by Gaussian elimination with partial pivoting (Chapter 7).
func solve(A [][]float64, r []float64) []float64 {
	n := len(r)
	for k := 0; k < n; k++ {
		p := k
		for i := k + 1; i < n; i++ {
			if math.Abs(A[i][k]) > math.Abs(A[p][k]) {
				p = i
			}
		}
		A[k], A[p] = A[p], A[k]
		r[k], r[p] = r[p], r[k]
		for i := k + 1; i < n; i++ {
			l := A[i][k] / A[k][k]
			for j := k; j < n; j++ {
				A[i][j] -= l * A[k][j]
			}
			r[i] -= l * r[k]
		}
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := r[i]
		for j := i + 1; j < n; j++ {
			s -= A[i][j] * x[j]
		}
		x[i] = s / A[i][i]
	}
	return x
}
