// Package recovery computes the examples of P8 Chapter 11: the matrix of the
// second moments of a sample, its first component, and sparse vectors that are
// found from few linear measurements by the least l1 norm.
package recovery

import (
	"errors"
	"math"
	"math/rand/v2"
)

// Dot returns the scalar product of x and y.
func Dot(x, y []float64) float64 {
	s := 0.0
	for i, a := range x {
		s += a * y[i]
	}
	return s
}

// Norm returns the Euclidean length of x.
func Norm(x []float64) float64 { return math.Sqrt(Dot(x, x)) }

// Norm1 returns the sum of the absolute values of x.
func Norm1(x []float64) float64 {
	s := 0.0
	for _, a := range x {
		s += math.Abs(a)
	}
	return s
}

// Distance returns the Euclidean distance of x and y.
func Distance(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += (x[i] - y[i]) * (x[i] - y[i])
	}
	return math.Sqrt(s)
}

// Gauss returns an m by n matrix with independent N(0, 1) entries.
func Gauss(rng *rand.Rand, m, n int) [][]float64 {
	a := make([][]float64, m)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = rng.NormFloat64()
		}
	}
	return a
}

// Apply returns the vector Ax.
func Apply(a [][]float64, x []float64) []float64 {
	y := make([]float64, len(a))
	for i, row := range a {
		y[i] = Dot(row, x)
	}
	return y
}

// SecondMoment returns the mean of the matrices x x^T over the sample.
func SecondMoment(sample [][]float64) [][]float64 {
	n := len(sample[0])
	s := make([][]float64, n)
	for i := range s {
		s[i] = make([]float64, n)
	}
	for _, x := range sample {
		for i, a := range x {
			if a == 0 {
				continue
			}
			for j := 0; j <= i; j++ {
				s[i][j] += a * x[j]
			}
		}
	}
	for i := range s {
		for j := 0; j <= i; j++ {
			s[i][j] /= float64(len(sample))
			s[j][i] = s[i][j]
		}
	}
	return s
}

// Minus returns s - v for a diagonal matrix v, which is given by its diagonal.
func Minus(s [][]float64, v []float64) [][]float64 {
	d := make([][]float64, len(s))
	for i := range s {
		d[i] = append([]float64(nil), s[i]...)
		d[i][i] -= v[i]
	}
	return d
}

// Power does k steps of the power method for the symmetric matrix s and returns
// |sx| and x for the last unit vector x. The number is at most the norm of s.
func Power(rng *rand.Rand, s [][]float64, k int) (float64, []float64) {
	x := Gauss(rng, 1, len(s))[0]
	length := Norm(x)
	for range k {
		for i := range x {
			x[i] /= length
		}
		y := Apply(s, x)
		if length = Norm(y); length == 0 {
			return 0, x
		}
		x = y
	}
	for i := range x {
		x[i] /= length
	}
	return length, x
}

// Missing draws samples of the given size from {0, ..., n-1} and returns the
// share of the samples that miss at least one value.
func Missing(rng *rand.Rand, n, size, trials int) float64 {
	miss := 0
	for range trials {
		seen, left := make([]bool, n), n
		for range size {
			if j := rng.IntN(n); !seen[j] {
				seen[j] = true
				left--
			}
		}
		if left > 0 {
			miss++
		}
	}
	return float64(miss) / float64(trials)
}

// Groups draws a sample e_i u + g_i with random signs e_i and standard Gaussian
// vectors g_i. It returns the sample and the signs.
func Groups(rng *rand.Rand, u []float64, size int) ([][]float64, []float64) {
	xs, e := Gauss(rng, size, len(u)), make([]float64, size)
	for i, x := range xs {
		e[i] = float64(2*rng.IntN(2) - 1)
		for j := range x {
			x[j] += e[i] * u[j]
		}
	}
	return xs, e
}

// Orthonormal makes the rows of a orthonormal and changes b so that Ax = b has
// the same solutions. It returns an error if the rows are dependent.
func Orthonormal(a [][]float64, b []float64) (q [][]float64, c []float64, err error) {
	for i, row := range a {
		v, d := append([]float64(nil), row...), b[i]
		for range 2 {
			for k, u := range q {
				f := Dot(u, v)
				d -= f * c[k]
				for j := range v {
					v[j] -= f * u[j]
				}
			}
		}
		l := Norm(v)
		if l <= 1e-12*Norm(row) {
			return nil, nil, errors.New("recovery: the rows are dependent")
		}
		for j := range v {
			v[j] /= l
		}
		q, c = append(q, v), append(c, d/l)
	}
	return q, c, nil
}

