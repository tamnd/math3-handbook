package minors

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// graph is a multigraph with the vertices 0, ..., nv - 1.
type graph struct {
	nv    int
	edges [][2]int
}

// graphs returns small multigraphs with loops, parallel edges, several components and isolated vertices.
func graphs() []graph {
	return []graph{
		{4, Complete(4)},
		{4, [][2]int{{0, 1}, {0, 2}, {1, 2}, {1, 3}, {2, 3}}},
		{3, [][2]int{{0, 1}, {0, 1}, {1, 2}, {2, 2}, {1, 1}}},
		{6, [][2]int{{0, 1}, {1, 2}, {2, 0}, {3, 4}, {4, 4}}},
		{5, [][2]int{{0, 1}, {0, 1}, {0, 1}, {2, 3}}},
		{1, [][2]int{{0, 0}, {0, 0}}},
		{5, Wheel(4)},
		{6, Bipartite(3, 3)},
	}
}

// prop:mdm-bonds: the circuits of M(G)* are the bonds of G.
func TestBonds(t *testing.T) {
	for _, g := range graphs() {
		m := matroid.Graphic(g.nv, g.edges)
		if !slices.Equal(Dual(m).Circuits(), slices.Sorted(slices.Values(Bonds(g.nv, g.edges)))) {
			t.Fatalf("bonds of %v", g.edges)
		}
	}
}

// M(G) / e = M(G / e), for each edge e, also for loops and parallel edges.
func TestGraphContraction(t *testing.T) {
	for _, g := range graphs() {
		m := matroid.Graphic(g.nv, g.edges)
		for e := range g.edges {
			nv, h := ContractEdge(g.nv, g.edges, e)
			if !Equal(Contract(m, 1<<uint(e)), matroid.Graphic(nv, h)) {
				t.Fatalf("contraction of edge %d of %v", e, g.edges)
			}
		}
	}
}

// A graph with several components has the same cycle matroid as the graph in which one vertex of each component is
// glued to one vertex.
func TestGlue(t *testing.T) {
	g := graph{6, [][2]int{{0, 1}, {1, 2}, {2, 0}, {3, 4}, {4, 4}}} // vertex 5 is isolated
	h := [][2]int{{0, 1}, {1, 2}, {2, 0}, {0, 4}, {4, 4}}           // vertex 3 is glued to vertex 0
	if !Equal(matroid.Graphic(g.nv, g.edges), matroid.Graphic(5, h)) {
		t.Fatal("gluing changes the matroid")
	}
}

// prop:mdm-plane-dual: M(G*) = M(G)* for plane graphs and their duals, with the edge e* in the place of e.
func TestPlaneDual(t *testing.T) {
	// The graph of sec:mtd-opening, a = 12, b = 13, c = 23, d = 24, e = 34, with the vertices 1, 2, 3, 4 as 0, 1, 2, 3.
	// Faces: abc (vertex 0 of the dual), cde (vertex 1), the outer face abde (vertex 2).
	g := [][2]int{{0, 1}, {0, 2}, {1, 2}, {1, 3}, {2, 3}}
	gd := [][2]int{{0, 2}, {0, 2}, {0, 1}, {1, 2}, {1, 2}}
	if !Equal(matroid.Graphic(3, gd), Dual(matroid.Graphic(4, g))) {
		t.Fatal("plane dual of the graph with five edges")
	}
	// The wheel W_n: the rim edge i lies between the triangle i and the outer face n; the spoke i lies between the
	// triangles i - 1 and i.
	for n := 3; n <= 5; n++ {
		var d [][2]int
		for i := range n {
			d = append(d, [2]int{i, n})
		}
		for i := range n {
			d = append(d, [2]int{(i + n - 1) % n, i})
		}
		if !Equal(matroid.Graphic(n+1, d), Dual(matroid.Graphic(n+1, Wheel(n)))) {
			t.Fatalf("plane dual of W_%d", n)
		}
	}
	// Two drawings of the graph of four paths of lengths 1, 2, 2, 3 from 0 to 1. The faces lie between consecutive
	// paths. The first drawing has the paths in the order 1, 2, 2, 3 around the vertex 0 and the face lengths
	// 3, 4, 5, 4; the second has the order 1, 2, 3, 2 and the face lengths 3, 5, 5, 3.
	h := [][2]int{{0, 1}, {0, 2}, {2, 1}, {0, 3}, {3, 1}, {0, 4}, {4, 5}, {5, 1}}
	d1 := [][2]int{{3, 0}, {0, 1}, {0, 1}, {1, 2}, {1, 2}, {2, 3}, {2, 3}, {2, 3}}
	d2 := [][2]int{{3, 0}, {0, 1}, {0, 1}, {2, 3}, {2, 3}, {1, 2}, {1, 2}, {1, 2}}
	mh := Dual(matroid.Graphic(6, h))
	if !Equal(matroid.Graphic(4, d1), mh) || !Equal(matroid.Graphic(4, d2), mh) {
		t.Fatal("two drawings")
	}
	if degrees(4, d1) == degrees(4, d2) {
		t.Fatal("the two dual graphs have the same degrees")
	}
}

