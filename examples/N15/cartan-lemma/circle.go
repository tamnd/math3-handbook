package cartan

import (
	"math"
	"math/cmplx"
)

// Sample returns the values of f at N points of the unit circle.
func Sample(f func(z complex128) Matrix, N int) []Matrix {
	M := make([]Matrix, N)
	for j := range M {
		M[j] = f(cmplx.Rect(1, 2*math.Pi*float64(j)/float64(N)))
	}
	return M
}

// Split writes M - I as the sum of the terms c_k z^k with k >= 0 and of
// those with k < 0. The matrices are values at N points of the circle, and
// the terms are those with -N/2 <= k < N/2.
func Split(M []Matrix) (plus, minus []Matrix) {
	N := len(M)
	root := make([]complex128, N)
	for j := range root {
		root[j] = cmplx.Rect(1, 2*math.Pi*float64(j)/float64(N))
	}
	plus, minus = make([]Matrix, N), make([]Matrix, N)
	for k := -N / 2; k < N/2; k++ {
		var c Matrix
		for j := range M {
			c = c.Plus(root[((-k*j)%N+N)%N]/complex(float64(N), 0), M[j].Plus(-1, I))
		}
		part := plus
		if k < 0 {
			part = minus
		}
		for j := range part {
			part[j] = part[j].Plus(root[((k*j)%N+N)%N], c)
		}
	}
	return plus, minus
}

// region step

// Step splits M = I + left + right and divides M by I + left on the left side
// and by I + right on the right side.
func Step(M []Matrix) []Matrix {
	left, right := Split(M)
	next := make([]Matrix, len(M))
	for j := range M {
		x := I.Plus(1, left[j]).Inverse()
		y := I.Plus(1, right[j]).Inverse()
		next[j] = x.Times(M[j]).Times(y)
	}
	return next
}

// endregion

// Errors returns the largest value of |M_k - I| for k = 0, ..., steps.
func Errors(M []Matrix, steps int) []float64 {
	e := []float64{Error(M)}
	for k := 0; k < steps; k++ {
		M = Step(M)
		e = append(e, Error(M))
	}
	return e
}

// Example is the matrix I + t(zA + B/z) of Section 10.5.
func Example(t complex128) func(z complex128) Matrix {
	return func(z complex128) Matrix {
		return Matrix{{1 + t/z, t * z}, {t * z, 1 - t/z}}
	}
}
