package extremal

import (
	"math"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

func TestTuran(t *testing.T) {
	for n := 1; n <= 12; n++ {
		for r := 1; r <= 6; r++ {
			g := Turan(n, r)
			if g.M() != TuranEdges(n, r) {
				t.Fatalf("T_%d(%d) has %d edges, want %d", r, n, g.M(), TuranEdges(n, r))
			}
			if HasClique(g, r+1) {
				t.Fatalf("T_%d(%d) has a clique on %d vertices", r, n, r+1)
			}
			if float64(g.M()) > (1-1/float64(r))*float64(n*n)/2+1e-9 {
				t.Fatalf("t_%d(%d) is above (1 - 1/r) n^2/2", r, n)
			}
		}
	}
	if TuranEdges(10, 2) != 25 || TuranEdges(10, 3) != 33 || TuranEdges(10, 4) != 37 {
		t.Fatal("wrong t_r(10)")
	}
}

// cliqueFree returns a random graph on n vertices with no K_{r+1}, to which no edge can be added.
func cliqueFree(n, r int, rng *rand.Rand) *graphs.Graph {
	var pairs [][2]int
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			pairs = append(pairs, [2]int{u, v})
		}
	}
	rng.Shuffle(len(pairs), func(i, j int) { pairs[i], pairs[j] = pairs[j], pairs[i] })
	g := graphs.New(n)
	for _, e := range pairs {
		h := graphs.New(n)
		for _, f := range g.Edges() {
			_ = h.AddEdge(f[0], f[1])
		}
		_ = h.AddEdge(e[0], e[1])
		if !HasClique(h, r+1) {
			g = h
		}
	}
	return g
}

func TestSymmetrize(t *testing.T) {
	rng := rand.New(rand.NewSource(8))
	for trial := 0; trial < 300; trial++ {
		n, r := 2+rng.Intn(10), 2+rng.Intn(3)
		g := cliqueFree(n, r, rng)
		if trial%2 == 1 { // also start from a graph that is not maximal
			h := graphs.New(n)
			for _, e := range g.Edges() {
				if rng.Intn(3) > 0 {
					_ = h.AddEdge(e[0], e[1])
				}
			}
			g = h
		}
		out, part, steps := Symmetrize(g, r)
		if steps[0] != g.M() || out.M() != steps[len(steps)-1] {
			t.Fatalf("edge counts %v do not match", steps)
		}
		for i := 1; i < len(steps); i++ {
			if steps[i] <= steps[i-1] {
				t.Fatalf("a step did not add an edge: %v", steps)
			}
		}
		if out.M() != TuranEdges(n, r) || out.M() < g.M() {
			t.Fatalf("n=%d r=%d: %d edges at the end, %d at the start", n, r, out.M(), g.M())
		}
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				if out.HasEdge(u, v) != (part[u] != part[v]) {
					t.Fatal("the result is not complete multipartite")
				}
			}
		}
	}
}

func TestCaroWei(t *testing.T) {
	rng := rand.New(rand.NewSource(15))
	for trial := 0; trial < 200; trial++ {
		n := 1 + rng.Intn(7)
		g := graphs.New(n)
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				if rng.Intn(2) == 0 {
					_ = g.AddEdge(u, v)
				}
			}
		}
		// The mean of |S| over all n! orders is the bound, and every S is independent.
		total, count, best := 0, 0, 0
		perm(n, func(order []int) {
			s := CaroWei(g, order)
			for i := range s {
				for j := i + 1; j < len(s); j++ {
					if g.HasEdge(s[i], s[j]) {
						t.Fatal("CaroWei returned two adjacent vertices")
					}
				}
			}
			total += len(s)
			count++
			best = max(best, len(s))
		})
		mean := float64(total) / float64(count)
		if math.Abs(mean-CaroWeiBound(g)) > 1e-9 || float64(best) < mean {
			t.Fatalf("mean %v, bound %v, best %d", mean, CaroWeiBound(g), best)
		}
	}
	if b := CaroWeiBound(graphs.Path(8)); math.Abs(b-3) > 1e-9 {
		t.Fatalf("Caro-Wei bound of P_8 is %v, want 3", b)
	}
}

// perm calls f on every order of 0, ..., n-1.
func perm(n int, f func([]int)) {
	a := make([]int, n)
	for i := range a {
		a[i] = i
	}
	var rec func(k int)
	rec = func(k int) {
		if k == n {
			f(a)
			return
		}
		for i := k; i < n; i++ {
			a[k], a[i] = a[i], a[k]
			rec(k + 1)
			a[k], a[i] = a[i], a[k]
		}
	}
	rec(0)
}

func TestPolarity(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7, 11, 13} {
		g := Polarity(p)
		n := g.N()
		if n != p*p+p+1 || g.M() != p*(p+1)*(p+1)/2 {
			t.Fatalf("p=%d: %d vertices and %d edges", p, n, g.M())
		}
		absolute := 0
		for v := 0; v < n; v++ {
			switch g.Degree(v) {
			case p:
				absolute++
			case p + 1:
			default:
				t.Fatalf("p=%d: a vertex of degree %d", p, g.Degree(v))
			}
		}
		if absolute != p+1 {
			t.Fatalf("p=%d: %d vertices of degree p", p, absolute)
		}
		// No two vertices have two common neighbours, so the graph has no 4-cycle.
		m := g.Matrix()
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				common := 0
				for w := 0; w < n; w++ {
					common += m[u][w] * m[v][w]
				}
				if common > 1 {
					t.Fatalf("p=%d: vertices %d and %d have %d common neighbours", p, u, v, common)
				}
			}
		}
	}
}
