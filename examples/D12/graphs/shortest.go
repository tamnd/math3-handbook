package graphs

import "github.com/tamnd/math3-handbook/examples/D12/dict"

// BellmanFord returns the shortest-path weights from s, with Inf for the vertices
// that s does not reach, and the parent of each vertex on a shortest path. It
// returns false if a cycle of negative weight can be reached from s.
// region bellman-ford
func (g *Digraph) BellmanFord(s int) (dist, parent []int, ok bool) {
	n := g.N()
	dist, parent = make([]int, n), make([]int, n)
	for v := range n {
		dist[v], parent[v] = Inf, -1
	}
	dist[s] = 0
	for pass := 1; pass <= n; pass++ {
		changed := false
		for u := range n {
			if dist[u] == Inf {
				continue
			}
			for _, a := range g.Out[u] {
				if dist[u]+a.W < dist[a.To] { // relax the arc (u, a.To)
					dist[a.To] = dist[u] + a.W
					parent[a.To] = u
					changed = true
				}
			}
		}
		if !changed {
			return dist, parent, true
		}
	}
	return dist, parent, false // pass n changed an estimate: a negative cycle
}

// endregion bellman-ford

// FloydWarshall returns the table of shortest-path weights between all pairs,
// and false if the digraph has a cycle of negative weight.
// region floyd-warshall
func (g *Digraph) FloydWarshall() ([][]int, bool) {
	n := g.N()
	d := make([][]int, n)
	for i := range n {
		d[i] = make([]int, n)
		for j := range n {
			d[i][j] = Inf
		}
		d[i][i] = 0
		for _, a := range g.Out[i] {
			d[i][a.To] = min(d[i][a.To], a.W)
		}
	}
	for k := range n { // now allow k as an inner vertex
		for i := range n {
			for j := range n {
				if d[i][k] < Inf && d[k][j] < Inf && d[i][k]+d[k][j] < d[i][j] {
					d[i][j] = d[i][k] + d[k][j]
				}
			}
		}
	}
	for i := range n {
		if d[i][i] < 0 {
			return d, false
		}
	}
	return d, true
}

// endregion floyd-warshall

// Closure returns the transitive closure: t[i][j] is true when there is a walk
// from i to j, of length 0 or more. It is Warshall's algorithm.
func (g *Digraph) Closure() [][]bool {
	n := g.N()
	t := make([][]bool, n)
	for i := range n {
		t[i] = make([]bool, n)
		t[i][i] = true
		for _, a := range g.Out[i] {
			t[i][a.To] = true
		}
	}
	for k := range n {
		for i := range n {
			if t[i][k] {
				for j := range n {
					t[i][j] = t[i][j] || t[k][j]
				}
			}
		}
	}
	return t
}

// Dijkstra returns the shortest-path weights from s when all weights are at
// least 0. It uses the heap with DecreaseKey of Chapter 4.
func (g *Digraph) Dijkstra(s int) []int {
	n := g.N()
	d := make([]int, n)
	for v := range n {
		d[v] = Inf
	}
	q := dict.NewHeap(n)
	d[s] = 0
	q.Insert(s, 0)
	for q.Len() > 0 {
		u, _, _ := q.ExtractMin()
		for _, a := range g.Out[u] {
			if nd := d[u] + a.W; nd < d[a.To] {
				if d[a.To] == Inf {
					q.Insert(a.To, nd)
				} else {
					q.DecreaseKey(a.To, nd)
				}
				d[a.To] = nd
			}
		}
	}
	return d
}

// Johnson returns the table of shortest-path weights between all pairs, and
// false if the digraph has a cycle of negative weight. It reweights the arcs
// with the potentials h from one run of Bellman-Ford, and runs Dijkstra from
// each vertex.
// region johnson
func (g *Digraph) Johnson() ([][]int, bool) {
	n := g.N()
	q := New(n + 1) // g with a new vertex n and the arcs (n, v) of weight 0
	for u := range n {
		q.Out[u] = g.Out[u]
		q.AddArc(n, u, 0)
	}
	h, _, ok := q.BellmanFord(n)
	if !ok {
		return nil, false
	}
	r := New(n) // the same arcs with the weights w(u, v) + h(u) - h(v) >= 0
	for u := range n {
		for _, a := range g.Out[u] {
			r.AddArc(u, a.To, a.W+h[u]-h[a.To])
		}
	}
	d := make([][]int, n)
	for u := range n {
		d[u] = r.Dijkstra(u)
		for v := range n {
			if d[u][v] < Inf {
				d[u][v] += h[v] - h[u] // undo the reweighting
			}
		}
	}
	return d, true
}

// endregion johnson

// Constraint is the inequality x[J] - x[I] <= B.
type Constraint struct{ I, J, B int }

// SolveDifference finds a solution of a system of difference constraints on the
// unknowns x[0], ..., x[n-1], or returns false if the system has none.
func SolveDifference(n int, cs []Constraint) ([]int, bool) {
	g := New(n + 1) // the constraint graph with the extra source n
	for _, c := range cs {
		g.AddArc(c.I, c.J, c.B)
	}
	for v := range n {
		g.AddArc(n, v, 0)
	}
	d, _, ok := g.BellmanFord(n)
	if !ok {
		return nil, false
	}
	return d[:n], true
}
