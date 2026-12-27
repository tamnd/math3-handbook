// Package cartan splits a holomorphic matrix close to the identity into a
// product of two factors, by the iteration in the proof of Cartan's lemma.
// It belongs to N15, Chapter 10.
package cartan

import (
	"math"
	"math/cmplx"
)

// Matrix is a complex 2 x 2 matrix.
type Matrix [2][2]complex128

// I is the identity.
var I = Matrix{{1, 0}, {0, 1}}

// Plus returns A + t*B.
func (A Matrix) Plus(t complex128, B Matrix) Matrix {
	for i := range A {
		for j := range A[i] {
			A[i][j] += t * B[i][j]
		}
	}
	return A
}

// Times returns the product A*B.
func (A Matrix) Times(B Matrix) (C Matrix) {
	for i := range C {
		for j := range C[i] {
			C[i][j] = A[i][0]*B[0][j] + A[i][1]*B[1][j]
		}
	}
	return C
}

// Inverse returns the inverse of A.
func (A Matrix) Inverse() Matrix {
	d := A[0][0]*A[1][1] - A[0][1]*A[1][0]
	return Matrix{{A[1][1] / d, -A[0][1] / d}, {-A[1][0] / d, A[0][0] / d}}
}

// Norm returns the operator norm of A for the Euclidean length.
func (A Matrix) Norm() float64 {
	sum := 0.0
	for i := range A {
		for j := range A[i] {
			sum += real(A[i][j] * cmplx.Conj(A[i][j]))
		}
	}
	d := cmplx.Abs(A[0][0]*A[1][1] - A[0][1]*A[1][0])
	return math.Sqrt((sum + math.Sqrt(math.Max(sum*sum-4*d*d, 0))) / 2)
}

// Error returns the largest value of |M - I| over the given matrices.
func Error(M []Matrix) float64 {
	e := 0.0
	for _, A := range M {
		e = math.Max(e, A.Plus(-1, I).Norm())
	}
	return e
}
