package planarity

import (
	"math/big"
	"math/rand"
	"slices"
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

// k7Torus is the rotation system of K7 on the torus: around i the neighbours i+1, i+5, i+4, i+6, i+2, i+3,
// the counterclockwise order of fig:kur-torus.
func k7Torus() Rotation {
	r := make(Rotation, 7)
	for i := range r {
		for _, d := range []int{1, 5, 4, 6, 2, 3} {
			r[i] = append(r[i], (i+d)%7)
		}
	}
	return r
}

// check tests the answer of Embed and Kuratowski on g: a rotation system of genus 0 that uses the edges of g, or a
// subgraph of g that is a subdivision of K5 or K3,3. It returns whether g is planar.
func check(t *testing.T, g *graphs.Graph) bool {
	t.Helper()
	r, ok := Embed(g)
	if ok {
		for v := 0; v < g.N(); v++ {
			a, b := slices.Clone(r[v]), slices.Clone(g.Neighbors(v))
			slices.Sort(a)
			slices.Sort(b)
			if !slices.Equal(a, b) {
				t.Fatalf("rotation at %d is %v, neighbours %v", v, r[v], g.Neighbors(v))
			}
		}
		if Genus(r) != 0 {
			t.Fatalf("genus %d for %v", Genus(r), g.Edges())
		}
		if Kuratowski(g) != nil {
			t.Fatal("certificate for a planar graph")
		}
		return true
	}
	k := Kuratowski(g)
	if Kind(k) == "" {
		t.Fatalf("no certificate for %v: %v", g.Edges(), k)
	}
	for _, e := range k {
		if !g.HasEdge(e[0], e[1]) {
			t.Fatal("certificate is not a subgraph")
		}
	}
	return false
}

func TestFacesAndGenus(t *testing.T) {
	k4 := Rotation{{1, 2, 3}, {0, 3, 2}, {0, 1, 3}, {0, 2, 1}}
	if f := Faces(k4); len(f) != 4 || Genus(k4) != 0 {
		t.Fatalf("K4: %d faces", len(f))
	}
	k4b := Rotation{{1, 2, 3}, {0, 2, 3}, {0, 1, 3}, {0, 1, 2}}
	if f := Faces(k4b); len(f) != 2 || Genus(k4b) != 1 {
		t.Fatalf("K4 with all lists increasing: %d faces", len(f))
	}
	r := k7Torus()
	f := Faces(r)
	if len(f) != 14 || Genus(r) != 1 {
		t.Fatalf("K7: %d faces", len(f))
	}
	for _, face := range f {
		if len(face) != 3 {
			t.Fatal("K7: a face that is not a triangle")
		}
	}
}

// minGenus tries all rotation systems of g.
func minGenus(g *graphs.Graph) int {
	n := g.N()
	r := make(Rotation, n)
	best := 1 << 30
	var rec func(v int)
	rec = func(v int) {
		if v == n {
			best = min(best, Genus(r))
			return
		}
		nb := g.Neighbors(v)
		rest := slices.Clone(nb[1:])
		var perm func(k int)
		perm = func(k int) {
			if k == len(rest) {
				r[v] = append([]int{nb[0]}, rest...)
				rec(v + 1)
				return
			}
			for i := k; i < len(rest); i++ {
				rest[k], rest[i] = rest[i], rest[k]
				perm(k + 1)
				rest[k], rest[i] = rest[i], rest[k]
			}
		}
		perm(0)
	}
	rec(0)
	return best
}

func TestSmallGenus(t *testing.T) {
	for name, g := range map[string]*graphs.Graph{"K5": graphs.Complete(5), "K3,3": graphs.CompleteBipartite(3, 3),
		"Petersen": graphs.Petersen()} {
		if got := minGenus(g); got != 1 {
			t.Fatalf("%s: genus %d", name, got)
		}
	}
	if got := minGenus(graphs.Complete(4)); got != 0 {
		t.Fatalf("K4: genus %d", got)
	}
}

func TestHeawood(t *testing.T) {
	want := []int{4, 7, 8, 9, 10, 11, 12, 12, 13, 13, 14}
	for g, h := range want {
		if Heawood(g) != h {
			t.Fatalf("H(%d) = %d, want %d", g, Heawood(g), h)
		}
		// thm:kur-heawood: h is the largest integer with (h - 3)(h - 4) <= 12 g
		if (h-3)*(h-4) > 12*g || (h-2)*(h-3) <= 12*g {
			t.Fatalf("H(%d) = %d fails the quadratic test", g, h)
		}
	}
}

func TestKnownGraphs(t *testing.T) {
	cases := []struct {
		name   string
		g      *graphs.Graph
		planar bool
		kind   string
	}{
		{"K4", graphs.Complete(4), true, ""},
		{"K5", graphs.Complete(5), false, "K5"},
		{"K3,3", graphs.CompleteBipartite(3, 3), false, "K3,3"},
		{"Petersen", graphs.Petersen(), false, "K3,3"},
		{"Q3", graphs.Hypercube(3), true, ""},
		{"Q4", graphs.Hypercube(4), false, ""},
		{"K7", graphs.Complete(7), false, ""},
		{"K2,7", graphs.CompleteBipartite(2, 7), true, ""},
	}
	for _, c := range cases {
		if got := check(t, c.g); got != c.planar {
			t.Fatalf("%s: planar %v", c.name, got)
		}
		if c.kind != "" && Kind(Kuratowski(c.g)) != c.kind {
			t.Fatalf("%s: certificate %s", c.name, Kind(Kuratowski(c.g)))
		}
	}
}

// canonical returns the smallest edge mask over all relabellings of the graph with mask x on n vertices.
func canonical(n int, x int, pairs [][2]int, perms [][]int, index map[[2]int]int) int {
	best := -1
	for _, p := range perms {
		y := 0
		for i, e := range pairs {
			if x>>i&1 == 1 {
				u, v := p[e[0]], p[e[1]]
				y |= 1 << index[[2]int{min(u, v), max(u, v)}]
			}
		}
		if best == -1 || y < best {
			best = y
		}
	}
	return best
}

func permutations(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range permutations(n - 1) {
		for i := 0; i <= len(p); i++ {
			q := append(append(append([]int(nil), p[:i]...), n-1), p[i:]...)
			out = append(out, q)
		}
	}
	return out
}

// TestAllSmallGraphs runs the test on every graph with at most 6 vertices and counts the planar graphs up to
// isomorphism: 1, 2, 4, 11, 33 and 142 of the 1, 2, 4, 11, 34 and 156 graphs.
func TestAllSmallGraphs(t *testing.T) {
	wantPlanar := []int{1, 2, 4, 11, 33, 142}
	wantAll := []int{1, 2, 4, 11, 34, 156}
	for n := 1; n <= 6; n++ {
		var pairs [][2]int
		index := map[[2]int]int{}
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				index[[2]int{u, v}] = len(pairs)
				pairs = append(pairs, [2]int{u, v})
			}
		}
		perms := permutations(n)
		classes, planar := map[int]bool{}, 0
		for x := 0; x < 1<<len(pairs); x++ {
			c := canonical(n, x, pairs, perms, index)
			if classes[c] {
				continue
			}
			classes[c] = true
			var es [][2]int
			for i, e := range pairs {
				if c>>i&1 == 1 {
					es = append(es, e)
				}
			}
			if check(t, fromEdges(n, es)) {
				planar++
			}
		}
		if len(classes) != wantAll[n-1] || planar != wantPlanar[n-1] {
			t.Fatalf("n = %d: %d classes, %d planar", n, len(classes), planar)
		}
	}
}

