// Package matrixsums computes the examples of P8 Chapter 7 on sums of
// independent random matrices.
//
// It finds functions of a symmetric matrix by the rotations of Jacobi, and it
// draws sums of random symmetric matrices, so that their norms can be compared
// with the bounds of the chapter.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package matrixsums

import (
	"math"
	"math/rand/v2"
)

// Matrix is a square matrix, given by its rows.
type Matrix [][]float64

// Zero returns the n x n matrix of zeros.
func Zero(n int) Matrix {
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]float64, n)
	}
	return a
}

// Diag returns the diagonal matrix with the entries d.
func Diag(d ...float64) Matrix {
	a := Zero(len(d))
	for i, x := range d {
		a[i][i] = x
	}
	return a
}

// Identity returns the n x n identity matrix.
func Identity(n int) Matrix {
	a := Zero(n)
	for i := range a {
		a[i][i] = 1
	}
	return a
}

// Combine returns the matrix s A + t B.
func Combine(s float64, a Matrix, t float64, b Matrix) Matrix {
	c := Zero(len(a))
	for i := range c {
		for j := range c {
			c[i][j] = s*a[i][j] + t*b[i][j]
		}
	}
	return c
}

// Mul returns the product AB.
func Mul(a, b Matrix) Matrix {
	c := Zero(len(a))
	for i := range a {
		for k, x := range a[i] {
			for j, y := range b[k] {
				c[i][j] += x * y
			}
		}
	}
	return c
}

// Trace returns the sum of the diagonal entries.
func Trace(a Matrix) float64 {
	s := 0.0
	for i := range a {
		s += a[i][i]
	}
	return s
}

// outside returns the sum of the squares outside the diagonal and the place
// p < q of the largest entry there.
func outside(a Matrix) (sum float64, p, q int) {
	best := 0.0
	for i := range a {
		for j := i + 1; j < len(a); j++ {
			x := a[i][j] * a[i][j]
			sum += 2 * x
			if x > best {
				best, p, q = x, i, j
			}
		}
	}
	return sum, p, q
}

// Jacobi applies rotations to a copy of the symmetric matrix A until the sum of
// the squares outside the diagonal is at most eta^2. It returns the diagonal d,
// the orthogonal matrix Q with A = Q diag(d) Q^T up to eta, and the number of
// rotations.
func Jacobi(a Matrix, eta float64) (d []float64, qm Matrix, rotations int) {
	n := len(a)
	b := Combine(1, a, 0, a)
	qm = Identity(n)
	for {
		h, p, q := outside(b)
		if h <= eta*eta {
			break
		}
		theta := (b[q][q] - b[p][p]) / (2 * b[p][q])
		tau := math.Copysign(1/(math.Abs(theta)+math.Hypot(theta, 1)), theta)
		c := 1 / math.Hypot(tau, 1)
		s := tau * c
		for j := range b { // the rows p and q of R^T B
			b[p][j], b[q][j] = c*b[p][j]-s*b[q][j], s*b[p][j]+c*b[q][j]
		}
		for i := range b { // the columns p and q of B R and Q R
			b[i][p], b[i][q] = c*b[i][p]-s*b[i][q], s*b[i][p]+c*b[i][q]
			qm[i][p], qm[i][q] = c*qm[i][p]-s*qm[i][q], s*qm[i][p]+c*qm[i][q]
		}
		b[p][q], b[q][p] = 0, 0
		rotations++
	}
	d = make([]float64, n)
	for i := range d {
		d[i] = b[i][i]
	}
	return d, qm, rotations
}

// frobenius returns the Frobenius norm of A.
func frobenius(a Matrix) float64 {
	s := 0.0
	for i := range a {
		for _, x := range a[i] {
			s += x * x
		}
	}
	return math.Sqrt(s)
}

// Function returns f(A) = Q diag(f(d)) Q^T for a symmetric matrix A.
func Function(a Matrix, f func(float64) float64) Matrix {
	d, q, _ := Jacobi(a, 1e-14*frobenius(a))
	b := Zero(len(a))
	for k, x := range d {
		y := f(x)
		for i := range b {
			for j := range b {
				b[i][j] += y * q[i][k] * q[j][k]
			}
		}
	}
	return b
}

// Norm returns the largest absolute value of an eigenvalue of a symmetric
// matrix A.
func Norm(a Matrix) float64 {
	d, _, _ := Jacobi(a, 1e-8*frobenius(a))
	m := 0.0
	for _, x := range d {
		m = max(m, math.Abs(x))
	}
	return m
}

// EdgeSum returns the sum of N matrices e_j e_k^T + e_k e_j^T for uniform
// random pairs j != k, each with a random sign.
func EdgeSum(rng *rand.Rand, n, N int) Matrix {
	s := Zero(n)
	for range N {
		j, k := rng.IntN(n), rng.IntN(n-1)
		if k >= j {
			k++
		}
		x := float64(2*rng.IntN(2) - 1)
		s[j][k] += x
		s[k][j] += x
	}
	return s
}

// Expectation returns the bound sigma sqrt(2 log(2n)) + (M/3) log(2n) for the
// mean of the norm.
func Expectation(sigma, m float64, n int) float64 {
	l := math.Log(2 * float64(n))
	return sigma*math.Sqrt(2*l) + m*l/3
}

// Family is a list of symmetric matrices A_1, A_2, ...
type Family []Matrix

// DiagonalFamily returns the matrices e_i e_i^T.
func DiagonalFamily(n int) Family {
	var f Family
	for i := range n {
		a := Zero(n)
		a[i][i] = 1
		f = append(f, a)
	}
	return f
}

// ToeplitzFamily returns the identity matrix and, for k from 1 to n - 1, the
// matrix with the entry 1 at the places (i, j) with |i - j| = k.
func ToeplitzFamily(n int) Family {
	var f Family
	for k := range n {
		a := Zero(n)
		for i := 0; i+k < n; i++ {
			a[i][i+k], a[i+k][i] = 1, 1
		}
		f = append(f, a)
	}
	return f
}

// FullFamily returns the matrices with the entry 1 at (i, j) and (j, i), for
// all i <= j.
func FullFamily(n int) Family {
	var f Family
	for i := range n {
		for j := i; j < n; j++ {
			a := Zero(n)
			a[i][j], a[j][i] = 1, 1
			f = append(f, a)
		}
	}
	return f
}

// Sigma returns the square root of the norm of the sum of the squares.
func (f Family) Sigma() float64 {
	s := Zero(len(f[0]))
	for _, a := range f {
		s = Combine(1, s, 1, Mul(a, a))
	}
	return math.Sqrt(Norm(s))
}

// Mean returns the mean of the norm of the sum of eps_i A_i for the given
// number of draws of the signs.
func (f Family) Mean(rng *rand.Rand, draws int) float64 {
	total := 0.0
	for range draws {
		s := Zero(len(f[0]))
		for _, a := range f {
			x := float64(2*rng.IntN(2) - 1)
			for i := range a {
				for j, y := range a[i] {
					s[i][j] += x * y
				}
			}
		}
		total += Norm(s)
	}
	return total / float64(draws)
}
