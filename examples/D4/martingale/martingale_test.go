package martingale

import (
	"math"
	"math/rand/v2"
	"testing"
)

// A change of one edge changes the chromatic number by at most 1, on 100 random graphs G(20, 1/2).
func TestChromaticEdgeLipschitz(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 0))
	for k := 0; k < 100; k++ {
		g, err := Sample(20, 0.5, rng)
		if err != nil {
			t.Fatal(err)
		}
		a, _ := ChromaticNumber(g)
		u, v := rng.IntN(20), rng.IntN(19)
		if v >= u {
			v++
		}
		g.Toggle(u, v)
		b, _ := ChromaticNumber(g)
		if a-b > 1 || b-a > 1 {
			t.Fatalf("case %d: chromatic number went from %d to %d after one edge", k, a, b)
		}
	}
}

// The chromatic number of small graphs whose value is known: the empty graph, a path, an odd cycle, a complete
// graph, the Petersen graph, and the graph with no vertices.
func TestChromaticKnown(t *testing.T) {
	build := func(n int, edges [][2]int) Graph {
		g, _ := NewGraph(n)
		for _, e := range edges {
			g.Toggle(e[0], e[1])
		}
		return g
	}
	var k7, c7 [][2]int
	for v := 0; v < 7; v++ {
		c7 = append(c7, [2]int{v, (v + 1) % 7})
		for u := 0; u < v; u++ {
			k7 = append(k7, [2]int{u, v})
		}
	}
	petersen := [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 0}, {0, 5}, {1, 6}, {2, 7}, {3, 8}, {4, 9},
		{5, 7}, {7, 9}, {9, 6}, {6, 8}, {8, 5}}
	cases := []struct {
		name string
		g    Graph
		want int
	}{
		{"no vertices", build(0, nil), 0},
		{"empty", build(5, nil), 1},
		{"path", build(4, [][2]int{{0, 1}, {1, 2}, {2, 3}}), 2},
		{"odd cycle", build(7, c7), 3},
		{"complete", build(7, k7), 7},
		{"Petersen", build(10, petersen), 3},
	}
	for _, c := range cases {
		got, err := ChromaticNumber(c.g)
		if err != nil || got != c.want {
			t.Fatalf("%s: got %d, %v, want %d", c.name, got, err, c.want)
		}
	}
	big, _ := NewGraph(61)
	if _, err := ChromaticNumber(big); err != ErrSize {
		t.Fatalf("61 vertices: want ErrSize, got %v", err)
	}
	if _, err := NewGraph(65); err != ErrSize {
		t.Fatalf("65 vertices: want ErrSize, got %v", err)
	}
	if _, err := NewGraph(-1); err != ErrSize {
		t.Fatalf("-1 vertices: want ErrSize, got %v", err)
	}
}

