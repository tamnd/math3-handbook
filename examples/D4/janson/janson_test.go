package janson

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(a, b float64) bool { return math.Abs(a-b) <= 1e-9*math.Max(1, math.Abs(b)) }

// The sums of MuDelta over the triangle sets of K_n match the formulas mu = C(n, 3) p^3 and
// Delta = 3 (n - 3) C(n, 3) p^5 of TriangleMuDelta.
func TestMuDeltaTriangles(t *testing.T) {
	for n := 0; n <= 9; n++ {
		for _, p := range []float64{0, 0.1, 0.5, 1} {
			q := make([]float64, n*(n-1)/2)
			for i := range q {
				q[i] = p
			}
			mu, delta, err := MuDelta(TriangleSets(n), q)
			if err != nil {
				t.Fatal(err)
			}
			wmu, wdelta := TriangleMuDelta(n, p)
			if !near(mu, wmu) || !near(delta, wdelta) {
				t.Errorf("n=%d p=%v: MuDelta gives %v, %v, the formulas %v, %v", n, p, mu, delta, wmu, wdelta)
			}
		}
	}
}

// Two sets that do not meet add nothing to Delta; a repeated set counts as a dependent pair both ways.
func TestMuDeltaSmall(t *testing.T) {
	p := []float64{0.5, 0.5, 0.5, 0.5}
	mu, delta, err := MuDelta([][]int{{0, 1}, {2, 3}}, p)
	if err != nil || !near(mu, 0.5) || delta != 0 {
		t.Errorf("disjoint sets: %v %v %v", mu, delta, err)
	}
	mu, delta, err = MuDelta([][]int{{0, 1}, {0, 1}}, p)
	if err != nil || !near(mu, 0.5) || !near(delta, 0.5) {
		t.Errorf("repeated set: %v %v %v", mu, delta, err)
	}
	mu, delta, err = MuDelta(nil, p)
	if err != nil || mu != 0 || delta != 0 {
		t.Errorf("no sets: %v %v %v", mu, delta, err)
	}
	if _, _, err := MuDelta([][]int{{4}}, p); err == nil {
		t.Error("a point outside the ground set must be an error")
	}
	if _, _, err := MuDelta([][]int{{0}}, []float64{1.5}); err == nil {
		t.Error("a probability above 1 must be an error")
	}
}

// The numbers of the text: G(20, 0.1) and G(6, 1/2).
func TestBoundsNumbers(t *testing.T) {
	mu, delta := TriangleMuDelta(20, 0.1)
	h, j := TriangleBounds(20, 0.1)
	if !near(mu, 1.14) || !near(delta, 0.5814) || math.Abs(h-0.3196) > 5e-5 || math.Abs(j-0.4277) > 5e-5 {
		t.Errorf("n=20 p=0.1: mu=%v Delta=%v harris=%v janson=%v", mu, delta, h, j)
	}
	h, j = TriangleBounds(6, 0.5)
	if math.Abs(h-0.0692) > 5e-5 || math.Abs(j-0.5738) > 5e-5 {
		t.Errorf("n=6 p=1/2: harris=%v janson=%v", h, j)
	}
	// The edge cases: no triangle can occur, or every triangle occurs.
	for _, n := range []int{0, 1, 2} {
		if h, j := TriangleBounds(n, 0.7); h != 1 || j != 1 {
			t.Errorf("n=%d: bounds %v %v, want 1 and 1", n, h, j)
		}
	}
	if h, j := TriangleBounds(10, 0); h != 1 || j != 1 {
		t.Errorf("p=0: bounds %v %v, want 1 and 1", h, j)
	}
	if h, _ := TriangleBounds(10, 1); h != 0 {
		t.Errorf("p=1: harris %v, want 0", h)
	}
}

// For n = 100 and the ten values p = 0.003, ..., 0.03, the estimate from 20000 samples (seed 9) lies between the
// two bounds, up to 3 standard errors sqrt(q(1-q)/20000) of the estimate q; the bounds are in order.
func TestEstimateBetweenBounds(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 9))
	const trials = 20000
	for i := 1; i <= 10; i++ {
		p := 0.003 * float64(i)
		h, j := TriangleBounds(100, p)
		if h > j {
			t.Fatalf("p=%v: Harris %v above Janson %v", p, h, j)
		}
		q, err := TriangleFree(100, p, trials, rng)
		if err != nil {
			t.Fatal(err)
		}
		se := math.Sqrt(q * (1 - q) / trials)
		if q < h-3*se || q > j+3*se {
			t.Errorf("p=%v: estimate %v outside [%v, %v] by more than 3 standard errors %v", p, q, h, j, se)
		}
	}
}

