// Package sensing computes the examples of C6 Chapter 10: basis pursuit by
// splitting (alg:cpsr-basis-pursuit), Prony's method (alg:cpsr-prony),
// iterative hard thresholding (alg:cpsr-hard-thresholding), the constants of
// the theorems, and the experiments with random matrices.
//
// A matrix is a slice of its columns. The random numbers come from the
// generator of the package sparse, and figs/C6 repeats them.
package sensing

import (
	"math"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C6/sparse"
)

// Matrix returns the columns of an m by n matrix of independent normal
// entries with the variance 1/m.
func Matrix(r *sparse.Rand, m, n int) [][]float64 {
	a := make([][]float64, n)
	for j := range a {
		a[j] = make([]float64, m)
		for i := range a[j] {
			a[j][i] = r.Normal() / math.Sqrt(float64(m))
		}
	}
	return a
}

// Image returns Ax.
func Image(a [][]float64, x []float64) []float64 {
	y := make([]float64, len(a[0]))
	for j, c := range x {
		if c != 0 {
			for i, v := range a[j] {
				y[i] += c * v
			}
		}
	}
	return y
}

// Dot returns the product of two real vectors.
func Dot(u, v []float64) float64 {
	s := 0.0
	for i := range u {
		s += u[i] * v[i]
	}
	return s
}

// Distance returns the largest size of an entry of u - v.
func Distance(u, v []float64) float64 {
	d := 0.0
	for i := range u {
		d = max(d, math.Abs(u[i]-v[i]))
	}
	return d
}

// Count draws trials pairs of a random m by n matrix and a random vector x
// with k entries that are not 0, and returns how often the method finds x from
// its data y = Ax, up to 10^-6 in each entry.
func Count(seed uint64, m, n, k, trials int, method func(a [][]float64, y []float64) []float64) int {
	r, found := sparse.Rand(seed), 0
	for range trials {
		a := Matrix(&r, m, n)
		x := r.Sparse(n, k)
		if Distance(method(a, Image(a, x)), x) < 1e-6 {
			found++
		}
	}
	return found
}

// Constants returns C_0 and C_1 of thm:cpsr-stable-recovery for the isometry
// constant d of order 2k.
func Constants(d float64) (c0, c1 float64) {
	rho := math.Sqrt2 * d / (1 - d)
	return 2 * (1 + rho) / (1 - rho), 4 * math.Sqrt(1+d) / (1 - d) / (1 - rho)
}

// Rows returns the number of rows that thm:cpsr-gaussian asks for, so that the
// isometry constant of order s is at most d with probability 1 - eta.
func Rows(d float64, s, n int, eta float64) float64 {
	return 24 / (d * d) * (float64(s)*math.Log(9*math.E*float64(n)/float64(s)) + math.Log(2/eta))
}

// Lower returns the lower bound of thm:cpsr-lower-bound for the rows.
func Lower(k, n int) float64 {
	return float64(k) * math.Log(float64(n)/float64(4*k)) / math.Log(9)
}

// Noisy returns the vector z of smallest 1-norm with |Az - y| = eps, for eps
// below |y|. It solves the lasso with the parameter l by changes of one entry at
// a time, and finds l by bisection.
func Noisy(a [][]float64, y []float64, eps float64) (z []float64, l float64) {
	z = make([]float64, len(a))
	low, high := 0.0, 0.0
	for _, c := range a {
		high = max(high, math.Abs(Dot(c, y)))
	}
	for range 45 {
		l = (low + high) / 2
		r := Image(a, z)
		for i := range r {
			r[i] = y[i] - r[i]
		}
		for range 5000 {
			change := 0.0
			for j, c := range a {
				d := Dot(c, c)
				v := sparse.Soft(Dot(c, r)+d*z[j], l) / d
				for i := range r {
					r[i] -= (v - z[j]) * c[i]
				}
				change, z[j] = max(change, math.Abs(v-z[j])), v
			}
			if change < 1e-12 {
				break
			}
		}
		if math.Sqrt(Dot(r, r)) > eps {
			high = l
		} else {
			low = l
		}
	}
	return z, l
}

// Hard keeps the k entries of v of largest size and sets the others to 0.
func Hard(v []float64, k int) []float64 {
	order := make([]int, len(v))
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(i, j int) bool { return math.Abs(v[order[i]]) > math.Abs(v[order[j]]) })
	x := make([]float64, len(v))
	for _, i := range order[:k] {
		x[i] = v[i]
	}
	return x
}

// region threshold

// Threshold runs n steps of iterative hard thresholding for y = Ax, where x
// has at most k entries that are not 0.
func Threshold(a [][]float64, y []float64, k, n int) []float64 {
	x := make([]float64, len(a))
	for range n {
		r := Image(a, x)
		for i := range r {
			r[i] = y[i] - r[i]
		}
		u := make([]float64, len(a))
		for j := range a {
			u[j] = x[j] + Dot(a[j], r)
		}
		x = Hard(u, k)
	}
	return x
}

// endregion
