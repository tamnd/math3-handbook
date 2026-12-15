package graphs

import (
	"math/rand"
	"slices"
	"strings"
	"testing"
)

// random returns a graph on n vertices where each pair is an edge with probability p.
func random(r *rand.Rand, n int, p float64) *Graph {
	g := New(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if r.Float64() < p {
				g.mustAdd(u, v)
			}
		}
	}
	return g
}

func sum(xs []int) int {
	s := 0
	for _, x := range xs {
		s += x
	}
	return s
}

func TestHandshake(t *testing.T) {
	r := rand.New(rand.NewSource(9))
	for trial := 0; trial < 200; trial++ {
		g := random(r, 1+r.Intn(30), r.Float64())
		d := g.Degrees()
		if sum(d) != 2*g.M() {
			t.Fatalf("degree sum %d, want 2 * %d", sum(d), g.M())
		}
		odd := 0
		for _, x := range d {
			odd += x % 2
		}
		if odd%2 != 0 {
			t.Fatalf("%d vertices of odd degree", odd)
		}
		if len(g.Edges()) != g.M() {
			t.Fatalf("Edges lists %d edges, want %d", len(g.Edges()), g.M())
		}
	}
}

func TestAddEdgeRefuses(t *testing.T) {
	g := New(3)
	if err := g.AddEdge(0, 1); err != nil {
		t.Fatal(err)
	}
	for _, e := range [][2]int{{1, 0}, {2, 2}, {0, 3}, {-1, 0}} {
		if g.AddEdge(e[0], e[1]) == nil {
			t.Fatalf("AddEdge(%d, %d) was accepted", e[0], e[1])
		}
	}
	if g.M() != 1 {
		t.Fatalf("%d edges, want 1", g.M())
	}
}

func TestReadWrite(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 50; trial++ {
		g := random(r, r.Intn(12), 0.4)
		h, err := Read(strings.NewReader("# a test\n\n" + g.String()))
		if err != nil {
			t.Fatal(err)
		}
		if !slices.Equal(g.Edges(), h.Edges()) || g.N() != h.N() {
			t.Fatalf("read back a different graph:\n%s\n%s", g, h)
		}
	}
	for _, bad := range []string{"", "3\n0 0\n", "3\n0 1\n1 0\n", "3\n0 5\n", "3\n0 1 2\n", "x\n"} {
		if _, err := Read(strings.NewReader(bad)); err == nil {
			t.Fatalf("Read accepted %q", bad)
		}
	}
}

func TestMatrixComplement(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 50; trial++ {
		n := 1 + r.Intn(10)
		g := random(r, n, 0.5)
		a, b := g.Matrix(), g.Complement().Matrix()
		for u := 0; u < n; u++ {
			if sum(a[u]) != g.Degree(u) {
				t.Fatalf("row %d of the matrix sums to %d, want %d", u, sum(a[u]), g.Degree(u))
			}
			for v := 0; v < n; v++ {
				if a[u][v] != a[v][u] {
					t.Fatal("the matrix is not symmetric")
				}
				if u != v && a[u][v]+b[u][v] != 1 {
					t.Fatalf("the pair %d %d is in both or in neither", u, v)
				}
			}
		}
		if g.M()+g.Complement().M() != n*(n-1)/2 {
			t.Fatal("g and its complement do not share out the pairs")
		}
	}
}

func TestInduced(t *testing.T) {
	p := Petersen()
	h := p.Induced([]int{0, 1, 2, 3, 4})
	if !slices.Equal(h.Edges(), Cycle(5).Edges()) {
		t.Fatalf("the outer vertices of the Petersen graph induce %v", h.Edges())
	}
}

func TestSpecial(t *testing.T) {
	cases := []struct {
		name string
		g    *Graph
		n, m int
	}{
		{"K_5", Complete(5), 5, 10},
		{"C_6", Cycle(6), 6, 6},
		{"P_4", Path(4), 4, 3},
		{"K_{3,3}", CompleteBipartite(3, 3), 6, 9},
		{"Q_3", Hypercube(3), 8, 12},
		{"Q_4", Hypercube(4), 16, 32},
		{"Petersen", Petersen(), 10, 15},
	}
	for _, c := range cases {
		if c.g.N() != c.n || c.g.M() != c.m {
			t.Fatalf("%s has %d vertices and %d edges, want %d and %d", c.name, c.g.N(), c.g.M(), c.n, c.m)
		}
	}
	for v := 0; v < 10; v++ {
		if Petersen().Degree(v) != 3 {
			t.Fatal("the Petersen graph is not 3-regular")
		}
	}
	// two vertices of the Petersen graph have one common neighbour when they are not adjacent, none when they are
	p := Petersen()
	for u := 0; u < 10; u++ {
		for v := u + 1; v < 10; v++ {
			common := 0
			for _, w := range p.Neighbors(u) {
				if p.HasEdge(w, v) {
					common++
				}
			}
			want := 1
			if p.HasEdge(u, v) {
				want = 0
			}
			if common != want {
				t.Fatalf("%d and %d have %d common neighbours, want %d", u, v, common, want)
			}
		}
	}
}
