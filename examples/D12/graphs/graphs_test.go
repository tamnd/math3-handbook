package graphs

import (
	"math/rand"
	"slices"
	"testing"
)

// random returns a digraph with n vertices in which each ordered pair (u, v),
// u != v, is an arc with the probability p, with a weight in [lo, hi].
func random(r *rand.Rand, n int, p float64, lo, hi int) *Digraph {
	g := New(n)
	for u := range n {
		for v := range n {
			if u != v && r.Float64() < p {
				g.AddArc(u, v, lo+r.Intn(hi-lo+1))
			}
		}
	}
	return g
}

// randomDAG returns an acyclic digraph: its arcs go from smaller to larger
// labels, and the labels are a random permutation of the vertices.
func randomDAG(r *rand.Rand, n int, p float64, lo, hi int) *Digraph {
	label := r.Perm(n)
	g := New(n)
	for u := range n {
		for v := range n {
			if label[u] < label[v] && r.Float64() < p {
				g.AddArc(u, v, lo+r.Intn(hi-lo+1))
			}
		}
	}
	return g
}

// respects reports whether order lists every vertex once and puts u before v
// for each arc (u, v).
func respects(g *Digraph, order []int) bool {
	if len(order) != g.N() {
		return false
	}
	at := make([]int, g.N())
	for i := range at {
		at[i] = -1
	}
	for i, v := range order {
		if at[v] >= 0 {
			return false
		}
		at[v] = i
	}
	for u, out := range g.Out {
		for _, a := range out {
			if at[u] >= at[a.To] {
				return false
			}
		}
	}
	return true
}

// samePartition reports whether two labellings of the vertices give the same classes.
func samePartition(a, b []int) bool {
	ab, ba := map[int]int{}, map[int]int{}
	for v := range a {
		if x, ok := ab[a[v]]; ok && x != b[v] {
			return false
		}
		if y, ok := ba[b[v]]; ok && y != a[v] {
			return false
		}
		ab[a[v]], ba[b[v]] = b[v], a[v]
	}
	return true
}

func TestDFSTimes(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for range 300 {
		n := 1 + r.Intn(12)
		g := random(r, n, r.Float64()*0.4, 1, 1)
		s := g.DFS()
		times := map[int]bool{}
		for u := range n {
			times[s.D[u]], times[s.F[u]] = true, true
			if s.D[u] >= s.F[u] {
				t.Fatal("discovery after finish")
			}
		}
		if len(times) != 2*n {
			t.Fatal("the times are not 1, ..., 2n")
		}
		// the parenthesis lemma: two intervals are disjoint or nested
		for u := range n {
			for v := range n {
				du, fu, dv, fv := s.D[u], s.F[u], s.D[v], s.F[v]
				if u != v && du < dv && dv < fu && fu < fv {
					t.Fatal("intervals overlap")
				}
			}
		}
		// a cycle exists exactly when there is a back arc; the closure finds cycles
		cl := g.Closure()
		cyc := false
		for u, out := range g.Out {
			for _, a := range out {
				if cl[a.To][u] {
					cyc = true
				}
				if s.Class(u, a.To) == "cross" && s.D[a.To] > s.D[u] {
					t.Fatal("a cross arc goes to a later vertex")
				}
			}
		}
		if g.HasCycle() != cyc {
			t.Fatal("HasCycle disagrees with the closure")
		}
		if o, ok := g.Kahn(); ok == cyc || (ok && !respects(g, o)) {
			t.Fatal("Kahn is wrong")
		}
		if o, ok := g.TopoSort(); ok == cyc || (ok && !respects(g, o)) {
			t.Fatal("TopoSort is wrong")
		}
	}
}

func TestTopologicalOrders(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for range 300 {
		g := randomDAG(r, 1+r.Intn(60), r.Float64()*0.3, -5, 9)
		for _, f := range []func() ([]int, bool){g.Kahn, g.TopoSort} {
			o, ok := f()
			if !ok || !respects(g, o) {
				t.Fatal("an order does not respect an arc")
			}
		}
	}
}

func TestStrongComponents(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for range 400 {
		n := 1 + r.Intn(40)
		g := random(r, n, r.Float64()*3/float64(n), 0, 0)
		c1, k1 := g.Kosaraju()
		c2, k2 := g.TarjanSCC()
		if k1 != k2 || !samePartition(c1, c2) {
			t.Fatal("Kosaraju and Tarjan disagree")
		}
		cl := g.Closure()
		for u := range n {
			for v := range n {
				if (c1[u] == c1[v]) != (cl[u][v] && cl[v][u]) {
					t.Fatal("a component is not a class of mutual reachability")
				}
			}
		}
		for u, out := range g.Out {
			for _, a := range out {
				if c1[u] > c1[a.To] || c2[u] < c2[a.To] {
					t.Fatal("the components are not in topological order")
				}
			}
		}
		if g.Condense(c1, k1).HasCycle() {
			t.Fatal("the component graph has a cycle")
		}
	}
}