// Random draws the right number of edges on average, and handles p = 0, p = 1 and n < 2.
func TestRandom(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	edges := func(g *Graph) int {
		e := 0
		for u := 0; u < g.N; u++ {
			e += count(g.adj[u])
		}
		return e / 2
	}
	if e := edges(Random(30, 1, rng)); e != 435 {
		t.Errorf("p=1: %d edges, want 435", e)
	}
	if e := edges(Random(30, 0, rng)); e != 0 {
		t.Errorf("p=0: %d edges, want 0", e)
	}
	for _, n := range []int{0, 1} {
		if g := Random(n, 0.5, rng); g.N != n || edges(g) != 0 {
			t.Errorf("n=%d: wrong graph", n)
		}
	}
	if e := edges(Random(10, 1e-300, rng)); e != 0 {
		t.Errorf("p=1e-300: %d edges, want 0", e)
	}
	total := 0
	for k := 0; k < 200; k++ {
		total += edges(Random(100, 0.1, rng))
	}
	if mean := float64(total) / 200; math.Abs(mean-495) > 10 {
		t.Errorf("p=0.1: mean %v edges, want about 495", mean)
	}
	if !Random(3, 1, rng).HasTriangle() || Random(50, 0, rng).HasTriangle() {
		t.Error("HasTriangle is wrong on K_3 or on the empty graph")
	}
	if _, err := TriangleFree(10, 0.5, 0, rng); err == nil {
		t.Error("zero trials must be an error")
	}
	if _, err := TriangleFree(10, -0.1, 5, rng); err == nil {
		t.Error("a negative p must be an error")
	}
	if q, err := TriangleFree(2, 1, 5, rng); err != nil || q != 1 {
		t.Errorf("n=2: estimate %v, want 1", q)
	}
}

// bruteAlpha returns the independence number by trying every set; it is for small graphs only.
func bruteAlpha(g *Graph) int {
	best := 0
	for mask := 0; mask < 1<<g.N; mask++ {
		ok, size := true, 0
		for u := 0; u < g.N && ok; u++ {
			if mask>>u&1 == 0 {
				continue
			}
			size++
			for v := u + 1; v < g.N; v++ {
				if mask>>v&1 == 1 && g.HasEdge(u, v) {
					ok = false
					break
				}
			}
		}
		if ok && size > best {
			best = size
		}
	}
	return best
}

// The coloring is proper, its classes come in order of size, its first class is a largest independent set, and it
// uses at least n / alpha colors.
func TestColoring(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 3))
	for trial := 0; trial < 40; trial++ {
		n := trial % 15
		g := Random(n, 0.5, rng)
		color, k := ColorByIndependentSets(g)
		alpha := IndependenceNumber(g)
		if alpha != bruteAlpha(g) {
			t.Fatalf("n=%d: independence number %d, brute force %d", n, alpha, bruteAlpha(g))
		}
		size := make([]int, k)
		for v := 0; v < n; v++ {
			if color[v] < 0 || color[v] >= k {
				t.Fatalf("n=%d: color %d out of range", n, color[v])
			}
			size[color[v]]++
			for u := 0; u < v; u++ {
				if g.HasEdge(u, v) && color[u] == color[v] {
					t.Fatalf("n=%d: edge %d-%d has one color", n, u, v)
				}
			}
		}
		for c := 1; c < k; c++ {
			if size[c] > size[c-1] || size[c] == 0 {
				t.Errorf("n=%d: class sizes %v not decreasing and positive", n, size)
			}
		}
		if n > 0 && (size[0] != alpha || k*alpha < n) {
			t.Errorf("n=%d: first class %d, alpha %d, %d colors", n, size[0], alpha, k)
		}
		if n == 0 && k != 0 {
			t.Errorf("empty graph: %d colors", k)
		}
	}
	// Larger graphs: still proper.
	for _, n := range []int{70, 130} {
		g := Random(n, 0.5, rng)
		color, k := ColorByIndependentSets(g)
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				if g.HasEdge(u, v) && color[u] == color[v] {
					t.Fatalf("n=%d: edge %d-%d has one color", n, u, v)
				}
			}
		}
		if k*IndependenceNumber(g) < n {
			t.Errorf("n=%d: %d colors is below n / alpha", n, k)
		}
	}
}

func TestRandomPanics(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 1))
	for _, c := range []struct {
		n int
		p float64
	}{{-1, 0.5}, {5, -0.1}, {5, 1.1}, {5, math.NaN()}} {
		func() {
			defer func() {
				if recover() == nil {
					t.Fatalf("Random(%d, %v): want a panic", c.n, c.p)
				}
			}()
			Random(c.n, c.p, rng)
		}()
	}
}
