package stability

import (
	"math/bits"
	"math/rand"
	"reflect"
	"testing"
)

// wagner is the graph of the worked example of Section 1.8: the vertex i is adjacent to i-1, i+1 and i+4 modulo 8.
func wagner() Graph {
	g := New(8)
	for i := range 8 {
		g.AddEdge(i, (i+1)%8)
		g.AddEdge(i, (i+4)%8)
	}
	return g
}

// join adds all edges between two graphs.
func join(a, b Graph) Graph {
	g := New(len(a) + len(b))
	copy(g, a)
	for i, nb := range b {
		g[len(a)+i] = nb << len(a)
	}
	for u := range a {
		for v := range b {
			g.AddEdge(u, len(a)+v)
		}
	}
	return g
}

func colorable(g Graph, r int) bool {
	color := make([]int, len(g))
	var try func(v int) bool
	try = func(v int) bool {
		if v == len(g) {
			return true
		}
		for c := range r {
			ok := true
			for u := range v {
				if g[v]>>u&1 == 1 && color[u] == c {
					ok = false
				}
			}
			if ok {
				color[v] = c
				if try(v + 1) {
					return true
				}
			}
		}
		return false
	}
	return try(0)
}

// randomFree adds the pairs in random order, each if no K_{r+1} appears, and stops after a random number of pairs.
func randomFree(rng *rand.Rand, n, r int) Graph {
	g := New(n)
	stop := rng.Intn(n*(n-1)/2 + 1)
	for i, p := range rng.Perm(n * n) {
		u, v := p/n, p%n
		if u >= v || i > 2*stop {
			continue
		}
		h := append(Graph{}, g...)
		h.AddEdge(u, v)
		if h.Cliques(r+1) == 0 {
			g = h
		}
	}
	return g
}

func TestPentagon(t *testing.T) {
	g := PentagonBlowup(2)
	d, side := Distance(g)
	if g.Edges() != 20 || d != 4 || g.Inside(side)+g.Inside(g.all()&^side) != 4 {
		t.Fatalf("blow-up of the pentagon: %d edges, distance %d", g.Edges(), d)
	}
	if TuranEdges(10, 2) != 25 {
		t.Fatal("t_2(10)")
	}
	for a := 1; a <= 4; a++ {
		if d, _ := Distance(PentagonBlowup(a)); d != a*a {
			t.Fatalf("parts of size %d: distance %d", a, d)
		}
	}
}

func TestWagner(t *testing.T) {
	g := wagner()
	parts := Partition(g)
	want := []uint32{1<<0 | 1<<2 | 1<<3 | 1<<5 | 1<<6, 1<<1 | 1<<4 | 1<<7}
	if !reflect.DeepEqual(parts, want) {
		t.Fatalf("parts %b", parts)
	}
	d, _ := Distance(g)
	if g.Cliques(3) != 0 || g.Edges() != 12 || InnerEdges(g, parts) != 3 || d != 2 {
		t.Fatalf("inner edges %d, distance %d", InnerEdges(g, parts), d)
	}
}

// TestPartition checks the bound of thm:tstb-furedi and the degrees of thm:tstb-degree-majorization.
func TestPartition(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for i := range 3000 {
		r := 2 + i%3
		n := 1 + rng.Intn(14)
		g := randomFree(rng, n, r)
		parts := Partition(g)
		if len(parts) > r {
			t.Fatalf("%d parts for r = %d", len(parts), r)
		}
		inner := InnerEdges(g, parts)
		pairs := n * n
		for _, p := range parts {
			k := bits.OnesCount32(p)
			pairs -= k * k
			for s := p; s != 0; s &= s - 1 {
				if v := bits.TrailingZeros32(s); bits.OnesCount32(g[v]) > n-k {
					t.Fatalf("vertex %d has degree above %d", v, n-k)
				}
			}
		}
		if g.Edges()+inner > pairs/2 || pairs/2 > TuranEdges(n, r) {
			t.Fatalf("n = %d, r = %d: %d edges, %d inner edges", n, r, g.Edges(), inner)
		}
	}
}

