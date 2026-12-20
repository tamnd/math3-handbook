// Package opnorm computes with the operators of N7 Chapter 3: the norm of a
// matrix by the power method, the matrix of an integral operator on
// L^2[0, 1] by the midpoint rule, and the Neumann series for (I - A)^(-1) g
// (alg:bop-power, alg:bop-discretize and alg:bop-neumann).
//
// Norm returns the largest singular value of a matrix A, the norm of A from
// R^n to R^m with the Euclidean norms. It applies A and then A^T to a unit
// vector, so it runs the power method on A^T A without forming that matrix.
//
// Discretize returns the n by n matrix h k(x_i, x_j) with h = 1/n and the
// midpoints x_i = (i - 1/2) h. For a kernel that is constant on each cell,
// such as the kernel of the Volterra operator with the value 1/2 on the
// diagonal, this matrix is the operator compressed to the step functions.
//
// Neumann adds the terms g, A g, A^2 g, ... until a term is smaller than a
// tolerance in the max norm.
package opnorm

import "math"

// MatVec returns A v.
func MatVec(a [][]float64, v []float64) []float64 {
	w := make([]float64, len(a))
	for i, row := range a {
		s := 0.0
		for j, aij := range row {
			s += aij * v[j]
		}
		w[i] = s
	}
	return w
}

// MatTVec returns A^T w.
func MatTVec(a [][]float64, w []float64) []float64 {
	u := make([]float64, len(a[0]))
	for i, row := range a {
		for j, aij := range row {
			u[j] += aij * w[i]
		}
	}
	return u
}

func norm2(v []float64) float64 {
	s := 0.0
	for _, x := range v {
		s += x * x
	}
	return math.Sqrt(s)
}

// Norm returns the largest singular value of the m by n matrix a, found by
// the power method on A^T A. It stops when two estimates differ by at most
// tol times the estimate, or after maxIter steps.
func Norm(a [][]float64, tol float64, maxIter int) float64 {
	n := len(a[0])
	// region power
	v := make([]float64, n)
	for j := range v {
		v[j] = 1 / math.Sqrt(float64(n))
	}
	sigma := 0.0
	for it := 0; it < maxIter; it++ {
		w := MatVec(a, v)
		next := norm2(w)
		u := MatTVec(a, w)
		nu := norm2(u)
		if nu == 0 {
			return next
		}
		for j := range v {
			v[j] = u[j] / nu
		}
		if math.Abs(next-sigma) <= tol*next {
			return next
		}
		sigma = next
	}
	return sigma
	// endregion
}

// Discretize returns the matrix h k(x_i, x_j) of the midpoint rule on n
// points of [0, 1].
func Discretize(k func(x, y float64) float64, n int) [][]float64 {
	// region discretize
	h := 1 / float64(n)
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		x := (float64(i) + 0.5) * h
		for j := range a[i] {
			y := (float64(j) + 0.5) * h
			a[i][j] = h * k(x, y)
		}
	}
	return a
	// endregion
}

// VolterraKernel is 1 for y < x, 1/2 for y = x and 0 for y > x.
func VolterraKernel(x, y float64) float64 {
	switch {
	case y < x:
		return 1
	case y == x:
		return 0.5
	}
	return 0
}

// StringKernel is min(x, y) - x y, the kernel of the operator K.
func StringKernel(x, y float64) float64 {
	return math.Min(x, y) - x*y
}

// Hilbert returns the n by n section of the Hilbert matrix 1/(i + j - 1).
func Hilbert(n int) [][]float64 {
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = 1 / float64(i+j+1)
		}
	}
	return a
}

// Neumann returns the sum of the series g + A g + A^2 g + ..., stopped when
// a term has max norm below tol or after maxTerms terms, and the number of
// terms added after g.
func Neumann(a [][]float64, g []float64, tol float64, maxTerms int) ([]float64, int) {
	// region neumann
	f := append([]float64(nil), g...)
	term := append([]float64(nil), g...)
	for m := 1; m <= maxTerms; m++ {
		term = MatVec(a, term)
		big := 0.0
		for i, t := range term {
			f[i] += t
			big = math.Max(big, math.Abs(t))
		}
		if big < tol {
			return f, m
		}
	}
	return f, maxTerms
	// endregion
}
