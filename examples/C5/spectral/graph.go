// Package spectral has the programs of Chapter 9 of C5: similarity graphs, the three graph Laplacians, the
// normalized spectral clustering of Ng, Jordan and Weiss, the sweep cut of Cheeger's inequality, and a Lanczos
// method for the smallest eigenvalues of a large sparse normalized Laplacian. It reads the karate club and the
// handwritten digits of examples/C5/data with the loader of examples/C5/dataset, and it draws simulated points
// with the generator cluster.Rng of Chapter 7, which the figure programs in figs/C5/_spc.py copy bit for bit.
//
// A graph on the vertices 0, ..., n-1 is stored by adjacency lists with positive weights. A vertex set is a
// []bool, and a partition into k clusters is a []int of labels 0, ..., k-1.
package spectral

import (
	"math"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
)

// Graph is an undirected graph with positive edge weights. Nbr[i] lists the neighbours of vertex i in increasing
// order and Wt[i][t] is the weight of the edge from i to Nbr[i][t]. Every edge appears in the lists of both ends.
type Graph struct {
	N   int
	Nbr [][]int
	Wt  [][]float64
}

// FromWeights returns the graph whose weight matrix is W. Zero entries are not edges and the diagonal is ignored.
func FromWeights(W [][]float64) *Graph {
	n := len(W)
	g := &Graph{N: n, Nbr: make([][]int, n), Wt: make([][]float64, n)}
	for i := range W {
		for j, w := range W[i] {
			if j != i && w != 0 {
				g.Nbr[i] = append(g.Nbr[i], j)
				g.Wt[i] = append(g.Wt[i], w)
			}
		}
	}
	return g
}

// FromEdges returns the unweighted graph on n vertices with the given edges. The vertices of the edge list are
// numbered from base, so base is 1 for the karate club, whose members are numbered from 1.
func FromEdges(n int, edges [][2]int, base int) *Graph {
	set := make([]map[int]bool, n)
	for i := range set {
		set[i] = map[int]bool{}
	}
	for _, e := range edges {
		a, b := e[0]-base, e[1]-base
		if a != b {
			set[a][b], set[b][a] = true, true
		}
	}
	return fromSets(set)
}

func fromSets(set []map[int]bool) *Graph {
	n := len(set)
	g := &Graph{N: n, Nbr: make([][]int, n), Wt: make([][]float64, n)}
	for i := range set {
		for j := range set[i] {
			g.Nbr[i] = append(g.Nbr[i], j)
		}
		sort.Ints(g.Nbr[i])
		g.Wt[i] = make([]float64, len(g.Nbr[i]))
		for t := range g.Wt[i] {
			g.Wt[i][t] = 1
		}
	}
	return g
}

// Edges returns the number of edges.
func (g *Graph) Edges() int {
	m := 0
	for i := range g.Nbr {
		m += len(g.Nbr[i])
	}
	return m / 2
}

// Dense returns the weight matrix W.
func (g *Graph) Dense() [][]float64 {
	W := make([][]float64, g.N)
	for i := range W {
		W[i] = make([]float64, g.N)
		for t, j := range g.Nbr[i] {
			W[i][j] = g.Wt[i][t]
		}
	}
	return W
}

// Degrees returns the weighted degrees d_i, the row sums of W.
func (g *Graph) Degrees() []float64 {
	d := make([]float64, g.N)
	for i := range g.Wt {
		for _, w := range g.Wt[i] {
			d[i] += w
		}
	}
	return d
}

// Components returns the number of connected components, by depth-first search.
func (g *Graph) Components() int {
	seen := make([]bool, g.N)
	c := 0
	for s := 0; s < g.N; s++ {
		if seen[s] {
			continue
		}
		c++
		seen[s] = true
		stack := []int{s}
		for len(stack) > 0 {
			v := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for _, u := range g.Nbr[v] {
				if !seen[u] {
					seen[u] = true
					stack = append(stack, u)
				}
			}
		}
	}
	return c
}

// SqDist returns the matrix of squared Euclidean distances between the rows of X.
func SqDist(X [][]float64) [][]float64 {
	D := make([][]float64, len(X))
	for i := range X {
		D[i] = make([]float64, len(X))
		for j := range X {
			D[i][j] = cluster.SqDist(X[i], X[j])
		}
	}
	return D
}

// Epsilon returns the epsilon-neighbourhood graph: an edge of weight 1 joins two points at distance at most eps.
func Epsilon(X [][]float64, eps float64) *Graph {
	D := SqDist(X)
	W := make([][]float64, len(X))
	for i := range W {
		W[i] = make([]float64, len(X))
		for j := range W[i] {
			if j != i && D[i][j] <= eps*eps {
				W[i][j] = 1
			}
		}
	}
	return FromWeights(W)
}

// Gaussian returns the fully connected graph with weights exp(-|x_i - x_j|^2 / (2 sigma^2)).
func Gaussian(X [][]float64, sigma float64) *Graph {
	D := SqDist(X)
	W := make([][]float64, len(X))
	for i := range W {
		W[i] = make([]float64, len(X))
		for j := range W[i] {
			if j != i {
				W[i][j] = math.Exp(-D[i][j] / (2 * sigma * sigma))
			}
		}
	}
	return FromWeights(W)
}

// Nearest returns, for each point, the indices of its k nearest other points, nearest first. Ties go to the
// smaller index.
func Nearest(X [][]float64, k int) [][]int {
	n := len(X)
	nb := make([][]int, n)
	d := make([]float64, n)
	for i := range X {
		order := make([]int, 0, n-1)
		for j := range X {
			if j != i {
				d[j] = cluster.SqDist(X[i], X[j])
				order = append(order, j)
			}
		}
		sort.SliceStable(order, func(a, b int) bool { return d[order[a]] < d[order[b]] })
		nb[i] = order[:k]
	}
	return nb
}

// KNN returns the k-nearest-neighbour graph with edges of weight 1. Points i and j are joined when j is among the
// k nearest of i or i is among the k nearest of j; when mutual is true, both must hold.
func KNN(X [][]float64, k int, mutual bool) *Graph {
	// region spc-graph
	nb := Nearest(X, k) // the k nearest of each point, ties to the smaller index
	set := make([]map[int]bool, len(X))
	for i := range set {
		set[i] = map[int]bool{}
	}
	for i := range nb {
		for _, j := range nb[i] {
			if mutual && !contains(nb[j], i) {
				continue
			}
			set[i][j], set[j][i] = true, true
		}
	}
	// endregion
	return fromSets(set)
}

func contains(s []int, x int) bool {
	for _, y := range s {
		if y == x {
			return true
		}
	}
	return false
}

// Moons returns m points on each of two interleaved half circles, with independent normal noise of standard
// deviation sd in both coordinates, and the moon of each point. The first moon is (cos t, sin t) and the second is
// (1 - cos t, 1/2 - sin t), for a uniform angle t in [0, pi).
func Moons(r *cluster.Rng, m int, sd float64) ([][]float64, []int) {
	var X [][]float64
	var g []int
	for j := 0; j < 2; j++ {
		for range m {
			t := math.Pi * r.Float()
			x, y := math.Cos(t), math.Sin(t)
			if j == 1 {
				x, y = 1-x, 0.5-y
			}
			X = append(X, []float64{x + sd*r.Normal(), y + sd*r.Normal()})
			g = append(g, j)
		}
	}
	return X, g
}
