// Package convexdist computes the examples of P8 Chapter 4 on Talagrand's
// convex distance inequality.
//
// It finds the convex distance from a point to a finite set as the least norm
// in the convex hull of the patterns of difference, with a lower bound and an
// upper bound for the error. It also computes the three functions that the
// chapter treats: the norm of a matrix of random signs, the length of a
// longest increasing chain of points, and the length of a short tour.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package convexdist

import (
	"math"
	"math/rand/v2"
	"slices"
	"sort"
)

// Pattern returns the vector with a 1 where x and y differ and 0 elsewhere.
func Pattern(x, y []int) []float64 {
	u := make([]float64, len(x))
	for i := range x {
		if x[i] != y[i] {
			u[i] = 1
		}
	}
	return u
}

// Dot returns the inner product of x and y, which have the same length.
func Dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// region leastnorm

// LeastNorm returns numbers lower <= d <= upper with upper - lower <= tol,
// where d is the least length of a point in the convex hull of us. The vectors
// us are not empty and have no negative entries, and tol > 0.
func LeastNorm(us [][]float64, tol float64) (lower, upper float64) {
	w := make([]float64, len(us)) // the weights of the point v
	first := 0
	for j := range us {
		if Dot(us[j], us[j]) < Dot(us[first], us[first]) {
			first = j
		}
	}
	w[first] = 1
	v := slices.Clone(us[first])
	for {
		up := math.Sqrt(Dot(v, v))
		if up <= tol {
			return 0, up
		}
		lo, hi := 0, first
		g := make([]float64, len(us))
		for j := range us {
			g[j] = Dot(v, us[j])
			if g[j] < g[lo] {
				lo = j
			}
			if w[j] > 0 && (w[hi] == 0 || g[j] > g[hi]) {
				hi = j
			}
		}
		if up-g[lo]/up <= tol {
			return g[lo] / up, up
		}
		q := 0.0
		for i := range v {
			q += (us[hi][i] - us[lo][i]) * (us[hi][i] - us[lo][i])
		}
		s := min(w[hi], (g[hi]-g[lo])/q)
		w[hi] -= s
		w[lo] += s
		for i := range v {
			v[i] += s * (us[lo][i] - us[hi][i])
		}
	}
}

// Distance returns the convex distance from x to the finite set a, which is
// not empty, with an error of at most 1e-9.
func Distance(x []int, a [][]int) float64 {
	us := make([][]float64, len(a))
	for j, y := range a {
		us[j] = Pattern(x, y)
	}
	_, d := LeastNorm(us, 1e-9)
	return d
}

// endregion

// Hamming returns the least number of coordinates in which x and a point of a
// differ.
func Hamming(x []int, a [][]int) int {
	best := len(x)
	for _, y := range a {
		p := Pattern(x, y)
		best = min(best, int(math.Round(Dot(p, p))))
	}
	return best
}

// Cube returns the points of {0, 1}^n.
func Cube(n int) [][]int {
	pts := make([][]int, 1<<n)
	for k := range pts {
		pts[k] = make([]int, n)
		for i := range n {
			pts[k][i] = k >> i & 1
		}
	}
	return pts
}

// Distances returns the convex distances from the points of {0, 1}^n, in the
// order of Cube, to the finite set a, with an error of at most tol.
func Distances(n int, a [][]int, tol float64) []float64 {
	d := make([]float64, 1<<n)
	us := make([][]float64, len(a))
	for k, x := range Cube(n) {
		for j, y := range a {
			us[j] = Pattern(x, y)
		}
		_, d[k] = LeastNorm(us, tol)
	}
	return d
}

// Product returns P(X in a) and the mean of exp(d(X, a)^2 / 4) for a random
// point X of {0, 1}^n whose coordinates are independent and 1 with
// probability p. The numbers d are the distances that Distances returns for a.
func Product(n int, p float64, a [][]int, d []float64) (prob, mean float64) {
	law := func(x []int) float64 {
		w := 1.0
		for _, v := range x {
			if v == 1 {
				w *= p
			} else {
				w *= 1 - p
			}
		}
		return w
	}
	for _, y := range a {
		prob += law(y)
	}
	for k, x := range Cube(n) {
		mean += law(x) * math.Exp(d[k]*d[k]/4)
	}
	return prob, mean
}

// SignNorm returns the operator norm of an m x n matrix of independent random
// signs, by Lanczos steps for the matrix R^T R.
func SignNorm(rng *rand.Rand, m, n int) float64 {
	r := make([][]float64, m)
	for i := range r {
		r[i] = make([]float64, n)
		for j := range r[i] {
			r[i][j] = float64(2*rng.IntN(2) - 1)
		}
	}
	return Norm(rng, r)
}

// Norm returns the operator norm of the matrix r.
func Norm(rng *rand.Rand, r [][]float64) float64 {
	n := len(r[0])
	q := make([]float64, n)
	for j := range q {
		q[j] = rng.NormFloat64()
	}
	var basis [][]float64
	var a, b []float64
	for range min(n, 50) {
		l := math.Sqrt(Dot(q, q))
		if len(basis) > 0 {
			if l < 1e-9 {
				break
			}
			b = append(b, l)
		}
		for j := range q {
			q[j] /= l
		}
		basis = append(basis, q)
		z := make([]float64, n)
		for _, row := range r {
			s := Dot(row, q)
			for j := range z {
				z[j] += s * row[j]
			}
		}
		a = append(a, Dot(z, q))
		for range 2 {
			for _, e := range basis {
				c := Dot(z, e)
				for j := range z {
					z[j] -= c * e[j]
				}
			}
		}
		q = z
	}
	// The largest eigenvalue of the tridiagonal matrix by bisection.
	lo, hi := 0.0, 0.0
	for i := range a {
		s := a[i]
		if i > 0 {
			s += b[i-1]
		}
		if i < len(b) {
			s += b[i]
		}
		hi = max(hi, s)
	}
	for range 60 {
		x := (lo + hi) / 2
		d, above := 1.0, false
		for i := range a {
			d2 := a[i] - x
			if i > 0 {
				d2 -= b[i-1] * b[i-1] / d
			}
			if d2 > 0 {
				above = true
				break
			}
			d = min(d2, -1e-300)
		}
		if above {
			lo = x
		} else {
			hi = x
		}
	}
	return math.Sqrt((lo + hi) / 2)
}

