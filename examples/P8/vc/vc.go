// Package vc computes the examples of P8 Chapter 9 on VC dimension and uniform
// laws.
//
// A finite class of subsets of {0, ..., n-1} is a list of bit masks. The
// package counts the traces of a class, finds its VC dimension, lists the
// subsets of a plane point set that half-planes cut out, measures the largest
// error of a sample over half-lines and half-planes, and estimates Rademacher
// averages.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package vc

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
	"slices"
)

// Class is a finite class of sets of points 0, ..., n-1 with n at most 64.
// The point i belongs to the set a when the bit i of a is 1.
type Class []uint64

// Traces returns the number of different sets a & s for a in the class.
func (c Class) Traces(s uint64) int {
	seen := make(map[uint64]struct{}, len(c))
	for _, a := range c {
		seen[a&s] = struct{}{}
	}
	return len(seen)
}

// Shatters reports whether the class cuts out each subset of s.
func (c Class) Shatters(s uint64) bool {
	return c.Traces(s) == 1<<bits.OnesCount64(s)
}

// Growth goes through all subsets s of the n points. It returns the largest
// number of traces for each size of s, the largest size of a shattered set
// (-1 for the empty class), and the number of shattered sets.
func (c Class) Growth(n int) (growth []int, dim, shattered int) {
	growth, dim = make([]int, n+1), -1
	for s := uint64(0); s < 1<<n; s++ {
		k, t := bits.OnesCount64(s), c.Traces(s)
		growth[k] = max(growth[k], t)
		if t == 1<<k {
			dim = max(dim, k)
			shattered++
		}
	}
	return growth, dim, shattered
}

// Sauer returns the sum of the binomial coefficients (n over k) for k <= d.
func Sauer(n, d int64) *big.Int {
	sum := new(big.Int)
	for k := int64(0); k <= min(n, d); k++ {
		sum.Add(sum, new(big.Int).Binomial(n, k))
	}
	return sum
}

// HalfPlaneCount returns the number of subsets that half-planes cut out of n
// points in general position in the plane.
func HalfPlaneCount(n int64) *big.Int {
	return new(big.Int).Lsh(Sauer(n-1, 2), 1)
}

// UniformBound returns 2 sqrt(2 log(2 pi) / n), the bound for the mean of the
// largest error over a class that cuts at most pi sets out of n points.
func UniformBound(n int64, pi *big.Int) float64 {
	p, _ := new(big.Float).SetInt(pi).Float64()
	return 2 * math.Sqrt(2*math.Log(2*p)/float64(n))
}

// Point is a point of the plane.
type Point struct{ X, Y float64 }

// side is positive when r is to the left of the directed line from p to q.
func side(p, q, r Point) float64 {
	return (q.X-p.X)*(r.Y-p.Y) - (q.Y-p.Y)*(r.X-p.X)
}

// HalfPlanes returns the subsets that half-planes cut out of the points, for
// 2 to 64 points in general position. Each such subset is the part strictly to
// the left of a line through two of the points, together with none, one or both
// of these two.
func HalfPlanes(ps []Point) Class {
	seen := map[uint64]struct{}{}
	for i := range ps {
		for j := range ps {
			if i == j {
				continue
			}
			var left uint64
			for k := range ps {
				if k != i && k != j && side(ps[i], ps[j], ps[k]) > 0 {
					left |= 1 << k
				}
			}
			for _, add := range []uint64{0, 1 << i, 1 << j, 1<<i | 1<<j} {
				seen[left|add] = struct{}{}
			}
		}
	}
	c := make(Class, 0, len(seen))
	for a := range seen {
		c = append(c, a)
	}
	slices.Sort(c)
	return c
}

// Gaussian returns n random points of the plane with independent N(0, 1)
// coordinates.
func Gaussian(rng *rand.Rand, n int) []Point {
	ps := make([]Point, n)
	for i := range ps {
		ps[i] = Point{rng.NormFloat64(), rng.NormFloat64()}
	}
	return ps
}

// region halfline

