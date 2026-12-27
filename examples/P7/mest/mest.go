// Package mest computes the examples of P7 Chapter 5 on estimators that solve
// an equation or maximize a criterion.
//
// It solves estimating equations by Newton's method, gives the sandwich for
// their standard errors, finds Huber's estimate by weighted means in a loop,
// computes the constants of Huber's theorem, and takes medians of means.
package mest

import (
	"errors"
	"math"
	"slices"
)

// Newcomb has the 66 passage times of light of 1882, as printed in Table 5 of
// Stigler 1977. A value x stands for 24.8 + x/1000 millionths of a second.
var Newcomb = []float64{
	28, 26, 33, 24, 34, -44, 27, 16, 40, -2, 29, 22, 24, 21, 25, 30, 23, 29, 31, 19,
	24, 20, 36, 32, 36, 28, 25, 21, 28, 29, 37, 25, 28, 26, 30, 32, 36, 26, 30, 22,
	36, 23, 27, 27, 28, 27, 31, 27, 26, 33, 26, 32, 32, 24, 39, 28, 24, 25, 32, 25,
	29, 27, 28, 29, 16, 23,
}

// Breaks has the numbers of warp breaks on 18 looms with low tension and on
// 18 looms with high tension (Tippett 1950, page 106).
var Breaks = [2][]float64{
	{26, 30, 54, 25, 70, 52, 51, 26, 67, 27, 14, 29, 19, 29, 31, 41, 20, 44},
	{36, 21, 24, 18, 10, 43, 28, 15, 26, 20, 21, 24, 17, 13, 15, 15, 16, 28},
}

// Phi is the distribution function of the standard normal law.
func Phi(x float64) float64 { return math.Erfc(-x/math.Sqrt2) / 2 }

// Density is the density of the standard normal law.
func Density(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }

// Mean returns the mean of the data.
func Mean(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v
	}
	return s / float64(len(x))
}

// Median returns the middle value of the data, or the mean of the two middle
// values if the number of data is even.
func Median(x []float64) float64 {
	y := slices.Sorted(slices.Values(x))
	n := len(y)
	return (y[(n-1)/2] + y[n/2]) / 2
}

// MAD returns the median of the distances to the median.
func MAD(x []float64) float64 {
	m, d := Median(x), make([]float64, len(x))
	for i, v := range x {
		d[i] = math.Abs(v - m)
	}
	return Median(d)
}

// Clip is Huber's function: x between -k and k, and the nearest of the two
// numbers -k and k outside.
func Clip(x, k float64) float64 { return math.Max(-k, math.Min(k, x)) }

// Criterion is the sum of Huber's criterion for the center theta and the cut c.
func Criterion(x []float64, theta, c float64) float64 {
	sum := 0.0
	for _, v := range x {
		if r := math.Abs(v - theta); r <= c {
			sum += r * r / 2
		} else {
			sum += c*r - c*c/2
		}
	}
	return sum
}

// Huber returns the centers of the loop of weighted means, from the start
// theta to the last round, for the cut c.
func Huber(x []float64, theta, c float64, rounds int) []float64 {
	path := []float64{theta}
	// region irls
	for range rounds {
		num, den := 0.0, 0.0
		for _, v := range x {
			w := 1.0
			if r := math.Abs(v - theta); r > c {
				w = c / r // the weight psi(r)/r
			}
			num += w * v
			den += w
		}
		theta = num / den
		path = append(path, theta)
	}
	// endregion
	return path
}

// Mat is a square matrix with its rows.
type Mat [][]float64

// NewMat returns the zero matrix with k rows.
func NewMat(k int) Mat {
	m := make(Mat, k)
	for i := range m {
		m[i] = make([]float64, k)
	}
	return m
}