func TestRandomGraphs(t *testing.T) {
	rng := rand.New(rand.NewSource(12))
	planar := 0
	for trial := 0; trial < 3000; trial++ {
		n := 7 + rng.Intn(3)
		var es [][2]int
		p := 0.25 + 0.4*rng.Float64()
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				if rng.Float64() < p {
					es = append(es, [2]int{u, v})
				}
			}
		}
		if check(t, fromEdges(n, es)) {
			planar++
		}
	}
	if planar < 300 || planar > 2700 {
		t.Fatalf("%d planar of 3000", planar)
	}
}

// triangulation returns a random plane triangulation on n >= 4 vertices with its faces, made by putting vertices
// into faces and then flipping edges.
func triangulation(rng *rand.Rand, n int) ([][2]int, [][3]int) {
	faces := [][3]int{{0, 1, 2}, {0, 2, 1}}
	for v := 3; v < n; v++ {
		i := rng.Intn(len(faces))
		a, b, c := faces[i][0], faces[i][1], faces[i][2]
		faces[i] = [3]int{a, b, v}
		faces = append(faces, [3]int{b, c, v}, [3]int{c, a, v})
	}
	adjacent := func(u, v int) bool {
		for _, f := range faces {
			for k := 0; k < 3; k++ {
				if f[k] == u && f[(k+1)%3] == v || f[k] == v && f[(k+1)%3] == u {
					return true
				}
			}
		}
		return false
	}
	for flip := 0; flip < 4*n; flip++ {
		i := rng.Intn(len(faces))
		k := rng.Intn(3)
		u, v, w := faces[i][k], faces[i][(k+1)%3], faces[i][(k+2)%3]
		for j, f := range faces {
			for l := 0; l < 3; l++ {
				if f[l] == v && f[(l+1)%3] == u {
					x := f[(l+2)%3]
					if x != w && !adjacent(w, x) {
						faces[i] = [3]int{x, v, w}
						faces[j] = [3]int{w, u, x}
					}
				}
			}
		}
	}
	var es [][2]int
	for _, f := range faces {
		for k := 0; k < 3; k++ {
			if f[k] < f[(k+1)%3] {
				es = append(es, [2]int{f[k], f[(k+1)%3]})
			}
		}
	}
	return es, faces
}

