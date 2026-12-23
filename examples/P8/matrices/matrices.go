// Package matrices computes the examples of P8 Chapter 6 on random matrices.
//
// It finds the largest and the smallest singular value of a matrix by the
// power method, collects separated points of the sphere by a random search, and
// finds the two groups of a random network from an eigenvector.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package matrices

import (
	"math"
	"math/rand/v2"
	"slices"
)

// Dot returns the inner product of x and y, which have the same length.
func Dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Unit divides x by its Euclidean length, in place, and returns x.
func Unit(x []float64) []float64 {
	l := math.Sqrt(Dot(x, x))
	for i := range x {
		x[i] /= l
	}
	return x
}

// Direction returns a uniform random point of the unit sphere of R^n.
func Direction(rng *rand.Rand, n int) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = rng.NormFloat64()
	}
	return Unit(x)
}

// Signs returns an m x n matrix of independent random signs.
func Signs(rng *rand.Rand, m, n int) [][]float64 {
	a := make([][]float64, m)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = float64(2*rng.IntN(2) - 1)
		}
	}
	return a
}

// Apply returns the product of the matrix a and the vector x.
func Apply(a [][]float64, x []float64) []float64 {
	y := make([]float64, len(a))
	for i, row := range a {
		y[i] = Dot(row, x)
	}
	return y
}

// Gram returns the product of the transpose of a and a.
func Gram(a [][]float64) [][]float64 {
	n := len(a[0])
	s := make([][]float64, n)
	for i := range s {
		s[i] = make([]float64, n)
	}
	for _, row := range a {
		for i, v := range row {
			for j, w := range row {
				s[i][j] += v * w
			}
		}
	}
	return s
}

// Cholesky returns the lower triangular matrix l with s = l l^T for a
// symmetric positive definite matrix s.
func Cholesky(s [][]float64) [][]float64 {
	l := make([][]float64, len(s))
	for i := range s {
		l[i] = make([]float64, len(s))
		for j := range i {
			l[i][j] = (s[i][j] - Dot(l[i][:j], l[j][:j])) / l[j][j]
		}
		l[i][i] = math.Sqrt(s[i][i] - Dot(l[i][:i], l[i][:i]))
	}
	return l
}

// Solve returns z with l l^T z = y for a lower triangular matrix l.
func Solve(l [][]float64, y []float64) []float64 {
	z := slices.Clone(y)
	for i := range z {
		z[i] = (z[i] - Dot(l[i][:i], z[:i])) / l[i][i]
	}
	for i := len(z) - 1; i >= 0; i-- {
		z[i] /= l[i][i]
		for j := range i {
			z[j] -= l[i][j] * z[i]
		}
	}
	return z
}

// Singular returns estimates of the largest and the smallest singular value of
// a after k steps of the power method. The columns of a are independent. The
// first number is never above the largest singular value and the second one
// never below the smallest, apart from rounding.
func Singular(rng *rand.Rand, a [][]float64, k int) (largest, smallest float64) {
	s := Gram(a)
	l := Cholesky(s)
	x := Direction(rng, len(s))
	y := slices.Clone(x)
	for range k {
		x = Unit(Apply(s, x))
		y = Unit(Solve(l, y))
	}
	ax, ay := Apply(a, x), Apply(a, y)
	return math.Sqrt(Dot(ax, ax)), math.Sqrt(Dot(ay, ay))
}

// Net returns points of the unit sphere of R^n with all distances at least
// eps. It stops when the given number of draws in a row have found no new
// point. The points are a net of the draws, and not always of the sphere.
func Net(rng *rand.Rand, n int, eps float64, failures int) [][]float64 {
	var net [][]float64
	for failed := 0; failed < failures; {
		x := Direction(rng, n)
		if Distance(x, net) >= eps {
			net = append(net, x)
			failed = 0
		} else {
			failed++
		}
	}
	return net
}

// Distance returns the least distance from x to a point of the list, and
// infinity for the empty list.
func Distance(x []float64, list [][]float64) float64 {
	best := math.Inf(1)
	for _, p := range list {
		d := 0.0
		for i := range x {
			d += (x[i] - p[i]) * (x[i] - p[i])
		}
		best = min(best, d)
	}
	return math.Sqrt(best)
}

