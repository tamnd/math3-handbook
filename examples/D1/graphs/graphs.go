// Package graphs is the graph type of D1 Chapters 9 to 14 (alg:graph-type): a simple graph on the vertices
// 0, 1, ..., n-1, stored as adjacency lists, with a reader for a plain text format.
//
// The text format has one item per line. The first line that is not empty and not a comment gives the number n of
// vertices. Each later line gives one edge as two vertex numbers. A line that starts with # is a comment.
//
//	# the path 0 - 1 - 2
//	3
//	0 1
//	1 2
package graphs

import (
	"bufio"
	"fmt"
	"io"
	"sort"
	"strconv"
	"strings"
)

// region type
// Graph is a simple graph: no loops and no multiple edges.
type Graph struct {
	adj [][]int // adj[v] lists the neighbours of v
	m   int     // the number of edges
}

// New returns the graph with the vertices 0, ..., n-1 and no edges.
func New(n int) *Graph {
	return &Graph{adj: make([][]int, n)}
}

// AddEdge adds the edge {u, v}. It refuses a loop, an edge that is already
// there and a vertex that does not exist, so the graph stays simple.
func (g *Graph) AddEdge(u, v int) error {
	switch {
	case u < 0 || v < 0 || u >= len(g.adj) || v >= len(g.adj):
		return fmt.Errorf("edge %d %d: no such vertex", u, v)
	case u == v:
		return fmt.Errorf("edge %d %d: a loop", u, v)
	case g.HasEdge(u, v):
		return fmt.Errorf("edge %d %d: already there", u, v)
	}
	g.adj[u] = append(g.adj[u], v) // the edge goes in both lists
	g.adj[v] = append(g.adj[v], u)
	g.m++
	return nil
}

// endregion

// N returns the number of vertices.
func (g *Graph) N() int { return len(g.adj) }

// M returns the number of edges.
func (g *Graph) M() int { return g.m }

// Neighbors returns the neighbours of v. The caller must not change the slice.
func (g *Graph) Neighbors(v int) []int { return g.adj[v] }

// Degree returns the number of neighbours of v.
func (g *Graph) Degree(v int) int { return len(g.adj[v]) }

// HasEdge reports whether u and v are adjacent. It scans the shorter of the two lists.
func (g *Graph) HasEdge(u, v int) bool {
	if len(g.adj[u]) > len(g.adj[v]) {
		u, v = v, u
	}
	for _, w := range g.adj[u] {
		if w == v {
			return true
		}
	}
	return false
}

// Edges returns the edges as pairs {u, v} with u < v, in increasing order.
func (g *Graph) Edges() [][2]int {
	var es [][2]int
	for u, nb := range g.adj {
		for _, v := range nb {
			if u < v {
				es = append(es, [2]int{u, v})
			}
		}
	}
	sort.Slice(es, func(i, j int) bool {
		if es[i][0] != es[j][0] {
			return es[i][0] < es[j][0]
		}
		return es[i][1] < es[j][1]
	})
	return es
}

// Degrees returns the degree sequence in the order of the vertices.
func (g *Graph) Degrees() []int {
	d := make([]int, len(g.adj))
	for v := range g.adj {
		d[v] = len(g.adj[v])
	}
	return d
}

// Matrix returns the adjacency matrix: the entry (u, v) is 1 when u and v are adjacent and 0 otherwise.
func (g *Graph) Matrix() [][]int {
	n := len(g.adj)
	a := make([][]int, n)
	for u := range a {
		a[u] = make([]int, n)
		for _, v := range g.adj[u] {
			a[u][v] = 1
		}
	}
	return a
}

// Complement returns the graph on the same vertices whose edges are the pairs that are not edges of g.
func (g *Graph) Complement() *Graph {
	n := len(g.adj)
	h := New(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if !g.HasEdge(u, v) {
				h.mustAdd(u, v)
			}
		}
	}
	return h
}

// Induced returns the subgraph induced by the vertices vs: vertex i of the result is vs[i], and two vertices are
// adjacent when they are adjacent in g.
func (g *Graph) Induced(vs []int) *Graph {
	h := New(len(vs))
	for i := range vs {
		for j := i + 1; j < len(vs); j++ {
			if g.HasEdge(vs[i], vs[j]) {
				h.mustAdd(i, j)
			}
		}
	}
	return h
}

func (g *Graph) mustAdd(u, v int) {
	if err := g.AddEdge(u, v); err != nil {
		panic(err)
	}
}

// region read
// Read reads a graph in the text format of the package comment.
func Read(r io.Reader) (*Graph, error) {
	var g *Graph
	sc := bufio.NewScanner(r)
	for line := 1; sc.Scan(); line++ {
		f := strings.Fields(sc.Text())
		if len(f) == 0 || strings.HasPrefix(f[0], "#") {
			continue // an empty line or a comment
		}
		nums := make([]int, len(f))
		for i, s := range f {
			x, err := strconv.Atoi(s)
			if err != nil {
				return nil, fmt.Errorf("line %d: %v", line, err)
			}
			nums[i] = x
		}
		switch {
		case g == nil && len(nums) == 1 && nums[0] >= 0:
			g = New(nums[0]) // the first line gives n
		case g != nil && len(nums) == 2:
			if err := g.AddEdge(nums[0], nums[1]); err != nil {
				return nil, fmt.Errorf("line %d: %v", line, err)
			}
		default:
			return nil, fmt.Errorf("line %d: want n, then one edge per line", line)
		}
	}
	if g == nil {
		return nil, fmt.Errorf("no number of vertices")
	}
	return g, sc.Err()
}

// endregion

// String writes g in the text format, so that Read gives back the same graph.
func (g *Graph) String() string {
	var b strings.Builder
	fmt.Fprintln(&b, len(g.adj))
	for _, e := range g.Edges() {
		fmt.Fprintln(&b, e[0], e[1])
	}
	return b.String()
}
