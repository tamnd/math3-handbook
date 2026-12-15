package connectivity

import (
	"fmt"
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

// comp labels the components of g - x (x = -1 removes nothing); the label of x is -1.
func comp(g *graphs.Graph, x int) []int {
	n := g.N()
	label := make([]int, n)
	for v := range label {
		label[v] = -2
	}
	if x >= 0 {
		label[x] = -1
	}
	for s := 0; s < n; s++ {
		if label[s] != -2 {
			continue
		}
		label[s] = s
		stack := []int{s}
		for len(stack) > 0 {
			u := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for _, v := range g.Neighbors(u) {
				if label[v] == -2 {
					label[v] = s
					stack = append(stack, v)
				}
			}
		}
	}
	return label
}

func count(label []int) int {
	k := 0
	for v, l := range label {
		if l == v {
			k++
		}
	}
	return k
}

// sameBlock is the test by definition: two edges lie in one block exactly when no vertex x separates them, where an
// edge at x counts in the component of its other end.
func sameBlock(g *graphs.Graph, e, f [2]int) bool {
	side := func(label []int, e [2]int) int {
		if label[e[0]] >= 0 {
			return label[e[0]]
		}
		return label[e[1]]
	}
	for x := 0; x < g.N(); x++ {
		label := comp(g, x)
		if side(label, e) != side(label, f) {
			return false
		}
	}
	return true
}

func TestBlocks(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 1500; trial++ {
		n := 1 + r.Intn(10)
		g := random(r, n, 0.1+0.5*r.Float64())
		blocks, cuts := Blocks(g)
		base := count(comp(g, -1))
		isCut := map[int]bool{}
		for _, c := range cuts {
			isCut[c] = true
		}
		for x := 0; x < n; x++ {
			if want := count(comp(g, x)) > base; isCut[x] != want {
				t.Fatalf("%v: vertex %d cut %v, want %v", g, x, isCut[x], want)
			}
		}
		// each edge lies in exactly one block, and two edges share a block exactly when sameBlock says so
		where := map[[2]int]int{}
		for i, b := range blocks {
			in := map[int]bool{}
			for _, v := range b {
				in[v] = true
			}
			for _, e := range g.Edges() {
				if in[e[0]] && in[e[1]] {
					if _, ok := where[e]; ok {
						t.Fatalf("%v: edge %v in two blocks", g, e)
					}
					where[e] = i
				}
			}
		}
		edges := g.Edges()
		for _, e := range edges {
			if _, ok := where[e]; !ok {
				t.Fatalf("%v: edge %v in no block", g, e)
			}
			for _, f := range edges {
				if (where[e] == where[f]) != sameBlock(g, e, f) {
					t.Fatalf("%v: edges %v and %v, blocks %v", g, e, f, blocks)
				}
			}
		}
	}
}

func TestEars(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	tested := 0
	for trial := 0; tested < 500; trial++ {
		n := 3 + r.Intn(9)
		g := random(r, n, 0.3+0.5*r.Float64())
		if blocks, _ := Blocks(g); len(blocks) != 1 || len(blocks[0]) != n {
			continue // only the 2-connected graphs
		}
		tested++
		if err := check(g, Ears(g)); err != nil {
			t.Fatalf("%v: %v", g, err)
		}
	}
}

func TestPetersenEars(t *testing.T) {
	g := graphs.Petersen()
	ears := Ears(g)
	if err := check(g, ears); err != nil {
		t.Fatal(err)
	}
	if len(ears) != 6 {
		t.Fatalf("%d ears, want m - n + 1 = 6", len(ears))
	}
}

// check tests that ears is an ear decomposition of g.
func check(g *graphs.Graph, ears [][]int) error {
	if len(ears) == 0 {
		return fmt.Errorf("no ears")
	}
	c := ears[0]
	if c[0] != c[len(c)-1] || len(c) < 4 {
		return fmt.Errorf("first ear %v is not a cycle", c)
	}
	seen := map[int]bool{}
	used := map[[2]int]bool{}
	for i, ear := range ears {
		for j := 1; j < len(ear); j++ {
			e := [2]int{min(ear[j-1], ear[j]), max(ear[j-1], ear[j])}
			if !g.HasEdge(e[0], e[1]) || used[e] {
				return fmt.Errorf("ear %v: edge %v missing or used twice", ear, e)
			}
			used[e] = true
		}
		inner := ear[1 : len(ear)-1]
		if i > 0 {
			if !seen[ear[0]] || !seen[ear[len(ear)-1]] || ear[0] == ear[len(ear)-1] {
				return fmt.Errorf("ear %v: the ends are not two old vertices", ear)
			}
		} else {
			inner = ear[:len(ear)-1]
		}
		for _, v := range inner {
			if seen[v] {
				return fmt.Errorf("ear %v: inner vertex %d is old", ear, v)
			}
			seen[v] = true
		}
	}
	if len(used) != g.M() || len(seen) != g.N() || len(ears) != g.M()-g.N()+1 {
		return fmt.Errorf("the ears miss an edge or a vertex")
	}
	return nil
}

func ExampleBlocks() {
	g := graphs.New(12)
	for _, e := range [][2]int{{0, 1}, {1, 2}, {0, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 2}, {2, 4}, {4, 6},
		{6, 7}, {7, 8}, {8, 9}, {9, 6}, {4, 10}, {10, 11}, {11, 4}} {
		_ = g.AddEdge(e[0], e[1])
	}
	blocks, cuts := Blocks(g)
	fmt.Println(blocks)
	fmt.Println(cuts)
	// Output:
	// [[0 1 2] [2 3 4 5] [4 6] [4 10 11] [6 7 8 9]]
	// [2 4 6]
}
