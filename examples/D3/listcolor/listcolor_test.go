package listcolor

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

func fromEdges(n int, edges [][2]int) *graphs.Graph {
	g := graphs.New(n)
	for _, e := range edges {
		if err := g.AddEdge(e[0], e[1]); err != nil {
			panic(err)
		}
	}
	return g
}

// proper reports whether c is a coloring of g from the lists L.
func proper(g *graphs.Graph, L [][]int, c []int) bool {
	for v := 0; v < g.N(); v++ {
		if !contains(L[v], c[v]) {
			return false
		}
		for _, w := range g.Neighbors(v) {
			if c[w] == c[v] {
				return false
			}
		}
	}
	return true
}

func TestSmallGraphs(t *testing.T) {
	k33 := graphs.CompleteBipartite(3, 3)
	if BadLists(k33, 2, 3) == nil {
		t.Error("K_{3,3} should not be 2-choosable")
	}
	k24 := graphs.CompleteBipartite(2, 4)
	if BadLists(k24, 2, 4) == nil {
		t.Error("K_{2,4} should not be 2-choosable")
	}
	if !Choosable(k24, 3, 5) {
		t.Error("K_{2,4} should have a coloring from all 3-lists in {1..5}")
	}
	for _, g := range []*graphs.Graph{graphs.Cycle(4), graphs.Cycle(6), graphs.CompleteBipartite(2, 3)} {
		if !Choosable(g, 2, 5) {
			t.Errorf("%v should be 2-choosable", g)
		}
	}
	// θ(2,2,4): x and y joined by paths of lengths 2, 2 and 4.
	theta := fromEdges(7, [][2]int{{0, 2}, {2, 1}, {0, 3}, {3, 1}, {0, 4}, {4, 5}, {5, 6}, {6, 1}})
	if !Choosable(theta, 2, 4) {
		t.Error("θ(2,2,4) should be 2-choosable")
	}
	if Choosable(graphs.Cycle(5), 2, 4) {
		t.Error("C_5 should not be 2-choosable")
	}
}

// TestGadget checks Gutner's gadget: with u = a and v = b it has no coloring from its lists.
func TestGadget(t *testing.T) {
	const u, v, w, x1, x2, x3, y1, y2, y3 = 0, 1, 2, 3, 4, 5, 6, 7, 8
	const a, b = 11, 12
	g := fromEdges(9, [][2]int{
		{x1, x2}, {x2, x3}, {x1, x3}, {y1, y2}, {y2, y3}, {y1, y3},
		{w, x1}, {w, x3}, {w, y1}, {w, y3}, {w, u}, {w, v},
		{u, x1}, {u, x2}, {u, y1}, {u, y2}, {v, x2}, {v, x3}, {v, y2}, {v, y3},
	})
	L := [][]int{{a}, {b}, {a, b, 1, 2}, {a, 1, 3, 4}, {a, b, 3, 4}, {b, 1, 3, 4}, {a, 2, 5, 6}, {a, b, 5, 6}, {b, 2, 5, 6}}
	if ListColor(g, L) != nil {
		t.Error("the gadget should have no coloring when u = a and v = b")
	}
	L[0], L[1] = []int{b}, []int{a}
	if c := ListColor(g, L); c == nil || !proper(g, L, c) {
		t.Error("the gadget should have a coloring when u = b and v = a")
	}
}

// triangulation returns a random triangulation of the sphere on n vertices as a list of faces, each in
// counterclockwise order.
func triangulation(n int, rng *rand.Rand) [][3]int {
	faces := [][3]int{{0, 1, 2}, {0, 2, 1}}
	for v := 3; v < n; v++ { // put v into a face
		i := rng.Intn(len(faces))
		f := faces[i]
		faces[i] = [3]int{f[0], f[1], v}
		faces = append(faces, [3]int{f[1], f[2], v}, [3]int{f[2], f[0], v})
	}
	for range 4 * n { // flip edges at random
		adj := map[[2]int]bool{}
		where := map[[2]int]int{}
		for i, f := range faces {
			for j := 0; j < 3; j++ {
				a, b := f[j], f[(j+1)%3]
				adj[[2]int{a, b}] = true
				where[[2]int{a, b}] = i
			}
		}
		i := rng.Intn(len(faces))
		j := rng.Intn(3)
		f := faces[i]
		a, b, c := f[j], f[(j+1)%3], f[(j+2)%3]
		k := where[[2]int{b, a}]
		h := faces[k]
		d := h[0] + h[1] + h[2] - a - b
		if c == d || adj[[2]int{c, d}] || n <= 4 {
			continue
		}
		faces[i], faces[k] = [3]int{a, d, c}, [3]int{d, b, c}
	}
	return faces
}

