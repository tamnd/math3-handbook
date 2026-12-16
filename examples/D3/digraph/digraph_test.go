package digraph

import (
	"math/big"
	"math/rand"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/dfs"
	"github.com/tamnd/math3-handbook/examples/D1/graphs"
	"github.com/tamnd/math3-handbook/examples/D3/coloring"
)

func randomDigraph(rng *rand.Rand, n int, p float64) [][]int {
	out := make([][]int, n)
	for u := range n {
		for v := range n {
			if u != v && rng.Float64() < p {
				out[u] = append(out[u], v)
			}
		}
	}
	return out
}

func randomGraph(rng *rand.Rand, n int, p float64) *graphs.Graph {
	g := graphs.New(n)
	for u := range n {
		for v := u + 1; v < n; v++ {
			if rng.Float64() < p {
				_ = g.AddEdge(u, v)
			}
		}
	}
	return g
}

// tournament returns the tournament on n vertices with the arcs given by the bits of code, in the order of the pairs
// u < v; a bit 1 means the arc from u to v.
func tournament(n int, code uint64) [][]bool {
	t := make([][]bool, n)
	for u := range t {
		t[u] = make([]bool, n)
	}
	b := 0
	for u := range n {
		for v := u + 1; v < n; v++ {
			if code>>b&1 == 1 {
				t[u][v] = true
			} else {
				t[v][u] = true
			}
			b++
		}
	}
	return t
}

func outLists(t [][]bool) [][]int {
	out := make([][]int, len(t))
	for u := range t {
		for v := range t {
			if t[u][v] {
				out[u] = append(out[u], v)
			}
		}
	}
	return out
}

func TestTopological(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for range 500 {
		n := 1 + rng.Intn(9)
		out := randomDigraph(rng, n, 0.25)
		order, ok := Topological(out)
		// A directed cycle exists exactly when some arc u -> v has v reaching u.
		cycle := false
		for u := range n {
			for _, v := range out[u] {
				if Reach(out, v)[u] {
					cycle = true
				}
			}
		}
		if ok == cycle {
			t.Fatalf("ok = %v but cycle = %v for %v", ok, cycle, out)
		}
		if ok {
			pos := make([]int, n)
			for i, v := range order {
				pos[v] = i
			}
			for u := range n {
				for _, v := range out[u] {
					if pos[u] >= pos[v] {
						t.Fatalf("arc %d -> %d goes backwards in %v", u, v, order)
					}
				}
			}
		}
	}
}

func TestStrong(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for range 500 {
		n := 1 + rng.Intn(12)
		out := randomDigraph(rng, n, 0.15+0.2*rng.Float64())
		comp, k := Strong(out)
		reach := make([][]bool, n)
		for v := range n {
			reach[v] = Reach(out, v)
		}
		for u := range n {
			for v := range n {
				same := reach[u][v] && reach[v][u]
				if same != (comp[u] == comp[v]) {
					t.Fatalf("%d and %d: reach both ways %v, same component %v", u, v, same, comp[u] == comp[v])
				}
			}
			for _, v := range out[u] {
				if comp[u] < comp[v] {
					t.Fatalf("arc %d -> %d goes up from component %d to %d", u, v, comp[u], comp[v])
				}
			}
		}
		if _, ok := Topological(Condensation(out, comp, k)); !ok {
			t.Fatal("the condensation has a directed cycle")
		}
	}
}

func TestOrient(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for range 500 {
		n := 2 + rng.Intn(11)
		g := randomGraph(rng, n, 0.2+0.4*rng.Float64())
		out := Orient(g)
		m := 0
		for _, heads := range out {
			m += len(heads)
		}
		if m != g.M() {
			t.Fatalf("%d arcs for %d edges", m, g.M())
		}
		for u := range n {
			for _, v := range out[u] {
				if !g.HasEdge(u, v) || slices.Contains(out[v], u) {
					t.Fatalf("arc %d -> %d", u, v)
				}
			}
		}
		_, ncomp := Strong(out)
		order, _ := dfs.Search(g, 0)
		robbins := len(order) == n && len(dfs.Bridges(g)) == 0
		if robbins != (ncomp == 1) {
			t.Fatalf("connected without bridges %v, strong %v", robbins, ncomp == 1)
		}
	}
}

