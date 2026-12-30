package rng

import (
	"errors"
	"math"
)

// Cholesky returns the lower triangular L with L L^T = S for a symmetric
// positive definite S, or an error when S is not positive definite.
func Cholesky(S [][]float64) ([][]float64, error) {
	n := len(S)
	L := make([][]float64, n)
	for i := range L {
		L[i] = make([]float64, n)
	}
	for j := 0; j < n; j++ {
		d := S[j][j]
		for k := 0; k < j; k++ {
			d -= L[j][k] * L[j][k]
		}
		if d <= 0 {
			return nil, errors.New("rng: matrix is not positive definite")
		}
		L[j][j] = math.Sqrt(d)
		for i := j + 1; i < n; i++ {
			e := S[i][j]
			for k := 0; k < j; k++ {
				e -= L[i][k] * L[j][k]
			}
			L[i][j] = e / L[j][j]
		}
	}
	return L, nil
}

// region gaussvec
// GaussianVector returns mu + L z for a vector z of independent standard
// normals. With L L^T = Sigma, the law is N(mu, Sigma).
func GaussianVector(s Source, mu []float64, L [][]float64) []float64 {
	n := len(mu)
	z := make([]float64, n)
	for i := range z {
		z[i] = Zig128.Normal(s)
	}
	x := make([]float64, n)
	for i := 0; i < n; i++ {
		x[i] = mu[i]
		for k := 0; k <= i; k++ {
			x[i] += L[i][k] * z[k]
		}
	}
	return x
}

// endregion

// region sphere
// Sphere returns a uniform point on the unit sphere in R^d: a standard
// normal vector divided by its length.
func Sphere(s Source, d int) []float64 {
	for {
		x := make([]float64, d)
		r2 := 0.0
		for i := range x {
			x[i] = Zig128.Normal(s)
			r2 += x[i] * x[i]
		}
		if r2 == 0 {
			continue // probability zero for exact normals
		}
		r := math.Sqrt(r2)
		for i := range x {
			x[i] /= r
		}
		return x
	}
}

// endregion

// SphereAngles returns the point of S^2 with a uniform polar angle in
// [0, pi] and a uniform azimuth in [0, 2 pi). Its law is not uniform: it
// puts too much mass near the poles.
func SphereAngles(s Source) []float64 {
	th := math.Pi * Uniform(s)
	ph := 2 * math.Pi * Uniform(s)
	return []float64{math.Sin(th) * math.Cos(ph), math.Sin(th) * math.Sin(ph), math.Cos(th)}
}