// The edge exposure martingale of the clique number of G(4, 1/2) starts at the mean, found by a direct sum over
// the 64 graphs, ends at the value on the graph, and each step moves by at most 1, since the clique number is edge
// Lipschitz. The mean of the two children of each step is the parent, checked for the first edge.
func TestExposurePath(t *testing.T) {
	omega := func(g Graph) float64 { return float64(CliqueNumber(g)) }
	edges := Edges(4)
	sum := 0.0
	for x := 0; x < 64; x++ {
		g, _ := NewGraph(4)
		for j, e := range edges {
			if x>>uint(j)&1 == 1 {
				g.Toggle(e[0], e[1])
			}
		}
		sum += omega(g)
	}
	mean := sum / 64
	rng := rand.New(rand.NewPCG(3, 0))
	for k := 0; k < 20; k++ {
		g, _ := Sample(4, 0.5, rng)
		path, err := ExposurePath(g, 0.5, omega)
		if err != nil {
			t.Fatal(err)
		}
		if len(path) != 7 || math.Abs(path[0]-mean) > 1e-12 || path[6] != omega(g) {
			t.Fatalf("path %v: want 7 values from %v to %v", path, mean, omega(g))
		}
		for i := 1; i < len(path); i++ {
			if math.Abs(path[i]-path[i-1]) > 1+1e-12 {
				t.Fatalf("path %v moves by more than 1 at step %d", path, i)
			}
		}
	}
	with, _ := NewGraph(4)
	with.Toggle(0, 1)
	without, _ := NewGraph(4)
	a, _ := ExposurePath(with, 0.5, omega)
	b, _ := ExposurePath(without, 0.5, omega)
	if math.Abs((a[1]+b[1])/2-mean) > 1e-12 {
		t.Fatalf("children %v and %v do not average to %v", a[1], b[1], mean)
	}
	// The marked path of ex:expo-clique-four, along the edges {1, 2}, {1, 3}, {1, 4} and {3, 4}.
	marked, _ := NewGraph(4)
	marked.Toggle(0, 1)
	marked.Toggle(0, 2)
	marked.Toggle(0, 3)
	marked.Toggle(2, 3)
	path, _ := ExposurePath(marked, 0.5, omega)
	exact := []float64{151.0 / 64, 81.0 / 32, 11.0 / 4, 19.0 / 8, 11.0 / 4, 5.0 / 2, 3}
	for i, v := range exact {
		if math.Abs(path[i]-v) > 1e-12 {
			t.Fatalf("marked path %v: want %v", path, exact)
		}
	}
	for _, p := range []float64{-0.1, 1.1, math.NaN()} {
		if _, err := ExposurePath(marked, p, omega); err != ErrProb {
			t.Fatalf("p = %v: want ErrProb, got %v", p, err)
		}
	}
	big, _ := NewGraph(8)
	if _, err := ExposurePath(big, 0.5, omega); err != ErrSize {
		t.Fatalf("8 vertices: want ErrSize, got %v", err)
	}
}

// The vertex exposure martingale of the independence number moves by at most 1 at each vertex, on 10 graphs
// G(6, 1/2); the vertex steps are the steps C(i, 2) of the edge exposure.
func TestVertexExposure(t *testing.T) {
	alpha := func(g Graph) float64 { return float64(IndependenceNumber(g)) }
	rng := rand.New(rand.NewPCG(5, 0))
	for k := 0; k < 10; k++ {
		g, _ := Sample(6, 0.5, rng)
		path, err := ExposurePath(g, 0.5, alpha)
		if err != nil {
			t.Fatal(err)
		}
		for i := 2; i <= 6; i++ {
			prev, now := path[(i-1)*(i-2)/2], path[i*(i-1)/2]
			if math.Abs(now-prev) > 1+1e-12 {
				t.Fatalf("graph %d: vertex step %d moves from %v to %v", k, i, prev, now)
			}
		}
	}
}

// The triangle count changes by at most n - 2 when one edge changes, and by exactly n - 2 for an edge of the
// complete graph on 10 vertices.
func TestTriangles(t *testing.T) {
	g, _ := NewGraph(10)
	for v := 0; v < 10; v++ {
		for u := 0; u < v; u++ {
			g.Toggle(u, v)
		}
	}
	if got := Triangles(g); got != 120 {
		t.Fatalf("K_10 has %d triangles, want 120", got)
	}
	g.Toggle(3, 7)
	if got := Triangles(g); got != 112 {
		t.Fatalf("K_10 minus an edge has %d triangles, want 112", got)
	}
	rng := rand.New(rand.NewPCG(9, 0))
	for k := 0; k < 100; k++ {
		h, _ := Sample(12, 0.5, rng)
		a := Triangles(h)
		h.Toggle(rng.IntN(6), 6+rng.IntN(6))
		if d := Triangles(h) - a; d > 10 || d < -10 {
			t.Fatalf("case %d: one edge changed the triangle count by %d", k, d)
		}
	}
}