func TestTournamentPath(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for range 300 {
		n := 1 + rng.Intn(40)
		tt := tournament(n, 0)
		for u := range n {
			for v := u + 1; v < n; v++ {
				tt[u][v] = rng.Intn(2) == 0
				tt[v][u] = !tt[u][v]
			}
		}
		asked := 0
		path := TournamentPath(n, func(u, v int) bool { asked++; return tt[u][v] })
		if len(path) != n {
			t.Fatalf("path %v", path)
		}
		for i := 1; i < n; i++ {
			if !tt[path[i-1]][path[i]] {
				t.Fatalf("no arc %d -> %d", path[i-1], path[i])
			}
		}
		bound := 0
		for i := range n {
			for c := 1; c < i+1; c *= 2 { // ceil(log2(i+1)) steps
				bound++
			}
		}
		if asked > bound {
			t.Fatalf("%d questions for n = %d, bound %d", asked, n, bound)
		}
	}
}

// TestTournaments checks Rédei, Camion, Moon, Landau's king theorem and Landau's score theorem on all tournaments with
// at most 6 vertices.
func TestTournaments(t *testing.T) {
	for n := 1; n <= 6; n++ {
		pairs := n * (n - 1) / 2
		seen := map[string]bool{}
		for code := uint64(0); code < 1<<pairs; code++ {
			tt := tournament(n, code)
			out := outLists(tt)
			s := Scores(tt)
			if !Landau(s) {
				t.Fatalf("Landau rejects the scores %v", s)
			}
			seen[sortedKey(s)] = true
			// a vertex of largest score is a king
			best := slices.Index(s, slices.Max(s))
			if !slices.Contains(Kings(tt), best) {
				t.Fatalf("vertex %d of score %d is no king", best, s[best])
			}
			// a semi-kernel of a tournament is one vertex, reached from all others in two steps
			sk := SemiKernel(out)
			if count(sk) != 1 || !isSemiKernel(out, sk) {
				t.Fatalf("semi-kernel %v", sk)
			}
			_, k := Strong(out)
			lengths := cycleLengths(tt, 0)
			if k == 1 && n >= 3 {
				for l := 3; l <= n; l++ {
					if !lengths[l] { // Moon: vertex 0 lies on a cycle of each length; l = n is Camion
						t.Fatalf("strong tournament %v: vertex 0 on no %d-cycle", tt, l)
					}
				}
			}
			if k > 1 && lengths[n] {
				t.Fatal("a Hamiltonian cycle in a tournament that is not strong")
			}
		}
		// every sequence that passes Landau's test is a score sequence
		var enum func(prefix []int)
		enum = func(prefix []int) {
			if len(prefix) == n {
				if Landau(prefix) != seen[sortedKey(prefix)] {
					t.Fatalf("Landau(%v) = %v", prefix, Landau(prefix))
				}
				return
			}
			lo := 0
			if len(prefix) > 0 {
				lo = prefix[len(prefix)-1]
			}
			for x := lo; x < n; x++ {
				enum(append(slices.Clone(prefix), x))
			}
		}
		enum(nil)
	}
}

func sortedKey(s []int) string {
	s = slices.Sorted(slices.Values(s))
	b := make([]byte, len(s))
	for i, x := range s {
		b[i] = byte('0' + x)
	}
	return string(b)
}

func count(b []bool) int {
	k := 0
	for _, x := range b {
		if x {
			k++
		}
	}
	return k
}

// cycleLengths returns the lengths of the directed cycles through v, by search over the paths from v.
func cycleLengths(tt [][]bool, v int) map[int]bool {
	lengths := map[int]bool{}
	used := make([]bool, len(tt))
	var walk func(u, l int)
	walk = func(u, l int) {
		if l >= 2 && tt[u][v] {
			lengths[l+1] = true
		}
		for w := range tt {
			if !used[w] && tt[u][w] {
				used[w] = true
				walk(w, l+1)
				used[w] = false
			}
		}
	}
	used[v] = true
	walk(v, 0)
	return lengths
}

func isSemiKernel(out [][]int, in []bool) bool {
	for u := range out {
		for _, v := range out[u] {
			if in[u] && in[v] {
				return false
			}
		}
	}
	for u := range out {
		if in[u] {
			continue
		}
		ok := false
		for _, v := range out[u] {
			if in[v] || slices.ContainsFunc(out[v], func(w int) bool { return in[w] }) {
				ok = true
			}
		}
		if !ok {
			return false
		}
	}
	return true
}

