package spectral

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/describe"
)

// Laplacian returns the unnormalized Laplacian L = D - W.
func Laplacian(g *Graph) [][]float64 {
	L := g.Dense()
	d := g.Degrees()
	for i := range L {
		for j := range L[i] {
			L[i][j] = -L[i][j]
		}
		L[i][i] = d[i]
	}
	return L
}

// SymLaplacian returns the normalized Laplacian L_sym = D^{-1/2} L D^{-1/2} = I - D^{-1/2} W D^{-1/2}. Every
// degree must be positive.
func SymLaplacian(g *Graph) [][]float64 {
	L := Laplacian(g)
	d := g.Degrees()
	for i := range L {
		for j := range L[i] {
			L[i][j] /= math.Sqrt(d[i] * d[j])
		}
	}
	return L
}

// RWLaplacian returns the random walk Laplacian L_rw = D^{-1} L = I - D^{-1} W, which is not symmetric.
func RWLaplacian(g *Graph) [][]float64 {
	L := Laplacian(g)
	d := g.Degrees()
	for i := range L {
		for j := range L[i] {
			L[i][j] /= d[i]
		}
	}
	return L
}

// MulSym sets y = L_sym x without forming the matrix. The slice s holds the numbers 1/sqrt(d_i).
func (g *Graph) MulSym(s, x, y []float64) {
	for i := range y {
		acc := 0.0
		for t, j := range g.Nbr[i] {
			acc += g.Wt[i][t] * s[j] * x[j]
		}
		y[i] = x[i] - s[i]*acc
	}
}

// InvSqrtDegrees returns the numbers 1/sqrt(d_i).
func (g *Graph) InvSqrtDegrees() []float64 {
	d := g.Degrees()
	s := make([]float64, len(d))
	for i := range d {
		s[i] = 1 / math.Sqrt(d[i])
	}
	return s
}

// Smallest returns the eigenvalues of the symmetric matrix A in increasing order and the matrix whose column k is a
// unit eigenvector for value k, by the Jacobi method of describe.Eigen. It suits matrices of a few hundred rows.
func Smallest(A [][]float64) ([]float64, [][]float64) {
	ev, V := describe.Eigen(A)
	n := len(ev)
	up := make([]float64, n)
	U := make([][]float64, n)
	for i := range U {
		U[i] = make([]float64, n)
	}
	for k := range ev {
		up[k] = ev[n-1-k]
		for i := range U {
			U[i][k] = V[i][n-1-k]
		}
	}
	return up, U
}

// Quadratic returns the sum over the edges of w_ij (f_i - f_j)^2, which is f^T L f, and the sum of
// w_ij (f_i/sqrt(d_i) - f_j/sqrt(d_j))^2, which is f^T L_sym f.
func (g *Graph) Quadratic(f []float64) (plain, sym float64) {
	s := g.InvSqrtDegrees()
	for i := range g.Nbr {
		for t, j := range g.Nbr[i] {
			if j > i {
				a, b := f[i]-f[j], s[i]*f[i]-s[j]*f[j]
				plain += g.Wt[i][t] * a * a
				sym += g.Wt[i][t] * b * b
			}
		}
	}
	return plain, sym
}
