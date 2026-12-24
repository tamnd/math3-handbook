package containers

import (
	"flag"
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

var slow = flag.Bool("slow", false, "test the data of the figure for all p, which takes some minutes")

// The data of the figure d7-hcon-random-turan: 200 random graphs on 12 vertices for each p, and the complete graph.
func TestRandomPart(t *testing.T) {
	want := [10][2]int{{1275, 1236}, {2588, 2358}, {3925, 3293}, {5237, 4091}, {6687, 4876}, {7894, 5479}, {9144, 6073},
		{10522, 6652}, {11867, 7098}, {66, 36}}
	for i, w := range want {
		reps := 200
		if i == 9 {
			reps = 1
		}
		if i > 1 && !*slow {
			break
		}
		rnd := rand.New(rand.NewPCG(2026, uint64(i+1)))
		p := float64(i+1) / 10
		edges, kept := 0, 0
		for range reps {
			g := RandomGraph(12, p, rnd)
			m := g.Size()
			edges += m
			kept += m - g.TriangleCover()
		}
		if got := [2]int{edges, kept}; got != w {
			t.Error(p, got, w)
		}
	}
}
