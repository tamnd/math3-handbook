package srg

import (
	"math"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
	"github.com/tamnd/math3-handbook/examples/D3/coloring"
	"github.com/tamnd/math3-handbook/examples/D3/spectral"
)

func mustSRG(t *testing.T, name string, g *graphs.Graph, want Params) {
	t.Helper()
	p, ok := Parameters(g)
	if !ok || p != want {
		t.Fatalf("%s: got %v %v, want %v", name, p, ok, want)
	}
	// prop:srg-complement
	q, ok := Parameters(g.Complement())
	n, k, a, c := want.N, want.K, want.A, want.C
	if !ok || q != (Params{n, n - k - 1, n - 2 - 2*k + c, n - 2*k + a}) {
		t.Fatalf("%s: complement %v %v", name, q, ok)
	}
	// thm:srg-parameter-relation
	if k*(k-a-1) != (n-k-1)*c {
		t.Fatalf("%s: relation fails", name)
	}
	if ok, why := Feasible(want); !ok {
		t.Fatalf("%s: %v not feasible (%s)", name, want, why)
	}
}

// spectrum returns the distinct eigenvalues of g, rounded to 6 places, with their multiplicities.
func spectrum(g *graphs.Graph) map[float64]int {
	out := map[float64]int{}
	for _, x := range spectral.Eigenvalues(spectral.Adjacency(g)) {
		out[math.Round(x*1e6)/1e6+0]++
	}
	return out
}

func TestExamples(t *testing.T) {
	mustSRG(t, "C5", graphs.Cycle(5), Params{5, 2, 0, 1})
	mustSRG(t, "Petersen", graphs.Petersen(), Params{10, 3, 0, 1})
	mustSRG(t, "Clebsch", Clebsch(), Params{16, 5, 0, 2})
	for m := 3; m <= 7; m++ {
		mustSRG(t, "rook", Rook(m), Params{m * m, 2 * (m - 1), m - 2, 2})
	}
	for m := 5; m <= 10; m++ {
		mustSRG(t, "triangular", Triangular(m), Params{m * (m - 1) / 2, 2 * (m - 2), m - 2, 4})
	}
	if _, ok := Parameters(graphs.Path(4)); ok {
		t.Fatal("P4 is not strongly regular")
	}
	if _, ok := Parameters(graphs.Hypercube(3)); ok {
		t.Fatal("Q3 is not strongly regular")
	}
}

// TestEigen checks thm:srg-multiplicities against the eigenvalues that the Jacobi method finds.
func TestEigen(t *testing.T) {
	for _, g := range []*graphs.Graph{graphs.Petersen(), Clebsch(), Rook(4), Triangular(6), Paley(13), HoffmanSingleton()} {
		p, _ := Parameters(g)
		r, s, f, gg := Eigen(p)
		want := map[float64]int{float64(p.K): 1}
		want[math.Round(r*1e6)/1e6+0] += int(math.Round(f))
		want[math.Round(s*1e6)/1e6+0] += int(math.Round(gg))
		got := spectrum(g)
		if len(got) != 3 {
			t.Fatalf("%v: %v", p, got)
		}
		for x, m := range want {
			if got[x] != m {
				t.Fatalf("%v: got %v, want %v", p, got, want)
			}
		}
	}
}

func TestFeasible(t *testing.T) {
	list := FeasibleUpTo(50)
	t.Logf("%d feasible parameter sets with n <= 50", len(list))
	for _, p := range []Params{{5, 2, 0, 1}, {9, 4, 1, 2}, {10, 3, 0, 1}, {13, 6, 2, 3}, {16, 5, 0, 2}, {50, 7, 0, 1}} {
		if !slices.Contains(list, p) {
			t.Fatalf("%v missing", p)
		}
	}
	for p, why := range map[Params]string{{17, 4, 0, 1}: "integrality", {28, 9, 0, 4}: "krein", {11, 4, 1, 2}: "relation"} {
		if ok, w := Feasible(p); ok || w != why {
			t.Fatalf("%v: %v %q, want %q", p, ok, w, why)
		}
	}
	// thm:srg-hoffman-singleton: (k^2 + 1, k, 0, 1) is feasible only for k = 2, 3, 7, 57.
	var ks []int
	for k := 2; k <= 200; k++ {
		if ok, _ := Feasible(Params{k*k + 1, k, 0, 1}); ok {
			ks = append(ks, k)
		}
	}
	if !slices.Equal(ks, []int{2, 3, 7, 57}) {
		t.Fatalf("Moore degrees %v", ks)
	}
}

func TestPaley(t *testing.T) {
	for p := 5; p <= 101; p += 4 {
		prime := true
		for d := 2; d*d <= p; d++ {
			if p%d == 0 {
				prime = false
			}
		}
		if !prime {
			continue
		}
		sq := Squares(p)
		count := 0
		for _, s := range sq {
			if s {
				count++
			}
		}
		if count != (p-1)/2 || !sq[p-1] { // prop:srg-squares-mod-p
			t.Fatalf("p = %d: %d squares, -1 square %v", p, count, sq[p-1])
		}
		g := Paley(p)
		mustSRG(t, "Paley", g, Params{p, (p - 1) / 2, (p - 5) / 4, (p - 1) / 4})
		// prop:srg-paley-self-complementary: x -> tx with t not a square maps g onto its complement.
		tt := 2
		for sq[tt] {
			tt++
		}
		h := g.Complement()
		for u := 0; u < p; u++ {
			for v := u + 1; v < p; v++ {
				if g.HasEdge(u, v) != h.HasEdge(tt*u%p, tt*v%p) {
					t.Fatalf("p = %d: x -> %dx is not an isomorphism to the complement", p, tt)
				}
			}
		}
	}
}

func TestMoore(t *testing.T) {
	for _, g := range []*graphs.Graph{graphs.Cycle(5), graphs.Petersen(), HoffmanSingleton()} {
		n, k := g.N(), g.Degree(0)
		if n != k*k+1 || Diameter(g) != 2 || coloring.Girth(g) != 5 {
			t.Fatalf("n = %d: diameter %d, girth %d", n, Diameter(g), coloring.Girth(g))
		}
		mustSRG(t, "Moore", g, Params{k*k + 1, k, 0, 1})
	}
	sp := spectrum(HoffmanSingleton())
	if len(sp) != 3 || sp[7] != 1 || sp[2] != 28 || sp[-3] != 21 {
		t.Fatalf("Hoffman-Singleton spectrum %v", sp)
	}
}

// TestFriendship checks thm:srg-friendship on all graphs with at most 7 vertices: every graph with the friendship
// property has a vertex adjacent to all the others, and it is a windmill.
func TestFriendship(t *testing.T) {
	for k := 1; k <= 6; k++ {
		if !Friendship(Windmill(k)) {
			t.Fatalf("windmill %d", k)
		}
	}
	found := 0
	for n := 1; n <= 7; n++ {
		var pairs [][2]int
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				pairs = append(pairs, [2]int{u, v})
			}
		}
		for mask := 0; mask < 1<<len(pairs); mask++ {
			g := graphs.New(n)
			for i, e := range pairs {
				if mask&(1<<i) != 0 {
					_ = g.AddEdge(e[0], e[1])
				}
			}
			if !Friendship(g) {
				continue
			}
			found++
			if g.M() != 3*(n-1)/2 || !slices.Contains(g.Degrees(), n-1) {
				t.Fatalf("n = %d: a friendship graph that is not a windmill: %v", n, g.Edges())
			}
		}
	}
	t.Logf("%d labelled friendship graphs with at most 7 vertices", found)
}
