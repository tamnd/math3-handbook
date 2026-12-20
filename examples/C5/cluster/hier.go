package cluster

import (
	"math"
	"sort"
)

// Linkage names a rule for the dissimilarity of two clusters.
type Linkage int

// The four linkages of Section 7.5.
const (
	Single Linkage = iota
	Complete
	Average
	Ward
)

// Merge records one step of agglomerative clustering: clusters I and J join at the given height into a cluster of
// Size points. Clusters 0, ..., n-1 are the points, and merge t makes cluster n+t.
type Merge struct {
	I, J   int
	Height float64
	Size   int
}

// Agglomerative clusters the points of X from n singletons to one cluster. The dissimilarity of two points is
// their Euclidean distance, or half its square for Ward linkage, so that a Ward height is the increase of the
// within-cluster sum of squares. After each merge the Lance-Williams update gives the dissimilarities of the new
// cluster. The pair with the least dissimilarity merges, the first such pair in the order of the rows on a tie.
func Agglomerative(X [][]float64, link Linkage) []Merge {
	n := len(X)
	d := make([][]float64, n)
	for i := range d {
		d[i] = make([]float64, n)
		for j := range d[i] {
			e := math.Sqrt(SqDist(X[i], X[j]))
			if link == Ward {
				d[i][j] = e * e / 2
			} else {
				d[i][j] = e
			}
		}
	}
	size := make([]float64, n)
	ident := make([]int, n)
	active := make([]bool, n)
	for i := range n {
		size[i], ident[i], active[i] = 1, i, true
	}
	var merges []Merge
	for t := range n - 1 {
		best, a, b := math.Inf(1), -1, -1
		for i := range n {
			for j := i + 1; j < n; j++ {
				if active[i] && active[j] && d[i][j] < best {
					best, a, b = d[i][j], i, j
				}
			}
		}
		for c := range n {
			if active[c] && c != a && c != b {
				d[a][c] = LanceWilliams(link, d[a][c], d[b][c], best, size[a], size[b], size[c])
				d[c][a] = d[a][c]
			}
		}
		merges = append(merges, Merge{ident[a], ident[b], best, int(size[a] + size[b])})
		size[a] += size[b]
		ident[a] = n + t
		active[b] = false
	}
	return merges
}

// LanceWilliams returns the dissimilarity of the merged cluster A u B to a cluster C, from the dissimilarities
// dAC, dBC, dAB and the sizes of A, B and C.
func LanceWilliams(link Linkage, dAC, dBC, dAB, a, b, c float64) float64 {
	// region kmc-lance-williams
	switch link {
	case Single:
		return 0.5*dAC + 0.5*dBC - 0.5*math.Abs(dAC-dBC)
	case Complete:
		return 0.5*dAC + 0.5*dBC + 0.5*math.Abs(dAC-dBC)
	case Average:
		return (a*dAC + b*dBC) / (a + b)
	default: // Ward, with half squared distances
		return ((a+c)*dAC + (b+c)*dBC - c*dAB) / (a + b + c)
	}
	// endregion
}

// number returns the labels of the roots, numbered in the order in which the points first meet them.
func number(roots []int) []int {
	order := map[int]int{}
	lab := make([]int, len(roots))
	for i, r := range roots {
		if _, ok := order[r]; !ok {
			order[r] = len(order)
		}
		lab[i] = order[r]
	}
	return lab
}

// Cut returns the partition into k clusters after the first n-k merges, numbered by their first points.
func Cut(merges []Merge, n, k int) []int {
	parent := make([]int, 2*n-1)
	for i := range parent {
		parent[i] = i
	}
	find := func(x int) int {
		for parent[x] != x {
			parent[x] = parent[parent[x]]
			x = parent[x]
		}
		return x
	}
	for t, m := range merges[:n-k] {
		parent[find(m.I)] = n + t
		parent[find(m.J)] = n + t
	}
	roots := make([]int, n)
	for i := range roots {
		roots[i] = find(i)
	}
	return number(roots)
}

// Edge is an edge of the complete graph on the points, with its Euclidean length.
type Edge struct {
	I, J int
	Len  float64
}

// MST returns a minimum spanning tree of the complete graph on the points of X, by Euclidean length, with Prim's
// algorithm from point 0, in the order in which the edges are added.
func MST(X [][]float64) []Edge {
	n := len(X)
	inside := make([]bool, n)
	best := make([]float64, n)
	near := make([]int, n)
	for j := range n {
		best[j] = math.Sqrt(SqDist(X[0], X[j]))
	}
	inside[0] = true
	var edges []Edge
	for range n - 1 {
		j, bj := -1, math.Inf(1)
		for c := range n {
			if !inside[c] && best[c] < bj {
				j, bj = c, best[c]
			}
		}
		edges = append(edges, Edge{near[j], j, best[j]})
		inside[j] = true
		for c := range n {
			if e := math.Sqrt(SqDist(X[j], X[c])); e < best[c] {
				best[c], near[c] = e, j
			}
		}
	}
	return edges
}

// MSTCut returns the components of the minimum spanning tree after its k-1 longest edges are removed, numbered by
// their first points.
func MSTCut(X [][]float64, k int) []int {
	n := len(X)
	edges := MST(X)
	sort.SliceStable(edges, func(a, b int) bool { return edges[a].Len < edges[b].Len })
	parent := make([]int, n)
	for i := range parent {
		parent[i] = i
	}
	find := func(x int) int {
		for parent[x] != x {
			x = parent[x]
		}
		return x
	}
	for _, e := range edges[:n-k] {
		parent[find(e.I)] = find(e.J)
	}
	roots := make([]int, n)
	for i := range roots {
		roots[i] = find(i)
	}
	return number(roots)
}