// degrees returns the sorted degrees of the vertices, as a string.
func degrees(nv int, edges [][2]int) string {
	deg := make([]int, nv)
	for _, e := range edges {
		deg[e[0]]++
		deg[e[1]]++
	}
	slices.Sort(deg)
	s := ""
	for _, d := range deg {
		s += string(rune('0' + d))
	}
	return s
}

// twoConnected reports whether the graph has at least three vertices, is connected, and stays connected when any
// one vertex goes.
func twoConnected(nv int, edges [][2]int) bool {
	if nv < 3 || GraphComponents(nv, edges, Full(len(edges))) != 1 {
		return false
	}
	for v := range nv {
		var rest [][2]int
		for _, e := range edges {
			if e[0] != v && e[1] != v {
				rest = append(rest, e)
			}
		}
		if GraphComponents(nv, rest, Full(len(rest))) != 2 { // v itself is now alone
			return false
		}
	}
	return true
}

// prop:mdm-graph-connected: for a loopless graph with at least three vertices and no isolated vertex, M(G) is
// connected exactly when G is 2-connected. All simple graphs on 3, 4 and 5 vertices are tested, and some with
// parallel edges.
func TestGraphConnected(t *testing.T) {
	for nv := 3; nv <= 5; nv++ {
		pairs := Complete(nv)
		for mask := Set(1); mask < 1<<uint(len(pairs)); mask++ {
			var edges [][2]int
			deg := make([]int, nv)
			for i, p := range pairs {
				if mask.Has(i) {
					edges = append(edges, p)
					deg[p[0]]++
					deg[p[1]]++
				}
			}
			if slices.Contains(deg, 0) {
				continue
			}
			if Connected(matroid.Graphic(nv, edges)) != twoConnected(nv, edges) {
				t.Fatalf("graph %v", edges)
			}
			dbl := append(slices.Clone(edges), edges[0])
			if Connected(matroid.Graphic(nv, dbl)) != twoConnected(nv, dbl) {
				t.Fatalf("graph %v", dbl)
			}
		}
	}
}

// thm:mdm-planar: the duals of M(K_5) and M(K_{3,3}) have the ranks and the shortest circuits of the proof.
func TestKuratowskiDuals(t *testing.T) {
	girth := func(m *matroid.Matroid) int {
		g := m.N + 1
		for _, c := range m.Circuits() {
			g = min(g, c.Len())
		}
		return g
	}
	k5, k33 := matroid.Graphic(5, Complete(5)), matroid.Graphic(6, Bipartite(3, 3))
	if Dual(k5).Rank() != 6 || k5.N != 10 || girth(k5) != 3 {
		t.Fatal("K_5")
	}
	if Dual(k33).Rank() != 4 || k33.N != 9 || girth(k33) != 4 {
		t.Fatal("K_{3,3}")
	}
}

// exr:mdm-whitney: in a 3-connected simple graph the stars of the vertices are exactly the cocircuits D of M(G)
// with M(G) \ D connected, and each automorphism of M(G) comes from exactly one automorphism of the graph.
func TestWhitney(t *testing.T) {
	prism := [][2]int{{0, 1}, {1, 2}, {2, 0}, {3, 4}, {4, 5}, {5, 3}, {0, 3}, {1, 4}, {2, 5}}
	for _, c := range []struct {
		g    graph
		auts int
	}{
		{graph{4, Complete(4)}, 24}, {graph{5, Complete(5)}, 120}, {graph{5, Wheel(4)}, 8},
		{graph{6, Wheel(5)}, 10}, {graph{6, Bipartite(3, 3)}, 72}, {graph{6, prism}, 12},
	} {
		m := matroid.Graphic(c.g.nv, c.g.edges)
		var stars, good []Set
		for v := range c.g.nv {
			var s Set
			for i, e := range c.g.edges {
				if e[0] == v || e[1] == v {
					s |= 1 << uint(i)
				}
			}
			stars = append(stars, s)
		}
		for _, d := range Dual(m).Circuits() {
			if Connected(Delete(m, d)) {
				good = append(good, d)
			}
		}
		slices.Sort(stars)
		if !slices.Equal(stars, good) || Automorphisms(m) != c.auts || graphAuts(c.g) != c.auts {
			t.Fatalf("graph %v", c.g.edges)
		}
	}
}

// graphAuts returns the number of permutations of the vertices that map edges to edges.
func graphAuts(g graph) int {
	adj := map[[2]int]bool{}
	for _, e := range g.edges {
		adj[[2]int{e[0], e[1]}], adj[[2]int{e[1], e[0]}] = true, true
	}
	k := 0
	for _, p := range perms(g.nv) {
		ok := true
		for _, e := range g.edges {
			ok = ok && adj[[2]int{p[e[0]], p[e[1]]}]
		}
		if ok {
			k++
		}
	}
	return k
}

// perms returns the n! permutations of {0, ..., n - 1}.
func perms(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range perms(n - 1) {
		for k := 0; k <= len(p); k++ {
			out = append(out, append(append(append([]int{}, p[:k]...), n-1), p[k:]...))
		}
	}
	return out
}