// HalfLineError returns the supremum over t of |F_n(t) - t|, where F_n(t) is
// the share of the points xs of [0, 1] in (-infinity, t]. It sorts xs.
func HalfLineError(xs []float64) float64 {
	slices.Sort(xs)
	n, worst := float64(len(xs)), 0.0
	for i, x := range xs {
		worst = max(worst, float64(i+1)/n-x, x-float64(i)/n)
	}
	return worst
}

// endregion

// sweep visits half-planes {x : <u, x> > t} with a point or two points on the
// boundary line, for points in general position. For each point p it takes the
// lines through p and one other point, and the two half-planes with the
// boundary through p at a right angle to p. The first argument of visit is the
// sum of the weights strictly inside, with none, one or both of the points on
// the line added, and the second one is t. The cost is of the order n^2 log n.
func sweep(ps []Point, w []float64, visit func(sum, t float64)) {
	n := len(ps)
	type ray struct{ angle, weight float64 }
	rays := make([]ray, 0, n)
	pre := make([]float64, 2*n)
	for i, p := range ps {
		rays = rays[:0]
		for j, q := range ps {
			if j != i {
				a := math.Atan2(q.Y-p.Y, q.X-p.X)
				rays = append(rays, ray{a, w[j]})
			}
		}
		slices.SortFunc(rays, func(a, b ray) int {
			if a.angle < b.angle {
				return -1
			}
			return 1
		})
		m := len(rays)
		angle := func(k int) float64 {
			if k < m {
				return rays[k].angle
			}
			return rays[k-m].angle + 2*math.Pi
		}
		for k := 0; k < 2*m; k++ {
			pre[k+1] = pre[k] + rays[k%m].weight
		}
		end := 0
		for k := 0; k < m; k++ { // the line from p to the point of ray k
			end = max(end, k+1)
			for end < k+m && angle(end) < rays[k].angle+math.Pi {
				end++
			}
			left := pre[end] - pre[k+1]
			t := math.Cos(rays[k].angle)*p.Y - math.Sin(rays[k].angle)*p.X
			for _, add := range [4]float64{0, w[i], rays[k].weight, w[i] + rays[k].weight} {
				visit(left+add, t)
			}
		}
		for _, s := range [2]float64{1, -1} { // the line at a right angle to p
			in := 0.0
			for j, q := range ps {
				if j != i && s*(p.X*(q.X-p.X)+p.Y*(q.Y-p.Y)) > 0 {
					in += w[j]
				}
			}
			t := s * math.Hypot(p.X, p.Y)
			visit(in, t)
			visit(in+w[i], t)
		}
	}
}

// HalfPlaneError returns the supremum over all half-planes H of
// |P_n(H) - P(H)| for the standard normal law P of the plane and the empirical
// measure P_n of the points.
func HalfPlaneError(ps []Point) float64 {
	w := make([]float64, len(ps))
	for i := range w {
		w[i] = 1 / float64(len(ps))
	}
	worst := 0.0
	sweep(ps, w, func(sum, t float64) {
		worst = max(worst, math.Abs(sum-math.Erfc(t/math.Sqrt2)/2))
	})
	return worst
}

// HalfPlaneSum returns the largest value of (1/n) sum_{i in H} e_i over all
// half-planes H, for one draw of random signs e_i.
func HalfPlaneSum(rng *rand.Rand, ps []Point) float64 {
	w := make([]float64, len(ps))
	for i := range w {
		w[i] = float64(2*rng.IntN(2)-1) / float64(len(ps))
	}
	best := 0.0
	sweep(ps, w, func(sum, _ float64) { best = max(best, sum) })
	return best
}

// HalfLineSum returns the largest value of (1/n) sum_{i <= k} e_i over
// k = 0, ..., n, for one draw of random signs e_i. It is the largest signed
// average over the half-lines for any n different points.
func HalfLineSum(rng *rand.Rand, n int) float64 {
	sum, best := 0, 0
	for range n {
		sum += 2*rng.IntN(2) - 1
		best = max(best, sum)
	}
	return float64(best) / float64(n)
}

// Mean returns the average and the standard deviation of draws values of f.
func Mean(draws int, f func() float64) (mean, sd float64) {
	s, q := 0.0, 0.0
	for range draws {
		x := f()
		s, q = s+x, q+x*x
	}
	mean = s / float64(draws)
	return mean, math.Sqrt(max(0, q/float64(draws)-mean*mean))
}