func TestSemiKernel(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	for range 2000 {
		n := 1 + rng.Intn(12)
		out := randomDigraph(rng, n, 0.4*rng.Float64())
		if !isSemiKernel(out, SemiKernel(out)) {
			t.Fatalf("no semi-kernel for %v", out)
		}
		// remove the arcs that go backwards in a random order, and the kernel is unique
		perm := rng.Perm(n)
		dag := make([][]int, n)
		for u := range n {
			for _, v := range out[u] {
				if perm[u] < perm[v] {
					dag[u] = append(dag[u], v)
				}
			}
		}
		k := AcyclicKernel(dag)
		kernels := 0
		for set := range 1 << n {
			in := make([]bool, n)
			for v := range n {
				in[v] = set>>v&1 == 1
			}
			if isKernel(dag, in) {
				kernels++
				if !slices.Equal(in, k) {
					t.Fatalf("a second kernel %v beside %v", in, k)
				}
			}
		}
		if kernels != 1 {
			t.Fatalf("%d kernels", kernels)
		}
	}
}

func isKernel(out [][]int, in []bool) bool {
	for u := range out {
		hit := slices.ContainsFunc(out[u], func(w int) bool { return in[w] })
		if in[u] && hit || !in[u] && !hit {
			return false
		}
	}
	return true
}

// TestGallaiRoy checks on small random graphs that every orientation has a directed path with at least chi(G)
// vertices, that an optimal coloring gives an orientation with none longer, and Stanley's count of the acyclic
// orientations.
func TestGallaiRoy(t *testing.T) {
	rng := rand.New(rand.NewSource(6))
	for range 60 {
		n := 1 + rng.Intn(6)
		g := randomGraph(rng, n, 0.5)
		edges := g.Edges()
		p := coloring.ChromaticPolynomial(g)
		chi := 1
		for coloring.Eval(p, int64(chi)).Sign() == 0 {
			chi++
		}
		acyclic := 0
		for code := range 1 << len(edges) {
			out := make([][]int, n)
			for i, e := range edges {
				u, v := e[0], e[1]
				if code>>i&1 == 1 {
					u, v = v, u
				}
				out[u] = append(out[u], v)
			}
			if l := LongestPath(out); l >= 0 {
				acyclic++
				if l < chi {
					t.Fatalf("an acyclic orientation with longest path %d < chi = %d", l, chi)
				}
			}
		}
		stanley := coloring.Eval(p, -1)
		if n%2 == 1 {
			stanley.Neg(stanley)
		}
		if stanley.Cmp(big.NewInt(int64(acyclic))) != 0 {
			t.Fatalf("%d acyclic orientations, Stanley %v", acyclic, stanley)
		}
		color := optimalColoring(g, chi)
		if l := LongestPath(ColorOrientation(g, color)); l > chi {
			t.Fatalf("coloring orientation has a path of %d vertices, chi = %d", l, chi)
		}
	}
}

func optimalColoring(g *graphs.Graph, k int) []int {
	n := g.N()
	color := make([]int, n)
	var try func(v int) bool
	try = func(v int) bool {
		if v == n {
			return true
		}
		for c := 1; c <= k; c++ {
			if !slices.ContainsFunc(g.Neighbors(v), func(w int) bool { return w < v && color[w] == c }) {
				color[v] = c
				if try(v + 1) {
					return true
				}
			}
		}
		return false
	}
	if !try(0) {
		panic("no coloring")
	}
	return color
}

func TestDeBruijn(t *testing.T) {
	// The sequences that fig:dig-de-bruijn and exr:dig-de-bruijn-3-2 print.
	if got := DeBruijn(2, 3); !slices.Equal(got, []int{0, 1, 0, 1, 1, 1, 0, 0}) {
		t.Errorf("DeBruijn(2, 3) = %v", got)
	}
	if got := DeBruijn(3, 2); !slices.Equal(got, []int{0, 1, 0, 2, 1, 1, 2, 2, 0}) {
		t.Errorf("DeBruijn(3, 2) = %v", got)
	}
	for k := 2; k <= 4; k++ {
		for n := 2; n <= 6; n++ {
			seq := DeBruijn(k, n)
			total := 1
			for range n {
				total *= k
			}
			if len(seq) != total {
				t.Fatalf("B(%d, %d): length %d", k, n, len(seq))
			}
			words := map[int]bool{}
			for i := range seq {
				w := 0
				for j := range n {
					w = w*k + seq[(i+j)%total]
				}
				words[w] = true
			}
			if len(words) != total {
				t.Fatalf("B(%d, %d): %d different words", k, n, len(words))
			}
		}
	}
	if s := DeBruijn(2, 3); len(s) != 8 {
		t.Fatalf("%v", s)
	}
	// a graph with in-degree not equal to out-degree has no Euler circuit
	if EulerCircuit([][]int{{1}, {}}, 0) != nil {
		t.Fatal("an Euler circuit of a single arc")
	}
}
