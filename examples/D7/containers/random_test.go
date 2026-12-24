package containers

import (
	"math/rand/v2"
	"testing"
)

func TestTriangleCover(t *testing.T) {
	for n := 3; n <= 8; n++ { // Mantel: the complete graph keeps n^2/4 edges, rounded down
		if got, want := Complete(n).TriangleCover(), n*(n-1)/2-n*n/4; got != want {
			t.Error(n, got, want)
		}
	}
	graphs(5, func(g Graph) {
		best := 10
		graphs(5, func(f Graph) {
			for v := range f {
				if f[v]&^g[v] != 0 {
					return
				}
			}
			if f.TriangleFree() {
				best = min(best, g.Size()-f.Size())
			}
		})
		if got := g.TriangleCover(); got != best {
			t.Fatal(g, got, best)
		}
	})
}

// The data of the figure d7-hcon-random-turan: 200 random graphs on 12 vertices for each p.
func TestRandomPart(t *testing.T) {
	if testing.Short() {
		t.Skip()
	}
	const n = 12
	for i := 1; i <= 10; i++ {
		rnd := rand.New(rand.NewPCG(2026, uint64(i)))
		p := float64(i) / 10
		edges, kept := 0, 0
		reps := 200
		if i == 10 {
			reps = 1
		}
		for range reps {
			g := RandomGraph(n, p, rnd)
			m := g.Size()
			edges += m
			kept += m - g.TriangleCover()
		}
		t.Logf("p = %.1f edges %d kept %d part %.4f", p, edges, kept, float64(kept)/float64(edges))
	}
}