// LeastL1 looks for the solution of Ax = b with the least l1 norm. The rows of q
// are orthonormal, and qx = c has the same solutions as Ax = b. It returns the
// last point y, which is a solution, the length of y - x and the number of steps.
func LeastL1(q [][]float64, c []float64, tol float64, limit int) (y []float64, gap float64, steps int) {
	n := len(q[0])
	x, z := make([]float64, n), make([]float64, n)
	y = make([]float64, n)
	for steps = 1; ; steps++ {
		for i, v := range z {
			x[i] = math.Copysign(max(math.Abs(v)-1, 0), v)
			y[i] = 2*x[i] - v
		}
		for k, row := range q {
			f := Dot(row, y) - c[k]
			for i, v := range row {
				y[i] -= f * v
			}
		}
		gap = Distance(x, y)
		if gap <= tol || steps == limit {
			return y, gap, steps
		}
		for i := range z {
			z[i] += y[i] - x[i]
		}
	}
}

// LeastOfBases returns the solution of Ax = b with the least l1 norm among the
// solutions that vanish outside m columns. It needs m by m systems for all sets
// of m columns, so it is for small matrices only.
func LeastOfBases(a [][]float64, b []float64) []float64 {
	m, n := len(a), len(a[0])
	var best []float64
	set := make([]int, m)
	var walk func(k, from int)
	walk = func(k, from int) {
		if k < m {
			for j := from; j < n; j++ {
				set[k] = j
				walk(k+1, j+1)
			}
			return
		}
		if v := solve(a, set, b); v != nil {
			x := make([]float64, n)
			for i, j := range set {
				x[j] = v[i]
			}
			if best == nil || Norm1(x) < Norm1(best) {
				best = x
			}
		}
	}
	walk(0, 0)
	return best
}

// solve solves the square system of the given columns by elimination with
// pivots. It returns nil if a pivot is too small.
func solve(a [][]float64, cols []int, b []float64) []float64 {
	m := len(a)
	w := make([][]float64, m)
	for i := range w {
		for _, j := range cols {
			w[i] = append(w[i], a[i][j])
		}
		w[i] = append(w[i], b[i])
	}
	for k := range w {
		p := k
		for i := k; i < m; i++ {
			if math.Abs(w[i][k]) > math.Abs(w[p][k]) {
				p = i
			}
		}
		if math.Abs(w[p][k]) < 1e-10 {
			return nil
		}
		w[k], w[p] = w[p], w[k]
		for i := range w {
			if i != k {
				f := w[i][k] / w[k][k]
				for j := k; j <= m; j++ {
					w[i][j] -= f * w[k][j]
				}
			}
		}
	}
	v := make([]float64, m)
	for k := range v {
		v[k] = w[k][m] / w[k][k]
	}
	return v
}

// Sparse returns a vector with s nonzero coordinates at random places, with
// N(0, 1) values.
func Sparse(rng *rand.Rand, n, s int) []float64 {
	x := make([]float64, n)
	for _, j := range rng.Perm(n)[:s] {
		x[j] = rng.NormFloat64()
	}
	return x
}

// Successes draws a sparse vector and an m by n Gaussian matrix for each trial.
// It counts the trials in which the last point of LeastL1 has a distance of at
// most 0.001|x| from the vector x.
func Successes(rng *rand.Rand, n, s, m, trials, limit int) int {
	good := 0
	for range trials {
		x, a := Sparse(rng, n, s), Gauss(rng, m, n)
		q, c, err := Orthonormal(a, Apply(a, x))
		if err != nil {
			continue
		}
		y, _, _ := LeastL1(q, c, 1e-5, limit)
		if Distance(x, y) <= 1e-3*Norm(x) {
			good++
		}
	}
	return good
}

// WidthBound returns the bound 2s log(n/s) + 5s/4 for the squared width of the
// descent cone of the l1 norm at a vector with s nonzero coordinates.
func WidthBound(n, s int) float64 {
	return 2*float64(s)*math.Log(float64(n)/float64(s)) + 1.25*float64(s)
}

// BestWidthBound returns the least value over tau >= 0 of
// s(1 + tau^2) + (n - s) E(|g| - tau)_+^2, by a search with golden sections.
func BestWidthBound(n, s int) float64 {
	f := func(tau float64) float64 {
		tail := math.Erfc(tau / math.Sqrt2)
		density := math.Exp(-tau*tau/2) / math.Sqrt(2*math.Pi)
		mean := (1+tau*tau)*tail - 2*tau*density
		return float64(s)*(1+tau*tau) + float64(n-s)*mean
	}
	lo, hi, r := 0.0, 10.0, (math.Sqrt(5)-1)/2
	for range 100 {
		a, b := hi-r*(hi-lo), lo+r*(hi-lo)
		if f(a) < f(b) {
			hi = b
		} else {
			lo = a
		}
	}
	return f(lo)
}
