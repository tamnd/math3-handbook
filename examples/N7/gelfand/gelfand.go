// Package gelfand computes the examples of N7 Chapter 11: products in the
// Wiener algebra l^1(Z), the coefficients of 1/f in Wiener's lemma, and the
// square root of a positive matrix (alg:gelf-convolution, alg:gelf-inverse
// and alg:gelf-sqrt).
//
// A sequence with finitely many nonzero terms is a Seq: the term x_n is
// C[n-Lo]. Convolve returns the product (x * y)_n = sum_k x_k y_(n-k).
//
// Inverse samples f(t) = sum_n x_n e^(int) at N equally spaced points, takes
// 1/f at each point, and returns the discrete Fourier coefficients of these
// values for -N/2 < n <= N/2. Each one is the sum of the true coefficients
// c_(n+mN) over all m, so the error decays like the coefficients of 1/f.
//
// SqrtEigen returns the square root of a positive symmetric 2 by 2 matrix
// from its eigenvalues and eigenvectors, and SqrtNewton by the iteration
// X <- (X + X^(-1) T)/2 from X = I.
package gelfand

import (
	"errors"
	"math"
	"math/cmplx"
)

// Seq is a sequence on Z with finitely many nonzero terms x_n = C[n-Lo].
type Seq struct {
	Lo int
	C  []float64
}

// At returns the term x_n.
func (x Seq) At(n int) float64 {
	if n < x.Lo || n >= x.Lo+len(x.C) {
		return 0
	}
	return x.C[n-x.Lo]
}

// Norm returns the l^1 norm sum_n |x_n|.
func (x Seq) Norm() float64 {
	s := 0.0
	for _, c := range x.C {
		s += math.Abs(c)
	}
	return s
}

// Convolve returns the product x * y in l^1(Z).
func Convolve(x, y Seq) Seq {
	if len(x.C) == 0 || len(y.C) == 0 {
		return Seq{}
	}
	// region convolution
	z := Seq{Lo: x.Lo + y.Lo, C: make([]float64, len(x.C)+len(y.C)-1)}
	for i, a := range x.C {
		for j, b := range y.C {
			z.C[i+j] += a * b
		}
	}
	return z
	// endregion
}

// ErrZero reports that f vanishes, or nearly so, at a sample point.
var ErrZero = errors.New("gelfand: f has a zero on the circle")

// fft replaces a, of length a power of 2, by sum_j a_j e^(-2 pi i jk/N).
func fft(a []complex128) {
	n := len(a)
	for i, j := 1, 0; i < n; i++ {
		bit := n >> 1
		for ; j&bit != 0; bit >>= 1 {
			j ^= bit
		}
		j ^= bit
		if i < j {
			a[i], a[j] = a[j], a[i]
		}
	}
	for size := 2; size <= n; size <<= 1 {
		w := cmplx.Exp(complex(0, -2*math.Pi/float64(size)))
		for start := 0; start < n; start += size {
			wk := complex(1, 0)
			for k := range size / 2 {
				u, v := a[start+k], a[start+k+size/2]*wk
				a[start+k], a[start+k+size/2] = u+v, u-v
				wk *= w
			}
		}
	}
}

// Inverse returns the approximate coefficients c_n of 1/f, where
// f(t) = sum_n x_n e^(int), for -N/2 < n <= N/2, from N samples. N must be a
// power of 2. The result r has c_n = r[n+N/2-1].
func Inverse(x Seq, n int) ([]complex128, error) {
	// region inverse
	a := make([]complex128, n)
	for j := range n {
		t := 2 * math.Pi * float64(j) / float64(n)
		f := complex(0, 0)
		for k, c := range x.C {
			f += complex(c, 0) * cmplx.Exp(complex(0, float64(x.Lo+k)*t))
		}
		if cmplx.Abs(f) < 1e-12 {
			return nil, ErrZero
		}
		a[j] = 1 / f
	}
	fft(a)
	c := make([]complex128, n)
	for m := -n/2 + 1; m <= n/2; m++ {
		c[m+n/2-1] = a[(m+n)%n] / complex(float64(n), 0)
	}
	return c, nil
	// endregion
}

// Mat2 is a real 2 by 2 matrix.
type Mat2 [2][2]float64

// Mul returns the product a b.
func (a Mat2) Mul(b Mat2) Mat2 {
	var c Mat2
	for i := range 2 {
		for j := range 2 {
			c[i][j] = a[i][0]*b[0][j] + a[i][1]*b[1][j]
		}
	}
	return c
}

// Inv returns the inverse of a, which must not be singular.
func (a Mat2) Inv() Mat2 {
	d := a[0][0]*a[1][1] - a[0][1]*a[1][0]
	return Mat2{{a[1][1] / d, -a[0][1] / d}, {-a[1][0] / d, a[0][0] / d}}
}

// ErrNotPositive reports a matrix that is not symmetric with eigenvalues >= 0.
var ErrNotPositive = errors.New("gelfand: matrix is not positive")

// SqrtEigen returns the positive square root of a positive symmetric matrix.
func SqrtEigen(t Mat2) (Mat2, error) {
	if t[0][1] != t[1][0] {
		return Mat2{}, ErrNotPositive
	}
	// region sqrt
	p, q, b := t[0][0], t[1][1], t[0][1]
	m, d := (p+q)/2, math.Hypot((p-q)/2, b)
	l1, l2 := m+d, m-d
	if l2 < 0 {
		return Mat2{}, ErrNotPositive
	}
	// a unit eigenvector (c, s) for l1
	theta := 0.5 * math.Atan2(2*b, p-q)
	c, s := math.Cos(theta), math.Sin(theta)
	f1, f2 := math.Sqrt(l1), math.Sqrt(l2)
	// f(T) = f(l1) P1 + f(l2) P2 with P1 = v v^T and P2 = I - P1
	return Mat2{
		{f1*c*c + f2*s*s, (f1 - f2) * c * s},
		{(f1 - f2) * c * s, f1*s*s + f2*c*c},
	}, nil
	// endregion
}

// SqrtNewton returns the square root of a positive definite matrix by n
// steps of X <- (X + X^(-1) T)/2 from X = I.
func SqrtNewton(t Mat2, n int) Mat2 {
	x := Mat2{{1, 0}, {0, 1}}
	for range n {
		y := x.Inv().Mul(t)
		for i := range 2 {
			for j := range 2 {
				x[i][j] = (x[i][j] + y[i][j]) / 2
			}
		}
	}
	return x
}
