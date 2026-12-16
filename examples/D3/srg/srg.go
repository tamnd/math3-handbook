// Package srg works with strongly regular graphs for D3 Chapter 11: the test whether a graph is strongly regular,
// the feasibility test of a parameter set (alg:srg-feasible), and the standard examples: the rook's graphs, the
// triangular graphs, the Clebsch graph, the Paley graphs, the Hoffman-Singleton graph and the windmills.
package srg

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// Params are the parameters (n, k, a, c) of a strongly regular graph: n vertices, degree k, a common neighbours for
// two adjacent vertices and c common neighbours for two distinct nonadjacent vertices.
type Params struct{ N, K, A, C int }

// Parameters returns the parameters of g and true when g is strongly regular, and false otherwise. The complete
// graphs and the graphs without edges count as strongly regular here, with a or c taken as 0.
func Parameters(g *graphs.Graph) (Params, bool) {
	n := g.N()
	if n == 0 {
		return Params{}, false
	}
	m := g.Matrix()
	p := Params{N: n, K: g.Degree(0), A: -1, C: -1}
	// region parameters
	for u := 0; u < n; u++ {
		if g.Degree(u) != p.K {
			return p, false
		}
		for v := u + 1; v < n; v++ {
			common := 0
			for w := 0; w < n; w++ {
				common += m[u][w] * m[v][w]
			}
			x := &p.C // the slot for this pair: a if u and v are adjacent, c if not
			if m[u][v] == 1 {
				x = &p.A
			}
			if *x >= 0 && *x != common {
				return p, false
			}
			*x = common
		}
	}
	// endregion
	p.A, p.C = max(p.A, 0), max(p.C, 0)
	return p, true
}

// Eigen returns the two eigenvalues r > s other than k of a strongly regular graph with the parameters p, and their
// multiplicities f and g, as real numbers. It assumes 0 < c < k < n - 1.
func Eigen(p Params) (r, s, f, g float64) {
	d := math.Sqrt(float64((p.A-p.C)*(p.A-p.C) + 4*(p.K-p.C)))
	r = (float64(p.A-p.C) + d) / 2
	s = (float64(p.A-p.C) - d) / 2
	f = (-float64(p.K) - float64(p.N-1)*s) / (r - s)
	g = (float64(p.K) + float64(p.N-1)*r) / (r - s)
	return r, s, f, g
}

func isqrt(x int) (int, bool) {
	r := int(math.Sqrt(float64(x)))
	for r*r > x {
		r--
	}
	for (r+1)*(r+1) <= x {
		r++
	}
	return r, r*r == x
}

// Feasible reports whether the parameters p with 0 < c < k < n - 1 pass the tests of alg:srg-feasible: the relation
// k(k - a - 1) = (n - k - 1)c, integral multiplicities (integral eigenvalues unless f = g), the Krein conditions and
// the absolute bound. When the test fails, the second result names the first condition that fails.
func Feasible(p Params) (bool, string) {
	n, k, a, c := p.N, p.K, p.A, p.C
	// region feasible
	if !(0 < c && c < k && k < n-1 && 0 <= a && a < k) {
		return false, "range"
	}
	if k*(k-a-1) != (n-k-1)*c {
		return false, "relation"
	}
	disc := (a-c)*(a-c) + 4*(k-c)
	t := 2*k + (n-1)*(a-c) // (g - f) times the square root of disc
	if t != 0 {            // not a conference graph: the eigenvalues must be integers
		d, square := isqrt(disc)
		if !square || (a-c+d)%2 != 0 {
			return false, "integrality"
		}
		r, s := (a-c+d)/2, (a-c-d)/2
		if (-k-(n-1)*s)%(r-s) != 0 || (k+(n-1)*r)%(r-s) != 0 {
			return false, "integrality"
		}
	}
	r, s, f, g := Eigen(p)
	const eps = 1e-9
	kf := float64(k)
	if (r+1)*(kf+r+2*r*s) > (kf+r)*(s+1)*(s+1)+eps || (s+1)*(kf+s+2*r*s) > (kf+s)*(r+1)*(r+1)+eps {
		return false, "krein"
	}
	if float64(n) > f*(f+3)/2+eps || float64(n) > g*(g+3)/2+eps {
		return false, "absolute"
	}
	return true, ""
	// endregion
}

// FeasibleUpTo lists the feasible parameter sets with n <= maxN, in the order of n, k, a, c.
func FeasibleUpTo(maxN int) []Params {
	var out []Params
	for n := 5; n <= maxN; n++ {
		for k := 2; k < n-1; k++ {
			for a := 0; a < k; a++ {
				for c := 1; c < k; c++ {
					if ok, _ := Feasible(Params{n, k, a, c}); ok {
						out = append(out, Params{n, k, a, c})
					}
				}
			}
		}
	}
	return out
}