// Inverse returns the inverse of a by Gauss-Jordan elimination with row swaps.
func Inverse(a Mat) (Mat, error) {
	k := len(a)
	w, inv := NewMat(k), NewMat(k)
	for i := range a {
		copy(w[i], a[i])
		inv[i][i] = 1
	}
	for j := range k {
		p := j
		for i := j; i < k; i++ {
			if math.Abs(w[i][j]) > math.Abs(w[p][j]) {
				p = i
			}
		}
		if w[p][j] == 0 {
			return nil, errors.New("mest: the matrix is not invertible")
		}
		w[j], w[p], inv[j], inv[p] = w[p], w[j], inv[p], inv[j]
		d := w[j][j]
		for c := range k {
			w[j][c] /= d
			inv[j][c] /= d
		}
		for i := range k {
			if f := w[i][j]; i != j && f != 0 {
				for c := range k {
					w[i][c] -= f * w[j][c]
					inv[i][c] -= f * inv[j][c]
				}
			}
		}
	}
	return inv, nil
}

// Equation gives psi_theta(x) and the matrix of its derivatives in theta.
type Equation[X any] func(x X, theta []float64) (psi []float64, dpsi Mat)

// sums returns the mean of psi, the matrix V (minus the mean derivative) and
// the matrix S (the mean of psi psi') at theta.
func sums[X any](data []X, eq Equation[X], theta []float64) (g []float64, v, s Mat) {
	k, n := len(theta), float64(len(data))
	g, v, s = make([]float64, k), NewMat(k), NewMat(k)
	for _, x := range data {
		psi, d := eq(x, theta)
		for i := range k {
			g[i] += psi[i] / n
			for j := range k {
				v[i][j] -= d[i][j] / n
				s[i][j] += psi[i] * psi[j] / n
			}
		}
	}
	return g, v, s
}

// Step returns the point after one step of Newton's method from theta.
func Step[X any](data []X, eq Equation[X], theta []float64) ([]float64, error) {
	g, v, _ := sums(data, eq, theta)
	inv, err := Inverse(v)
	if err != nil {
		return nil, err
	}
	next := slices.Clone(theta)
	for i := range next {
		for j := range g {
			next[i] += inv[i][j] * g[j]
		}
	}
	return next, nil
}

// Solve repeats the step until it moves theta by less than 1e-12.
func Solve[X any](data []X, eq Equation[X], theta []float64) ([]float64, error) {
	for range 100 {
		next, err := Step(data, eq, theta)
		if err != nil {
			return nil, err
		}
		size := 0.0
		for i := range next {
			size = math.Max(size, math.Abs(next[i]-theta[i]))
		}
		if theta = next; size < 1e-12 {
			return theta, nil
		}
	}
	return nil, errors.New("mest: no convergence in 100 steps")
}

// Sandwich returns the estimate of the covariance matrix of the zero theta,
// which is the sandwich divided by the number of data.
func Sandwich[X any](data []X, eq Equation[X], theta []float64) (Mat, error) {
	n, k, c := float64(len(data)), len(theta), NewMat(len(theta))
	// region sandwich
	_, v, s := sums(data, eq, theta)
	inv, err := Inverse(v)
	if err != nil {
		return nil, err
	}
	for i := range k {
		for j := range k {
			for a := range k {
				for b := range k {
					c[i][j] += inv[i][a] * s[a][b] * inv[j][b] / n
				}
			}
		}
	}
	// endregion
	return c, nil
}

// MedianOfMeans returns the median of the means of K blocks of equal size, in
// the order of the data. The number of data must be a multiple of K.
func MedianOfMeans(x []float64, K int) float64 {
	b, z := len(x)/K, make([]float64, K)
	for j := range z {
		z[j] = Mean(x[j*b : (j+1)*b])
	}
	return Median(z)
}

// Constant returns Huber's constant k for the share eps of wrong data: the
// solution of 2 phi(k)/k - 2 Phi(-k) = eps/(1 - eps), whose left side falls.
func Constant(eps float64) float64 {
	lo, hi := 1e-9, 40.0
	for range 200 {
		mid := (lo + hi) / 2
		if 2*Density(mid)/mid-2*Phi(-mid) > eps/(1-eps) {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// Second returns E min(Z^2, k^2) for a standard normal Z.
func Second(k float64) float64 {
	return 2*Phi(k) - 1 - 2*k*Density(k) + 2*k*k*Phi(-k)
}

// Largest returns the largest variance of the limit law of Huber's estimator
// with the constant k, over the neighbourhood with the share eps.
func Largest(k, eps float64) float64 {
	p := 2*Phi(k) - 1
	return ((1-eps)*Second(k) + eps*k*k) / ((1 - eps) * (1 - eps) * p * p)
}
