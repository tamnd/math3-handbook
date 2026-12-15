// Package components finds the ε-components of a finite set of points, as in
// N3 Chapter 6 (alg:mcon-epsilon-chains). Two points lie in the same
// ε-component when an ε-chain joins them: a list of points of the set, from
// the one to the other, in which consecutive points are at a distance less
// than ε.
package components

import "math"

// forest is a union-find structure: each class is a tree, and the root of
// the tree names the class.
type forest struct {
	parent, size []int
}

func newForest(n int) *forest {
	f := &forest{parent: make([]int, n), size: make([]int, n)}
	for i := range f.parent {
		f.parent[i] = i
		f.size[i] = 1
	}
	return f
}

// find returns the root of the class of i, and halves the path on the way.
func (f *forest) find(i int) int {
	for f.parent[i] != i {
		f.parent[i] = f.parent[f.parent[i]]
		i = f.parent[i]
	}
	return i
}

// union joins the classes of i and j, and reports whether they were
// different. The smaller tree goes under the larger one.
func (f *forest) union(i, j int) bool {
	ri, rj := f.find(i), f.find(j)
	if ri == rj {
		return false
	}
	if f.size[ri] < f.size[rj] {
		ri, rj = rj, ri
	}
	f.parent[rj] = ri
	f.size[ri] += f.size[rj]
	return true
}

// Dist is the Euclidean distance between two points of the same dimension.
func Dist(p, q []float64) float64 {
	s := 0.0
	for k := range p {
		s += (p[k] - q[k]) * (p[k] - q[k])
	}
	return math.Sqrt(s)
}

// Labels returns, for each point, a label of its ε-component, and the number
// of ε-components. Two points get the same label exactly when an ε-chain
// joins them. It checks all pairs, so the work grows with the square of the
// number of points.
func Labels(pts [][]float64, eps float64) ([]int, int) {
	f := newForest(len(pts))
	count := len(pts)
	for i := range pts {
		// region chains
		for j := i + 1; j < len(pts); j++ {
			if Dist(pts[i], pts[j]) < eps && f.union(i, j) {
				count-- // two ε-components merge into one
			}
		}
		// endregion
	}
	labels := make([]int, len(pts))
	for i := range pts {
		labels[i] = f.find(i)
	}
	return labels, count
}

// Line returns the number of ε-components of a set of real numbers given in
// increasing order. On the line an ε-chain may as well use neighbours, so a
// new ε-component starts at each gap of length at least ε.
func Line(xs []float64, eps float64) int {
	if len(xs) == 0 {
		return 0
	}
	n := 1
	for i := 1; i < len(xs); i++ {
		if xs[i]-xs[i-1] >= eps {
			n++
		}
	}
	return n
}

// Cantor returns the ends of the 2^k closed intervals of length 3^-k that
// remain after k steps of the construction of the Cantor set, in increasing
// order.
func Cantor(k int) []float64 {
	left := []float64{0}
	step := 1.0
	for j := 1; j <= k; j++ {
		step /= 3
		next := make([]float64, 0, 2*len(left))
		for _, a := range left {
			next = append(next, a, a+2*step)
		}
		left = next
	}
	ends := make([]float64, 0, 2*len(left))
	for _, a := range left {
		ends = append(ends, a, a+step)
	}
	return ends
}