func TestTwoSAT(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for range 500 {
		n := 1 + r.Intn(6)
		var cs [][2]int
		for range r.Intn(3 * n) {
			cs = append(cs, [2]int{r.Intn(2 * n), r.Intn(2 * n)})
		}
		holds := func(x []bool) bool {
			lit := func(l int) bool { return x[l/2] != (l%2 == 1) }
			for _, c := range cs {
				if !lit(c[0]) && !lit(c[1]) {
					return false
				}
			}
			return true
		}
		sat := false
		for mask := range 1 << n {
			x := make([]bool, n)
			for i := range n {
				x[i] = mask>>i&1 == 1
			}
			sat = sat || holds(x)
		}
		x, ok := TwoSAT(n, cs)
		if ok != sat || (ok && !holds(x)) {
			t.Fatal("TwoSAT is wrong")
		}
	}
}

func TestShortestPaths(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := range 400 {
		n := 1 + r.Intn(25)
		var g *Digraph
		if trial%2 == 0 {
			// w(u, v) = c + p(u) - p(v) with c >= 0: negative arcs, but no negative cycle
			g = New(n)
			p := make([]int, n)
			for v := range p {
				p[v] = r.Intn(20)
			}
			h := random(r, n, 0.3, 0, 9)
			for u, out := range h.Out {
				for _, a := range out {
					g.AddArc(u, a.To, a.W+p[u]-p[a.To])
				}
			}
		} else {
			g = random(r, n, 0.25, -3, 9)
		}
		fw, ok1 := g.FloydWarshall()
		jo, ok2 := g.Johnson()
		if ok1 != ok2 {
			t.Fatal("Floyd-Warshall and Johnson disagree on a negative cycle")
		}
		if trial%2 == 0 && !ok1 {
			t.Fatal("a negative cycle in a reweighted graph")
		}
		anyBad := false
		for s := range n {
			bf, _, ok3 := g.BellmanFord(s)
			if !ok3 {
				anyBad = true
			}
			if ok1 && (!ok3 || !slices.Equal(bf, fw[s]) || !slices.Equal(bf, jo[s])) {
				t.Fatal("the shortest-path algorithms disagree")
			}
			bfs, cl := g.BFS(s), g.Closure()
			for v := range n {
				if (bfs[v] >= 0) != cl[s][v] {
					t.Fatal("BFS and the closure disagree")
				}
			}
		}
		if anyBad == ok1 {
			t.Fatal("Bellman-Ford and Floyd-Warshall disagree on a negative cycle")
		}
	}
}

func TestDAGPaths(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for range 300 {
		n := 1 + r.Intn(12)
		g := randomDAG(r, n, 0.4, -5, 9)
		order, _ := g.Kahn()
		s := r.Intn(n)
		count, short, long := g.DAGPaths(order, s)
		bf, _, _ := g.BellmanFord(s)
		// count and weigh the paths from s by brute force
		c, lo, hi := make([]int, n), make([]int, n), make([]int, n)
		for v := range n {
			lo[v], hi[v] = Inf, -Inf
		}
		var walk func(u, w int)
		walk = func(u, w int) {
			c[u]++
			lo[u], hi[u] = min(lo[u], w), max(hi[u], w)
			for _, a := range g.Out[u] {
				walk(a.To, w+a.W)
			}
		}
		walk(s, 0)
		if !slices.Equal(count, c) || !slices.Equal(short, lo) || !slices.Equal(long, hi) || !slices.Equal(short, bf) {
			t.Fatal("DAGPaths is wrong")
		}
	}
}

func TestDifferenceConstraints(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for range 400 {
		n := 1 + r.Intn(8)
		var cs []Constraint
		g := New(n)
		for range r.Intn(3 * n) {
			c := Constraint{r.Intn(n), r.Intn(n), r.Intn(15) - 5}
			cs = append(cs, c)
			g.AddArc(c.I, c.J, c.B)
		}
		x, ok := SolveDifference(n, cs)
		_, noNeg := g.FloydWarshall()
		if ok != noNeg {
			t.Fatal("solvable exactly when there is no negative cycle")
		}
		for _, c := range cs {
			if ok && x[c.J]-x[c.I] > c.B {
				t.Fatal("a constraint fails")
			}
		}
	}
}
