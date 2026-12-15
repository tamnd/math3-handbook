package euler

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// check reports whether t walks along each edge of the multigraph exactly once.
func check(t []int, edges [][2]int) bool {
	if len(t) != len(edges)+1 {
		return false
	}
	count := map[[2]int]int{}
	for _, e := range edges {
		count[[2]int{min(e[0], e[1]), max(e[0], e[1])}]++
	}
	for i := 1; i < len(t); i++ {
		k := [2]int{min(t[i-1], t[i]), max(t[i-1], t[i])}
		if count[k] == 0 {
			return false
		}
		count[k]--
	}
	return true
}

func TestKonigsberg(t *testing.T) {
	// A = 0 the island, B = 1 and C = 2 the banks, D = 3 the land between the branches
	edges := [][2]int{{0, 1}, {0, 1}, {0, 2}, {0, 2}, {0, 3}, {1, 3}, {2, 3}}
	if Trail(4, edges) != nil {
		t.Fatal("Königsberg has no Eulerian trail")
	}
	// With one bridge less, between B and D, two odd vertices are left.
	tr := Trail(4, edges[:5:5])
	if tr == nil || !check(tr, edges[:5]) {
		t.Fatalf("trail %v", tr)
	}
	tr = Trail(4, append(edges[:5:5], [2]int{2, 3}))
	if tr == nil || !check(tr, append(edges[:5:5], [2]int{2, 3})) {
		t.Fatalf("trail %v", tr)
	}
}

func TestComplete(t *testing.T) {
	for n := 2; n <= 9; n++ {
		g := graphs.Complete(n)
		c := Circuit(n, g.Edges())
		if (c != nil) != (n%2 == 1) {
			t.Fatalf("K_%d: circuit %v", n, c)
		}
		if c != nil && !check(c, g.Edges()) {
			t.Fatalf("K_%d: bad circuit %v", n, c)
		}
	}
	if Trail(4, [][2]int{{0, 1}, {2, 3}}) != nil {
		t.Fatal("two components")
	}
}

func TestRandomEven(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 500; trial++ {
		n := 2 + r.Intn(8)
		var edges [][2]int
		// a union of closed walks through vertex 0 has even degrees and one component with edges
		for k := 1 + r.Intn(4); k > 0; k-- {
			u := 0
			for l := 1 + r.Intn(6); l > 0; l-- {
				v := r.Intn(n)
				if v == u {
					continue
				}
				edges = append(edges, [2]int{u, v})
				u = v
			}
			if u != 0 {
				edges = append(edges, [2]int{u, 0})
			}
		}
		c := Circuit(n, edges)
		if len(edges) > 0 && (c == nil || !check(c, edges) || c[0] != c[len(c)-1]) {
			t.Fatalf("edges %v: circuit %v", edges, c)
		}
		if len(edges) > 0 {
			extra := append(edges[:len(edges):len(edges)], [2]int{0, 1})
			tr := Trail(n, extra)
			if tr == nil || !check(tr, extra) {
				t.Fatalf("edges %v: trail %v", extra, tr)
			}
		}
	}
}
