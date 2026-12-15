package flow

import (
	"math/bits"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

func random(r *rand.Rand, n int, p float64) *graphs.Graph {
	g := graphs.New(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if r.Float64() < p {
				_ = g.AddEdge(u, v)
			}
		}
	}
	return g
}

// connectedWithout tells whether the vertices outside the set gone (a bit mask) are connected in g, and whether s
// and t are in one component.
func connectedWithout(g *graphs.Graph, gone uint, s, t int) (all, st bool) {
	n := g.N()
	start := -1
	for v := 0; v < n; v++ {
		if gone&(1<<v) == 0 {
			start = v
			break
		}
	}
	reach := func(a int) uint {
		seen := uint(1) << a
		stack := []int{a}
		for len(stack) > 0 {
			u := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for _, v := range g.Neighbors(u) {
				if gone&(1<<v) == 0 && seen&(1<<v) == 0 {
					seen |= 1 << v
					stack = append(stack, v)
				}
			}
		}
		return seen
	}
	left := (uint(1)<<n - 1) &^ gone
	all = start == -1 || reach(start) == left
	if s >= 0 {
		st = reach(s)&(1<<t) != 0
	}
	return all, st
}

// bruteKappa is the definition: the least size of a set S with G - S disconnected, or n-1 if no set works.
func bruteKappa(g *graphs.Graph) int {
	n := g.N()
	best := max(n-1, 0)
	for S := uint(0); S < 1<<n; S++ {
		k := bits.OnesCount(S)
		if k < best && n-k >= 2 {
			if all, _ := connectedWithout(g, S, -1, -1); !all {
				best = k
			}
		}
	}
	return best
}

// bruteLocal is the least size of a set of vertices other than s and t that separates s from t.
func bruteLocal(g *graphs.Graph, s, t int) int {
	n := g.N()
	best := n
	for S := uint(0); S < 1<<n; S++ {
		if S&(1<<s|1<<t) != 0 || bits.OnesCount(S) >= best {
			continue
		}
		if _, st := connectedWithout(g, S, s, t); !st {
			best = bits.OnesCount(S)
		}
	}
	return best
}

// bruteEdgeKappa is the least number of edges that leave a set X with 0 in X and X not all of V.
func bruteEdgeKappa(g *graphs.Graph) int {
	n := g.N()
	if n < 2 {
		return 0
	}
	best := g.M()
	for X := uint(1); X < 1<<n-1; X += 2 {
		k := 0
		for _, e := range g.Edges() {
			if (X>>e[0])&1 != (X>>e[1])&1 {
				k++
			}
		}
		best = min(best, k)
	}
	return best
}

func TestMengerLocal(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 400; trial++ {
		n := 2 + r.Intn(8)
		g := random(r, n, 0.2+0.6*r.Float64())
		for s := 0; s < n; s++ {
			for u := s + 1; u < n; u++ {
				if g.HasEdge(s, u) {
					continue
				}
				k, paths := Local(g, s, u)
				if want := bruteLocal(g, s, u); k != want {
					t.Fatalf("%v: %d paths from %d to %d, but the least separating set has %d vertices", g, k, s, u, want)
				}
				if len(paths) != k {
					t.Fatalf("%v: %d paths listed, %d counted", g, len(paths), k)
				}
				inner := map[int]bool{}
				for _, p := range paths {
					if p[0] != s || p[len(p)-1] != u {
						t.Fatalf("path %v does not join %d and %d", p, s, u)
					}
					for i := 1; i < len(p); i++ {
						if !g.HasEdge(p[i-1], p[i]) {
							t.Fatalf("path %v uses a non-edge", p)
						}
					}
					for _, x := range p[1 : len(p)-1] {
						if inner[x] {
							t.Fatalf("paths %v meet at %d", paths, x)
						}
						inner[x] = true
					}
				}
			}
		}
	}
}

func TestKappa(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 600; trial++ {
		n := 1 + r.Intn(9)
		g := random(r, n, r.Float64())
		k, kk := Kappa(g), EdgeKappa(g)
		if want := bruteKappa(g); k != want {
			t.Fatalf("%v: Kappa %d, definition %d", g, k, want)
		}
		if want := bruteEdgeKappa(g); kk != want {
			t.Fatalf("%v: EdgeKappa %d, definition %d", g, kk, want)
		}
		delta := n - 1
		for v := 0; v < n; v++ {
			delta = min(delta, g.Degree(v))
		}
		if n >= 2 && !(k <= kk && kk <= delta) { // thm:kcon-whitney-inequality
			t.Fatalf("%v: kappa %d, kappa' %d, delta %d", g, k, kk, delta)
		}
	}
}

func TestSpecial(t *testing.T) {
	cases := []struct {
		name  string
		g     *graphs.Graph
		k, kk int
	}{
		{"K6", graphs.Complete(6), 5, 5},
		{"K3,5", graphs.CompleteBipartite(3, 5), 3, 3},
		{"C7", graphs.Cycle(7), 2, 2},
		{"Q4", graphs.Hypercube(4), 4, 4},
		{"Petersen", graphs.Petersen(), 3, 3},
		{"P5", graphs.Path(5), 1, 1},
	}
	for _, c := range cases {
		if k, kk := Kappa(c.g), EdgeKappa(c.g); k != c.k || kk != c.kk {
			t.Errorf("%s: kappa %d and kappa' %d, want %d and %d", c.name, k, kk, c.k, c.kk)
		}
	}
}

func TestDegrees(t *testing.T) {
	d := New(3)
	d.AddArc(0, 1, 1)
	d.AddArc(0, 2, 1)
	d.AddArc(2, 1, 1)
	if d.OutDegree(0) != 2 || d.InDegree(1) != 2 || d.InDegree(0) != 0 || d.OutDegree(2) != 1 {
		t.Fatal("wrong degrees")
	}
}
