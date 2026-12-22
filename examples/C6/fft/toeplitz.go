package fft

import "math"

// A Circulant multiplies by a circulant matrix or its inverse. It keeps the eigenvalues, the transform of the first
// column.
type Circulant struct{ Eigenvalues []complex128 }

// NewCirculant returns the circulant matrix with the first column c.
func NewCirculant(c []float64) Circulant { return Circulant{Mixed(complexes(c, len(c)))} }

// Mul returns the product of the matrix with x. A shorter x is continued by zeros.
func (c Circulant) Mul(x []float64) []float64 {
	return c.apply(x, func(v, e complex128) complex128 { return v * e })
}

// Solve returns the product of the inverse matrix with x.
func (c Circulant) Solve(x []float64) []float64 {
	return c.apply(x, func(v, e complex128) complex128 { return v / e })
}

func (c Circulant) apply(x []float64, f func(v, e complex128) complex128) []float64 {
	X := Mixed(complexes(x, len(c.Eigenvalues)))
	for k, e := range c.Eigenvalues {
		X[k] = f(X[k], e)
	}
	y := make([]float64, len(X))
	for n, v := range Inverse(X) {
		y[n] = real(v)
	}
	return y
}

// Embed returns the circulant matrix of the length L ≥ 2N − 1 with the symmetric Toeplitz matrix of the first column
// t in its upper left corner.
func Embed(t []float64, L int) Circulant {
	c := make([]float64, L)
	copy(c, t)
	for n := 1; n < len(t); n++ {
		c[L-n] = t[n]
	}
	return NewCirculant(c)
}

// StrangColumn returns the first column of Strang's circulant matrix for the symmetric Toeplitz matrix with the first
// column t.
func StrangColumn(t []float64) []float64 {
	N := len(t)
	c := make([]float64, N)
	for n := range c {
		c[n] = t[min(n, N-n)]
	}
	return c
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i, v := range x {
		s += v * y[i]
	}
	return s
}

// PCG solves Ax = b by preconditioned conjugate gradients from x = 0, where mul multiplies by A and solve by the
// inverse of the preconditioner. It stops when the residual is at most tol times b in the 2-norm, and it returns x
// with the number of steps.
func PCG(mul, solve func([]float64) []float64, b []float64, tol float64) ([]float64, int) {
	x := make([]float64, len(b))
	r := append([]float64(nil), b...)
	z := solve(r)
	p := append([]float64(nil), z...)
	rz, end := dot(r, z), tol*math.Sqrt(dot(b, b))
	for step := 1; ; step++ {
		q := mul(p)
		a := rz / dot(p, q)
		for i := range x {
			x[i] += a * p[i]
			r[i] -= a * q[i]
		}
		if math.Sqrt(dot(r, r)) <= end || step > 10*len(b) {
			return x, step
		}
		z = solve(r)
		next := dot(r, z)
		for i := range p {
			p[i] = z[i] + next/rz*p[i]
		}
		rz = next
	}
}

// Geometric returns the first column 1, rho, rho², ... of the Toeplitz matrix with the entries rho^|j−k|.
func Geometric(N int, rho float64) []float64 {
	t := make([]float64, N)
	v := 1.0
	for k := range t {
		t[k] = v
		v *= rho
	}
	return t
}

// SolveToeplitz solves the system with the symmetric Toeplitz matrix of the first column t and the right side b, and
// returns the solution and the steps of PCG without a preconditioner and with Strang's circulant matrix.
func SolveToeplitz(t, b []float64, tol float64) (x []float64, plain, circulant int) {
	N := len(b)
	T, C := Embed(t, 2*N), NewCirculant(StrangColumn(t))
	mul := func(v []float64) []float64 { return T.Mul(v)[:N] }
	_, plain = PCG(mul, func(v []float64) []float64 { return append([]float64(nil), v...) }, b, tol)
	x, circulant = PCG(mul, C.Solve, b, tol)
	return x, plain, circulant
}

// Negatives returns the number of negative eigenvalues of the symmetric matrix a, by Sylvester's law of inertia from
// the pivots of an LDLᵀ factorization without row exchanges. It destroys a.
func Negatives(a [][]float64) int {
	n, count := len(a), 0
	for k := range n {
		if a[k][k] < 0 {
			count++
		}
		for i := k + 1; i < n; i++ {
			f := a[i][k] / a[k][k]
			for j := k + 1; j <= i; j++ {
				a[i][j] -= f * a[j][k]
			}
		}
	}
	return count
}