// TestRademacher checks thm:tstb-rademacher on all graphs with at most 7 vertices, and that the bound is reached.
func TestRademacher(t *testing.T) {
	for n := 3; n <= 7; n++ {
		var pairs [][2]int
		for u := range n {
			for v := u + 1; v < n; v++ {
				pairs = append(pairs, [2]int{u, v})
			}
		}
		m := n*n/4 + 1
		least, count := 1<<30, 0
		for s := uint32(1)<<m - 1; s < 1<<len(pairs); {
			g := New(n)
			for w := s; w != 0; w &= w - 1 {
				p := pairs[bits.TrailingZeros32(w)]
				g.AddEdge(p[0], p[1])
			}
			least = min(least, g.Cliques(3))
			count++
			c := s & -s
			q := s + c
			s = (s^q)>>2/c | q
		}
		t.Logf("n = %d: %d graphs with %d edges, at least %d triangles", n, count, m, least)
		if least != n/2 {
			t.Fatalf("n = %d: least number of triangles %d", n, least)
		}
	}
}

// TestCounting checks thm:tstb-moon-moser, cor:tstb-many-cliques, lem:tstb-far and thm:tstb-efps on random graphs.
func TestCounting(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for range 3000 {
		n := 1 + rng.Intn(9)
		p := rng.Float64()
		g := New(n)
		for u := range n {
			for v := range u {
				if rng.Float64() < p {
					g.AddEdge(u, v)
				}
			}
		}
		m := g.Edges()
		for s := 2; g.Cliques(s) > 0; s++ {
			a, b, c := g.Cliques(s-1), g.Cliques(s), g.Cliques(s+1)
			if c*(s*s-1)*a < b*(s*s*b-n*a) {
				t.Fatalf("Moon-Moser fails for s = %d: %d %d %d", s, a, b, c)
			}
		}
		x := 1 / (1 - 2*float64(m)/float64(n*n))
		bound := float64(n)
		for s := 1; float64(s) <= x && s < n; s++ {
			bound *= (x - float64(s)) * float64(n) / (float64(s+1) * x)
			if float64(g.Cliques(s+1)) < bound-1e-9 {
				t.Fatalf("n = %d, m = %d, s = %d: %d below %f", n, m, s, g.Cliques(s+1), bound)
			}
		}
		d, _ := Distance(g)
		tri := g.Cliques(3)
		if 24*tri < n*(4*(m+d)-n*n) {
			t.Fatalf("n = %d, m = %d, D = %d, %d triangles", n, m, d, tri)
		}
		if tri == 0 && (2*d > m || n*n*d > n*n*m-4*m*m || 16*d > n*n) {
			t.Fatalf("n = %d, m = %d, D = %d", n, m, d)
		}
	}
}

// TestDegree checks the join of the pentagon and three independent vertices, and the join with a complete graph.
func TestDegree(t *testing.T) {
	c5 := PentagonBlowup(1)
	g := join(c5, New(3))
	if g.Edges() != 20 || g.MinDegree() != 5 || g.Cliques(4) != 0 || colorable(g, 3) || !colorable(g, 4) {
		t.Fatal("the graph on 8 vertices")
	}
	for r := 3; r <= 6; r++ {
		h := join(c5, Turan(r-2, r-2))
		if h.MinDegree() != r || h.Cliques(r+1) != 0 || colorable(h, r) {
			t.Fatalf("the join with K_%d", r-2)
		}
	}
}

func TestTable(t *testing.T) {
	counts := []int{1, 1, 2, 3, 7, 14, 38, 107, 410, 1897}
	largest := []int{0, 0, 0, 0, 0, 1, 1, 1, 2, 2}
	for n := 1; n <= 9; n++ {
		if k := len(TriangleFree(n)); k != counts[n] {
			t.Fatalf("n = %d: %d graphs", n, k)
		}
		rows := Table(n)
		top, bip := 0, 0
		for _, r := range rows {
			top = max(top, r.Max)
			if r.Max > 0 {
				bip = r.M
			}
		}
		t.Logf("n = %d: %v", n, rows)
		if top != largest[n] {
			t.Errorf("n = %d: largest distance %d", n, top)
		}
		if n >= 5 && bip != (n-1)*(n-1)/4+1 {
			t.Errorf("n = %d: a non-bipartite graph has at most %d edges", n, bip)
		}
	}
}