func TestRandomPlanar(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for trial := 0; trial < 200; trial++ {
		n := 4 + rng.Intn(40)
		es, faces := triangulation(rng, n)
		if len(es) != 3*n-6 || len(faces) != 2*n-4 {
			t.Fatalf("triangulation with %d edges and %d faces on %d vertices", len(es), len(faces), n)
		}
		if !check(t, fromEdges(n, es)) {
			t.Fatal("a triangulation is not planar")
		}
		// one more edge breaks the bound 3n - 6
		if n >= 5 {
			g := fromEdges(n, es)
			for u := 0; u < n; u++ {
				if g.Degree(u) < n-1 {
					for v := 0; v < n; v++ {
						if v != u && !g.HasEdge(u, v) {
							_ = g.AddEdge(u, v)
							if n <= 12 && check(t, g) {
								t.Fatal("3n - 5 edges and planar")
							}
							break
						}
					}
					break
				}
			}
		}
		var sub [][2]int
		for _, e := range es {
			if rng.Intn(3) > 0 {
				sub = append(sub, e)
			}
		}
		if !check(t, fromEdges(n, sub)) {
			t.Fatal("a subgraph of a triangulation is not planar")
		}
		if n <= 20 { // exact arithmetic is slow on larger systems
			tutteCheck(t, fromEdges(n, es), faces[0][:])
		}
	}
}

func orient(a, b, c Point) int {
	x := new(big.Rat).Sub(b.X, a.X)
	y := new(big.Rat).Sub(c.Y, a.Y)
	x.Mul(x, y)
	z := new(big.Rat).Sub(b.Y, a.Y)
	w := new(big.Rat).Sub(c.X, a.X)
	z.Mul(z, w)
	return x.Cmp(z)
}

// between reports whether c lies on the segment ab, given that a, b and c lie on one line.
func between(a, b, c Point) bool {
	in := func(x, y, z *big.Rat) bool { return x.Cmp(z) <= 0 && z.Cmp(y) <= 0 || y.Cmp(z) <= 0 && z.Cmp(x) <= 0 }
	return in(a.X, b.X, c.X) && in(a.Y, b.Y, c.Y)
}

// meet reports whether the segments ab and cd have a common point.
func meet(a, b, c, d Point) bool {
	o1, o2, o3, o4 := orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
	if o1*o2 < 0 && o3*o4 < 0 {
		return true
	}
	return o1 == 0 && between(a, b, c) || o2 == 0 && between(a, b, d) || o3 == 0 && between(c, d, a) ||
		o4 == 0 && between(c, d, b)
}

// tutteCheck draws g with Tutte's method and checks the claims of thm:kur-tutte-embedding: every inner vertex is
// the average of its neighbours, no two vertices meet, and no two edges cross.
func tutteCheck(t *testing.T, g *graphs.Graph, outer []int) {
	t.Helper()
	pt := Tutte(g, outer)
	on := map[int]bool{}
	for _, v := range outer {
		on[v] = true
	}
	for v := 0; v < g.N(); v++ {
		if on[v] {
			continue
		}
		sx, sy := new(big.Rat), new(big.Rat)
		for _, w := range g.Neighbors(v) {
			sx.Add(sx, pt[w].X)
			sy.Add(sy, pt[w].Y)
		}
		d := big.NewRat(int64(g.Degree(v)), 1)
		if sx.Quo(sx, d).Cmp(pt[v].X) != 0 || sy.Quo(sy, d).Cmp(pt[v].Y) != 0 {
			t.Fatal("not the average of the neighbours")
		}
		for w := 0; w < v; w++ {
			if pt[v].X.Cmp(pt[w].X) == 0 && pt[v].Y.Cmp(pt[w].Y) == 0 {
				t.Fatal("two vertices at one point")
			}
		}
	}
	es := g.Edges()
	for i, e := range es {
		for _, f := range es[:i] {
			if e[0] == f[0] || e[0] == f[1] || e[1] == f[0] || e[1] == f[1] {
				continue
			}
			a, b, c, d := pt[e[0]], pt[e[1]], pt[f[0]], pt[f[1]]
			if meet(a, b, c, d) {
				t.Fatalf("edges %v and %v cross", e, f)
			}
		}
	}
}