// rotation returns the neighbours of each vertex in counterclockwise order.
func rotation(n int, faces [][3]int) [][]int {
	next := make([]map[int]int, n)
	for v := range next {
		next[v] = map[int]int{}
	}
	for _, f := range faces {
		for j := 0; j < 3; j++ {
			next[f[j]][f[(j+1)%3]] = f[(j+2)%3]
		}
	}
	rot := make([][]int, n)
	for v := range rot {
		var start int
		for w := range next[v] {
			start = w
			break
		}
		for w := start; ; {
			rot[v] = append(rot[v], w)
			if w = next[v][w]; w == start {
				break
			}
		}
	}
	return rot
}

// subset returns a random subset of {1, ..., p} of the given size.
func subset(size, p int, rng *rand.Rand) []int {
	s := rng.Perm(p)[:size]
	for i := range s {
		s[i]++
	}
	return s
}

// TestThomassen builds random near-triangulations by deleting outer vertices without chords from triangulations,
// and colors them from random lists.
func TestThomassen(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for trial := 0; trial < 300; trial++ {
		n := 4 + rng.Intn(40)
		faces := triangulation(n, rng)
		rot := rotation(n, faces)
		alive := make([]bool, n)
		for v := range alive {
			alive[v] = true
		}
		f := faces[rng.Intn(len(faces))]
		outer := []int{f[0], f[1], f[2]}
		for range rng.Intn(n) { // delete outer vertices without chords
			i := rng.Intn(len(outer))
			v := outer[i]
			prev, next := outer[(i+len(outer)-1)%len(outer)], outer[(i+1)%len(outer)]
			on := map[int]bool{}
			for _, x := range outer {
				on[x] = true
			}
			chord, count := false, 0
			for _, w := range rot[v] {
				if alive[w] {
					count++
					chord = chord || (on[w] && w != prev && w != next)
				}
			}
			if chord || count < 3 {
				continue
			}
			var ring []int
			at := 0
			for j, w := range rot[v] {
				if w == prev {
					at = j
				}
			}
			for j := range rot[v] {
				if w := rot[v][(at+j)%len(rot[v])]; alive[w] {
					ring = append(ring, w)
				}
			}
			if ring[1] == next {
				ring = append([]int{prev}, reverse(ring[1:])...)
			}
			alive[v] = false
			var o []int
			for j := 0; j < len(outer); j++ {
				if outer[j] == v {
					o = append(o, ring[1:len(ring)-1]...)
				} else {
					o = append(o, outer[j])
				}
			}
			outer = o
		}
		// the near-triangulation on the vertices that are left
		id := map[int]int{}
		var vs []int
		for v := 0; v < n; v++ {
			if alive[v] {
				id[v] = len(vs)
				vs = append(vs, v)
			}
		}
		g := graphs.New(len(vs))
		r := make([][]int, len(vs))
		for _, v := range vs {
			for _, w := range rot[v] {
				if alive[w] {
					r[id[v]] = append(r[id[v]], id[w])
					if v < w {
						if err := g.AddEdge(id[v], id[w]); err != nil {
							t.Fatal(err)
						}
					}
				}
			}
		}
		s := rng.Intn(len(outer)) // start the outer cycle at a random place
		o := make([]int, len(outer))
		for j := range outer {
			o[j] = id[outer[(s+j)%len(outer)]]
		}
		L := make([][]int, len(vs))
		onOuter := map[int]bool{}
		for _, v := range o {
			onOuter[v] = true
		}
		for v := range L {
			if onOuter[v] {
				L[v] = subset(3, 6, rng)
			} else {
				L[v] = subset(5, 8, rng)
			}
		}
		L[o[0]] = []int{1}
		L[o[1]] = []int{2}
		c := Thomassen(g, r, o, L)
		if !proper(g, L, c) {
			t.Fatalf("trial %d: no coloring from the lists: %v", trial, c)
		}
	}
}

func TestGalvin(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for trial := 0; trial < 200; trial++ {
		a, b := 1+rng.Intn(7), 1+rng.Intn(7)
		g := graphs.New(a + b)
		left := make([]bool, a+b)
		for x := 0; x < a; x++ {
			left[x] = true
			for y := a; y < a+b; y++ {
				if rng.Intn(3) > 0 || trial%10 == 0 {
					if err := g.AddEdge(x, y); err != nil {
						t.Fatal(err)
					}
				}
			}
		}
		k := 0
		for v := 0; v < g.N(); v++ {
			k = max(k, g.Degree(v))
		}
		edges := g.Edges()
		L := make([][]int, len(edges))
		for i := range L {
			L[i] = subset(k, k+3, rng)
		}
		col := Galvin(g, left, L)
		for i, e := range edges {
			if !contains(L[i], col[i]) {
				t.Fatalf("trial %d: edge %v has color %d outside its list", trial, e, col[i])
			}
			for j, f := range edges {
				if j != i && col[j] == col[i] && (e[0] == f[0] || e[0] == f[1] || e[1] == f[0] || e[1] == f[1]) {
					t.Fatalf("trial %d: edges %v and %v share a color", trial, e, f)
				}
			}
		}
	}
}