func fromRule(n int, adj func(u, v int) bool) *graphs.Graph {
	g := graphs.New(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if adj(u, v) {
				_ = g.AddEdge(u, v)
			}
		}
	}
	return g
}

// Rook returns the rook's graph of the m x m board: the square (i, j) is the vertex m*i + j, and two squares are
// adjacent when they share a row or a column.
func Rook(m int) *graphs.Graph {
	return fromRule(m*m, func(u, v int) bool { return u/m == v/m || u%m == v%m })
}

// Triangular returns the triangular graph T(m), the line graph of K_m: its vertices are the pairs {i, j} of
// 0, ..., m-1, adjacent when they share an element.
func Triangular(m int) *graphs.Graph {
	var pairs [][2]int
	for i := 0; i < m; i++ {
		for j := i + 1; j < m; j++ {
			pairs = append(pairs, [2]int{i, j})
		}
	}
	return fromRule(len(pairs), func(u, v int) bool {
		p, q := pairs[u], pairs[v]
		return p[0] == q[0] || p[0] == q[1] || p[1] == q[0] || p[1] == q[1]
	})
}

// Clebsch returns the Clebsch graph: the 16 binary words of length 4, adjacent when they differ in one place or in
// all four places.
func Clebsch() *graphs.Graph {
	return fromRule(16, func(u, v int) bool {
		d := 0
		for x := u ^ v; x > 0; x &= x - 1 {
			d++
		}
		return d == 1 || d == 4
	})
}

// Squares returns the set of the nonzero squares modulo p, as a table indexed by the residue.
func Squares(p int) []bool {
	sq := make([]bool, p)
	for x := 1; x < p; x++ {
		sq[x*x%p] = true
	}
	return sq
}

// Paley returns the Paley graph P(p) for a prime p with p = 1 (mod 4): the vertices 0, ..., p-1, with x and y
// adjacent when x - y is a nonzero square modulo p.
func Paley(p int) *graphs.Graph {
	sq := Squares(p)
	return fromRule(p, func(u, v int) bool { return sq[(v-u+p)%p] })
}

// HoffmanSingleton returns the Hoffman-Singleton graph built from five pentagons P_h and five pentagrams Q_i. The
// vertex j of P_h is 5h + j and the vertex j of Q_i is 25 + 5i + j. P_h has the edges j ~ j+1, Q_i has the edges
// j ~ j+2, and the vertex j of P_h is adjacent to the vertex hi + j of Q_i, all modulo 5.
func HoffmanSingleton() *graphs.Graph {
	g := graphs.New(50)
	for h := 0; h < 5; h++ {
		for j := 0; j < 5; j++ {
			_ = g.AddEdge(5*h+j, 5*h+(j+1)%5)
			_ = g.AddEdge(25+5*h+j, 25+5*h+(j+2)%5)
			for i := 0; i < 5; i++ {
				_ = g.AddEdge(5*h+j, 25+5*i+(h*i+j)%5)
			}
		}
	}
	return g
}

// Windmill returns the friendship graph with k triangles: the center 0 and the edges 0 ~ 2i-1, 0 ~ 2i and
// 2i-1 ~ 2i for i = 1, ..., k.
func Windmill(k int) *graphs.Graph {
	g := graphs.New(2*k + 1)
	for i := 1; i <= k; i++ {
		_ = g.AddEdge(0, 2*i-1)
		_ = g.AddEdge(0, 2*i)
		_ = g.AddEdge(2*i-1, 2*i)
	}
	return g
}

// Friendship reports whether every two distinct vertices of g have exactly one common neighbour.
func Friendship(g *graphs.Graph) bool {
	n := g.N()
	m := g.Matrix()
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			common := 0
			for w := 0; w < n; w++ {
				common += m[u][w] * m[v][w]
			}
			if common != 1 {
				return false
			}
		}
	}
	return true
}

// Diameter returns the largest distance between two vertices of g, or -1 when g is not connected.
func Diameter(g *graphs.Graph) int {
	n := g.N()
	best := 0
	for s := 0; s < n; s++ {
		dist := make([]int, n)
		for v := range dist {
			dist[v] = -1
		}
		dist[s] = 0
		queue := []int{s}
		for i := 0; i < len(queue); i++ {
			for _, w := range g.Neighbors(queue[i]) {
				if dist[w] < 0 {
					dist[w] = dist[queue[i]] + 1
					queue = append(queue, w)
				}
			}
		}
		for _, d := range dist {
			if d < 0 {
				return -1
			}
			best = max(best, d)
		}
	}
	return best
}