func TestTutteSolids(t *testing.T) {
	cube := graphs.Hypercube(3) // the outer face 0, 1, 3, 2
	tutteCheck(t, cube, []int{0, 1, 3, 2})
	// the dodecahedron: an outer pentagon, a ring of ten, an inner pentagon
	var es [][2]int
	for i := 0; i < 5; i++ {
		es = append(es, [2]int{i, (i + 1) % 5}, [2]int{i, 5 + 2*i}, [2]int{15 + i, 15 + (i+1)%5},
			[2]int{6 + 2*i, 15 + i})
	}
	for i := 0; i < 10; i++ {
		es = append(es, [2]int{5 + i, 5 + (i+1)%10})
	}
	dod := fromEdges(20, es)
	for v := 0; v < 20; v++ {
		if dod.Degree(v) != 3 {
			t.Fatal("the dodecahedron is cubic")
		}
	}
	if !check(t, dod) {
		t.Fatal("the dodecahedron is planar")
	}
	tutteCheck(t, dod, []int{0, 1, 2, 3, 4})
}

// TestExercises checks the answers to exr:kur-program-planarity, exr:kur-tutte-prism and exr:kur-k4-rotation.
func TestExercises(t *testing.T) {
	k33e := graphs.CompleteBipartite(3, 3)
	k33e.AddEdge(0, 1)
	k6m := graphs.New(6)
	for u := 0; u < 6; u++ {
		for v := u + 1; v < 6; v++ {
			if v != u+3 {
				k6m.AddEdge(u, v)
			}
		}
	}
	p := graphs.Petersen()
	keep := []int{}
	for v := 1; v < 10; v++ {
		keep = append(keep, v)
	}
	pv := p.Induced(keep)
	for _, c := range []struct {
		name   string
		g      *graphs.Graph
		planar bool
		kind   string
	}{{"K33+e", k33e, false, "K3,3"}, {"K6-M", k6m, true, ""}, {"Q4", graphs.Hypercube(4), false, "K3,3"},
		{"P-v", pv, false, "K3,3"}} {
		if got := check(t, c.g); got != c.planar || Kind(Kuratowski(c.g)) != c.kind {
			t.Fatalf("%s: planar %v, certificate %q", c.name, got, Kind(Kuratowski(c.g)))
		}
	}
	prism := graphs.New(6)
	for _, e := range [][2]int{{0, 1}, {1, 2}, {2, 0}, {3, 4}, {4, 5}, {5, 3}, {0, 3}, {1, 4}, {2, 5}} {
		prism.AddEdge(e[0], e[1])
	}
	pt := Tutte(prism, []int{0, 1, 2}) // corners (0, 0), (1, 1), (2, 4); inner p_i = (u_i + (3, 5))/4
	for i, want := range []string{"3/4 5/4", "1 3/2", "5/4 9/4"} {
		if got := pt[3+i].X.RatString() + " " + pt[3+i].Y.RatString(); got != want {
			t.Fatalf("prism vertex %d at %s, want %s", 3+i, got, want)
		}
	}
	count := map[int]int{}
	for mask := 0; mask < 16; mask++ {
		r := make(Rotation, 4)
		for v := 0; v < 4; v++ {
			var nb []int
			for u := 0; u < 4; u++ {
				if u != v {
					nb = append(nb, u)
				}
			}
			if mask>>v&1 == 1 {
				nb[1], nb[2] = nb[2], nb[1]
			}
			r[v] = nb
		}
		count[len(Faces(r))]++
	}
	if len(count) != 2 || count[4] != 2 || count[2] != 14 {
		t.Fatalf("K4 rotation systems by number of faces: %v", count)
	}
}
