// Package generic computes the examples of P8 Chapter 12 on generic chaining.
//
// It cuts a finite set into a greedy sequence of partitions and returns the
// sum of generic chaining for it, and it has the exact sums for the points
// e_k / sqrt(1 + log k) and for a tree with leaves of different depth.
package generic

import (
	"math"
	"slices"

	"github.com/tamnd/math3-handbook/examples/P8/chaining"
)

// Cut is a partition of the points 0, ..., n-1 with a centre in each part.
type Cut struct {
	dist    func(i, j int) float64
	centres []int
	part    []int     // the centre of the part of a point
	away    []float64 // the distance of a point from this centre
	sum     []float64 // the sum of weight * away over the levels before
}

// region level

// Level cuts parts until the partition has size parts or all distances from
// the centres are 0. Then it adds weight times the distance to each sum.
func (p *Cut) Level(size int, weight float64) {
	for len(p.centres) < size {
		c, most := -1, 0.0
		for t, d := range p.away {
			if v := p.sum[t] + weight*d; d > 0 && v > most {
				c, most = t, v
			}
		}
		if c < 0 {
			break
		}
		old := p.part[c]
		for t := range p.part {
			if d := p.dist(t, c); p.part[t] == old && d < p.away[t] {
				p.part[t], p.away[t] = c, d
			}
		}
		p.centres = append(p.centres, c)
	}
	for t, d := range p.away {
		p.sum[t] += weight * d
	}
}

// endregion

// Partition runs the levels m = 0, 1, ... with the sizes 2^(2^m) and the
// weights 2^(m/2) until each point is a centre or has the distance 0 from one.
// The first sizes[m] centres are the set T_m. The value is the largest sum.
func Partition(n int, dist func(i, j int) float64) (centres, sizes []int, value float64) {
	first, radius := 0, math.Inf(1)
	for i := range n {
		far := 0.0
		for j := range n {
			far = max(far, dist(i, j))
		}
		if far < radius {
			first, radius = i, far
		}
	}
	p := &Cut{dist, []int{first}, make([]int, n), make([]float64, n), make([]float64, n)}
	for t := range n {
		p.part[t], p.away[t] = first, dist(t, first)
	}
	size := 1
	for m := 0; ; m++ {
		p.Level(size, math.Pow(2, float64(m)/2))
		sizes = append(sizes, len(p.centres))
		if slices.Max(p.away) == 0 {
			return p.centres, sizes, slices.Max(p.sum)
		}
		size = int(min(float64(n), math.Pow(2, math.Pow(2, float64(m+1)))))
	}
}

// Euclid returns the Euclidean distance between the points with two indices.
func Euclid(points [][]float64) func(i, j int) float64 {
	return func(i, j int) float64 { return chaining.Dist(points[i], points[j]) }
}

// Gap returns two sums for the first n points of Section 12.1 and their sets
// T_0 = {t_n} and T_m = {t_n, t_1, ..., t_(2^(2^m)-1)}. The number row is the
// largest sum over m of 2^(m/2) d(t_k, T_m), and columns is the sum over m of
// the largest term.
func Gap(n int) (row, columns float64) {
	last := chaining.GapLength(n)
	dist := func(k int) float64 { return math.Hypot(chaining.GapLength(k), last) }
	reached := 1 // the points t_k with k < reached are in T_m
	sums := make([]float64, n)
	for m := 0; reached < n; m++ {
		weight := math.Pow(2, float64(m)/2)
		columns += weight * dist(reached)
		for k := reached; k < n; k++ {
			sums[k] += weight * dist(k)
			row = max(row, sums[k])
		}
		reached = int(min(float64(n), math.Pow(2, math.Pow(2, float64(m+1)))))
	}
	return row, columns
}

// GapWithoutEnd returns the largest sum over m of 2^(m/2) d(t_k, T_m) for the
// first n points of Section 12.1 when T_m has the first 2^(2^m) points only.
func GapWithoutEnd(n int) float64 {
	best := 0.0
	for k := 1; k <= n; k++ {
		s := 0.0
		if k > 1 { // T_0 = {t_1}
			s = math.Hypot(chaining.GapLength(k), 1)
		}
		for m := 1; ; m++ {
			size := math.Pow(2, math.Pow(2, float64(m)))
			if size >= float64(k) {
				break
			}
			s += math.Pow(2, float64(m)/2) * math.Hypot(chaining.GapLength(k), chaining.GapLength(int(size)))
		}
		best = max(best, s)
	}
	return best
}

// Tree returns the number of leaves and the distance of two leaves of the tree
// of Section 12.2 with the inner nodes v_0, ..., v_h. Leaf 0 is the leaf x.
func Tree(h int) (n int, dist func(i, j int) float64) {
	depth := []int{h}
	for k := range h + 1 {
		for range 1 << (1 << k) {
			depth = append(depth, k)
		}
	}
	return len(depth), func(i, j int) float64 {
		if i == j {
			return 0
		}
		return math.Pow(2, -float64(min(depth[i], depth[j]))/2)
	}
}

// Equal returns gamma_2 for n points with all distances 1.
func Equal(n int) float64 {
	s := 0.0
	for m := 0; m == 0 && n > 1 || m > 0 && math.Pow(2, math.Pow(2, float64(m))) < float64(n); m++ {
		s += math.Pow(2, float64(m)/2)
	}
	return s
}