// Network returns the table of a random network of n people, where n is even.
// The first n/2 people are one group. Two people know each other with the
// probability p in one group and q in different groups, also on the diagonal.
func Network(rng *rand.Rand, n int, p, q float64) [][]float64 {
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range i + 1 {
			prob := q
			if (i < n/2) == (j < n/2) {
				prob = p
			}
			if rng.Float64() < prob {
				a[i][j], a[j][i] = 1, 1
			}
		}
	}
	return a
}

// Second returns the second largest eigenvalue of the symmetric matrix a with
// a unit eigenvector. It takes the given number of Lanczos steps.
func Second(rng *rand.Rand, a [][]float64, steps int) (float64, []float64) {
	q := Direction(rng, len(a))
	var basis [][]float64
	var d, e []float64 // the diagonal and the entries beside it
	for range min(steps, len(a)) {
		basis = append(basis, q)
		z := Apply(a, q)
		d = append(d, Dot(z, q))
		for range 2 {
			for _, b := range basis {
				c := Dot(z, b)
				for j := range z {
					z[j] -= c * b[j]
				}
			}
		}
		l := math.Sqrt(Dot(z, z))
		if l < 1e-9 {
			break
		}
		e = append(e, l)
		q = Unit(z)
	}
	k := len(d)
	// Bisection: above(x) is the number of eigenvalues of the small matrix above x.
	above := func(x float64) int {
		count, v := 0, 1.0
		for i := range k {
			w := d[i] - x
			if i > 0 {
				w -= e[i-1] * e[i-1] / v
			}
			if w == 0 {
				w = 1e-300
			}
			if w > 0 {
				count++
			}
			v = w
		}
		return count
	}
	hi := 0.0
	for _, row := range a {
		s := 0.0
		for _, v := range row {
			s += math.Abs(v)
		}
		hi = max(hi, s)
	}
	lo := -hi
	for range 100 {
		if x := (lo + hi) / 2; above(x) >= 2 {
			lo = x
		} else {
			hi = x
		}
	}
	// Inverse iteration for the small matrix, which is shifted a little.
	t := make([][]float64, k)
	for i := range t {
		t[i] = make([]float64, k)
		t[i][i] = d[i] - lo - 1e-10
		if i > 0 {
			t[i][i-1], t[i-1][i] = e[i-1], e[i-1]
		}
	}
	s := Direction(rng, k)
	for range 3 {
		s = Unit(eliminate(t, s))
	}
	w := make([]float64, len(a))
	for i, b := range basis {
		for j := range w {
			w[j] += s[i] * b[j]
		}
	}
	return lo, Unit(w)
}

// eliminate solves t x = y for a tridiagonal matrix t by Gaussian elimination
// with row exchanges.
func eliminate(t [][]float64, y []float64) []float64 {
	k := len(t)
	m, x := make([][]float64, k), slices.Clone(y)
	for i := range t {
		m[i] = slices.Clone(t[i])
	}
	for i := range k - 1 {
		if math.Abs(m[i+1][i]) > math.Abs(m[i][i]) {
			m[i], m[i+1] = m[i+1], m[i]
			x[i], x[i+1] = x[i+1], x[i]
		}
		f := m[i+1][i] / m[i][i]
		for j := i; j < min(k, i+3); j++ {
			m[i+1][j] -= f * m[i][j]
		}
		x[i+1] -= f * x[i]
	}
	for i := k - 1; i >= 0; i-- {
		for j := i + 1; j < min(k, i+3); j++ {
			x[i] -= m[i][j] * x[j]
		}
		x[i] /= m[i][i]
	}
	return x
}

// Errors returns the number of people that the signs of w put in the wrong
// group, for the better of the two names of the groups. The groups are those
// of Network.
func Errors(w []float64) int {
	wrong := 0
	for i, v := range w {
		if (v > 0) != (i < len(w)/2) {
			wrong++
		}
	}
	return min(wrong, len(w)-wrong)
}
