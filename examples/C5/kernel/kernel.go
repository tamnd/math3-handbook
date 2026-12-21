// Package kernel holds the programs of C5 Chapter 11: Gaussian Gram matrices, kernel ridge regression, sequential
// minimal optimization for the dual of the kernel support vector machine, kernel principal components and random
// Fourier features. The data are the simulated rings of Chapter 7, two simulated blobs, the 392 cars of Auto MPG
// that have a horsepower and the 10 mean measurements of the 569 tumours of the WDBC data.
//
// The figure programs figs/C5/c5-krn-*.py compute the same numbers with the helpers in figs/C5/_krn.py.
package kernel

import "math"

// Gaussian returns exp(-|x - y|^2 / (2 s^2)), the Gaussian kernel of width s.
func Gaussian(x, y []float64, s float64) float64 {
	d := 0.0
	for i := range x {
		d += (x[i] - y[i]) * (x[i] - y[i])
	}
	return math.Exp(-d / (2 * s * s))
}

// Linear returns the inner product of x and y.
func Linear(x, y []float64) float64 {
	d := 0.0
	for i := range x {
		d += x[i] * y[i]
	}
	return d
}

// Cross returns the matrix of k(a, b) over the rows a of A and b of B.
func Cross(A, B [][]float64, k func(x, y []float64) float64) [][]float64 {
	K := make([][]float64, len(A))
	for i, a := range A {
		K[i] = make([]float64, len(B))
		for j, b := range B {
			K[i][j] = k(a, b)
		}
	}
	return K
}

// GaussianGram returns the Gram matrix of the Gaussian kernel of width s on the rows of X.
func GaussianGram(X [][]float64, s float64) [][]float64 {
	return Cross(X, X, func(x, y []float64) float64 { return Gaussian(x, y, s) })
}

// GaussianFunc returns the Gaussian kernel of width s as a function of two points.
func GaussianFunc(s float64) func(x, y []float64) float64 {
	return func(x, y []float64) float64 { return Gaussian(x, y, s) }
}