// Chain returns the length of a longest increasing subsequence of a sequence
// of distinct numbers, by patience sorting.
func Chain(a []float64) int {
	var tops []float64
	for _, v := range a {
		j := sort.SearchFloat64s(tops, v)
		if j == len(tops) {
			tops = append(tops, v)
		} else {
			tops[j] = v
		}
	}
	return len(tops)
}

// Uniform returns n independent uniform points of [0, 1].
func Uniform(rng *rand.Rand, n int) []float64 {
	a := make([]float64, n)
	for i := range a {
		a[i] = rng.Float64()
	}
	return a
}

// Point is a point of the plane.
type Point [2]float64

func dist(p, q Point) float64 { return math.Hypot(p[0]-q[0], p[1]-q[1]) }

// SquareTour returns the order in which the tour of the lemma on squares
// visits the points of the unit square.
func SquareTour(pts []Point) []int {
	var low, high []int
	for i, p := range pts {
		if p[1] <= p[0] {
			low = append(low, i)
		} else {
			high = append(high, i)
		}
	}
	p, q := Point{0, 0}, Point{1, 1}
	return append(path(pts, low, p, Point{1, 0}, q, 0), path(pts, high, q, Point{0, 1}, p, 0)...)
}

// path orders the points idx of the triangle with the right angle at r and the
// hypotenuse from p to q, for a path from p to q.
func path(pts []Point, idx []int, p, r, q Point, depth int) []int {
	if len(idx) <= 1 || depth == 100 { // at depth 100 the points are equal
		return idx
	}
	f := Point{(p[0] + q[0]) / 2, (p[1] + q[1]) / 2}
	var left, right []int
	for _, i := range idx {
		if dist(pts[i], p) <= dist(pts[i], q) {
			left = append(left, i)
		} else {
			right = append(right, i)
		}
	}
	return append(path(pts, left, p, f, r, depth+1), path(pts, right, r, f, q, depth+1)...)
}

// Steps returns the sum of the steps of a closed tour and the sum of their
// squares.
func Steps(pts []Point, tour []int) (length, squares float64) {
	for k, i := range tour {
		d := dist(pts[i], pts[tour[(k+1)%len(tour)]])
		length += d
		squares += d * d
	}
	return length, squares
}

// Improve shortens a tour until no reversal of a part and no move of a part of
// at most three points makes it shorter.
func Improve(pts []Point, tour []int) []int {
	t, n := slices.Clone(tour), len(tour)
	at := func(i int) Point { return pts[t[(i+n)%n]] }
	for changed := n > 3; changed; {
		changed = false
		for i := 0; i < n-1; i++ {
			for j := i + 1; j < n; j++ {
				if i == 0 && j == n-1 {
					continue
				}
				if dist(at(i-1), at(j))+dist(at(i), at(j+1)) < dist(at(i-1), at(i))+dist(at(j), at(j+1))-1e-12 {
					slices.Reverse(t[i : j+1])
					changed = true
				}
			}
		}
		for size := 1; size <= 3 && size < n-2; size++ {
			for i := range n {
				// Turn the tour so that the part is at the start.
				u := append(slices.Clone(t[i:]), t[:i]...)
				a, b := pts[u[0]], pts[u[size-1]]
				gain := dist(pts[u[n-1]], a) + dist(b, pts[u[size]]) - dist(pts[u[n-1]], pts[u[size]])
				for k := size; k < n-1; k++ {
					c, d := pts[u[k]], pts[u[k+1]]
					same := dist(c, a) + dist(b, d) - dist(c, d)
					back := dist(c, b) + dist(a, d) - dist(c, d)
					if min(same, back) < gain-1e-12 {
						part := slices.Clone(u[:size])
						if back < same {
							slices.Reverse(part)
						}
						t = slices.Concat(u[size:k+1], part, u[k+1:])
						changed = true
						break
					}
				}
			}
		}
	}
	return t
}

// Square returns n independent uniform points of the unit square.
func Square(rng *rand.Rand, n int) []Point {
	pts := make([]Point, n)
	for i := range pts {
		pts[i] = Point{rng.Float64(), rng.Float64()}
	}
	return pts
}

// Summary returns the median and the standard deviation of a sample.
func Summary(a []float64) (median, sd float64) {
	b := slices.Sorted(slices.Values(a))
	n := len(b)
	m, s := 0.0, 0.0
	for _, v := range b {
		m += v / float64(n)
	}
	for _, v := range b {
		s += (v - m) * (v - m) / float64(n)
	}
	return (b[(n-1)/2] + b[n/2]) / 2, math.Sqrt(s)
}

// LevelTail returns the probability that a sum of n independent fair bits is
// at least k.
func LevelTail(n, k int) float64 {
	lg := func(m int) float64 { v, _ := math.Lgamma(float64(m) + 1); return v }
	s := 0.0
	for j := n; j >= k; j-- {
		s += math.Exp(lg(n) - lg(j) - lg(n-j) - float64(n)*math.Ln2)
	}
	return s
}
