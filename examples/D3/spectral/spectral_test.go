package spectral

import (
	"math"
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
	"github.com/tamnd/math3-handbook/examples/D3/blossom"
	"github.com/tamnd/math3-handbook/examples/D3/coloring"
	"github.com/tamnd/math3-handbook/examples/D3/digraph"
)

func random(r *rand.Rand, n int, p float64) *graphs.Graph {
	g := graphs.New(n)
	for u := range n {
		for v := u + 1; v < n; v++ {
			if r.Float64() < p {
				_ = g.AddEdge(u, v)
			}
		}
	}
	return g
}

// bruteTrees counts the sets of n-1 edges with no cycle, by union-find over all subsets of the edges.
func bruteTrees(g *graphs.Graph) int64 {
	es := g.Edges()
	n := g.N()
	var count int64
	for mask := 0; mask < 1<<len(es); mask++ {
		var chosen [][2]int
		for i, e := range es {
			if mask&(1<<i) != 0 {
				chosen = append(chosen, e)
			}
		}
		if len(chosen) != n-1 {
			continue
		}
		parent := make([]int, n)
		for i := range parent {
			parent[i] = i
		}
		var find func(int) int
		find = func(x int) int {
			for parent[x] != x {
				x = parent[x]
			}
			return x
		}
		ok := true
		for _, e := range chosen {
			a, b := find(e[0]), find(e[1])
			if a == b {
				ok = false
				break
			}
			parent[a] = b
		}
		if ok {
			count++
		}
	}
	return count
}

func TestDet(t *testing.T) {
	m := [][]*big.Int{
		{big.NewInt(0), big.NewInt(2), big.NewInt(1)},
		{big.NewInt(3), big.NewInt(1), big.NewInt(4)},
		{big.NewInt(1), big.NewInt(5), big.NewInt(9)},
	}
	// 0(9 - 20) - 2(27 - 4) + 1(15 - 1) = -46 + 14 = -32
	if d := Det(m); d.Int64() != -32 {
		t.Fatalf("det = %v, want -32", d)
	}
}

func TestTreeCount(t *testing.T) {
	for n := 1; n <= 12; n++ { // Cayley: n^(n-2)
		want := new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(n-2)), nil)
		if n == 1 {
			want = big.NewInt(1)
		}
		if got := TreeCount(graphs.Complete(n)); got.Cmp(want) != 0 {
			t.Errorf("tau(K_%d) = %v, want %v", n, got, want)
		}
	}
	for m := 1; m <= 5; m++ {
		for n := 1; n <= 5; n++ { // m^(n-1) n^(m-1)
			want := new(big.Int).Exp(big.NewInt(int64(m)), big.NewInt(int64(n-1)), nil)
			want.Mul(want, new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(m-1)), nil))
			if got := TreeCount(graphs.CompleteBipartite(m, n)); got.Cmp(want) != 0 {
				t.Errorf("tau(K_%d,%d) = %v, want %v", m, n, got, want)
			}
		}
	}
	for d, want := range []int64{1, 1, 4, 384, 42467328} {
		if got := TreeCount(graphs.Hypercube(d)); got.Int64() != want {
			t.Errorf("tau(Q_%d) = %v, want %d", d, got, want)
		}
	}
	if got := TreeCount(graphs.Petersen()); got.Int64() != 2000 {
		t.Errorf("tau(Petersen) = %v, want 2000", got)
	}
	for n := 3; n <= 10; n++ {
		if got := TreeCount(graphs.Cycle(n)); got.Int64() != int64(n) {
			t.Errorf("tau(C_%d) = %v", n, got)
		}
	}
	r := rand.New(rand.NewPCG(1, 2))
	for range 200 {
		n := 2 + r.IntN(7)
		g := random(r, n, 0.5)
		if g.M() > 18 {
			continue
		}
		if got, want := TreeCount(g), bruteTrees(g); got.Int64() != want {
			t.Fatalf("tau = %v, brute force %d, edges %v", got, want, g.Edges())
		}
	}
}

// bruteArborescences tries every choice of one out-arc for each vertex other than the root.
func bruteArborescences(out [][]int, root int) int64 {
	n := len(out)
	choice := make([]int, n)
	var count int64
	var rec func(v int)
	rec = func(v int) {
		if v == n {
			for s := range n { // every vertex reaches the root in at most n steps
				x := s
				for range n {
					if x == root {
						break
					}
					x = choice[x]
				}
				if x != root {
					return
				}
			}
			count++
			return
		}
		if v == root {
			rec(v + 1)
			return
		}
		for _, w := range out[v] {
			if w != v {
				choice[v] = w
				rec(v + 1)
			}
		}
	}
	rec(0)
	return count
}

// bruteCircuits counts the Euler circuits that start with the arc 0 -> out[0][0]: each circuit, as a cyclic sequence
// of distinct arcs, has exactly one such rotation.
func bruteCircuits(out [][]int) int64 {
	m := 0
	for _, h := range out {
		m += len(h)
	}
	used := make([][]bool, len(out))
	for v := range out {
		used[v] = make([]bool, len(out[v]))
	}
	var count int64
	var rec func(v, left int)
	rec = func(v, left int) {
		if left == 0 {
			if v == 0 {
				count++
			}
			return
		}
		for i, w := range out[v] {
			if !used[v][i] {
				used[v][i] = true
				rec(w, left-1)
				used[v][i] = false
			}
		}
	}
	used[0][0] = true
	rec(out[0][0], m-1)
	return count
}

func TestArborescencesAndBEST(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for range 200 {
		n := 2 + r.IntN(4)
		out := make([][]int, n)
		for v := range n {
			for w := range n {
				if r.Float64() < 0.5 {
					out[v] = append(out[v], w)
				}
			}
		}
		root := r.IntN(n)
		if got, want := Arborescences(out, root), bruteArborescences(out, root); got.Int64() != want {
			t.Fatalf("arborescences %v, brute force %d, graph %v", got, want, out)
		}
	}
	for range 100 { // balanced graphs: a union of random closed walks through 0
		n := 2 + r.IntN(4)
		out := make([][]int, n)
		for range 1 + r.IntN(3) {
			walk := []int{0}
			for range 1 + r.IntN(4) {
				walk = append(walk, r.IntN(n))
			}
			walk = append(walk, 0)
			for i := 0; i+1 < len(walk); i++ {
				out[walk[i]] = append(out[walk[i]], walk[i+1])
			}
		}
		ok := true
		for _, h := range out {
			if len(h) == 0 {
				ok = false
			}
		}
		if !ok {
			continue
		}
		if got, want := EulerCircuits(out), bruteCircuits(out); got.Int64() != want {
			t.Fatalf("BEST gives %v, brute force %d, graph %v", got, want, out)
		}
	}
	// de Bruijn sequences: (k!)^(k^(n-1)) / k^n of them, up to rotation
	for _, c := range []struct{ k, n, want int64 }{{2, 2, 1}, {2, 3, 2}, {2, 4, 16}, {2, 5, 2048}, {3, 2, 24}, {3, 3, 373248}, {4, 2, 20736}} {
		out := digraph.DeBruijnGraph(int(c.k), int(c.n))
		if got := EulerCircuits(out); got.Int64() != c.want {
			t.Errorf("de Bruijn k=%d n=%d: %v, want %d", c.k, c.n, got, c.want)
		}
		if c.k == 2 && c.n <= 4 || c.k == 3 && c.n == 2 {
			if b := bruteCircuits(out); b != c.want {
				t.Errorf("de Bruijn k=%d n=%d brute force %d", c.k, c.n, b)
			}
		}
	}
}

func TestTutte(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	for range 400 {
		n := 1 + r.IntN(14)
		g := random(r, n, r.Float64()*0.6)
		_, size := blossom.Max(g)
		if got := HasPerfectMatching(g, r); got != (2*size == n) {
			t.Fatalf("Tutte test %v, blossom size %d, n %d", got, size, n)
		}
		if got := MatchingNumber(g, r); got != size {
			t.Fatalf("rank/2 = %d, blossom size %d", got, size)
		}
	}
	if !HasPerfectMatching(graphs.Petersen(), r) || HasPerfectMatching(graphs.CompleteBipartite(2, 4), r) {
		t.Fatal("Petersen or K_2,4")
	}
}

func near(x, y float64) bool { return math.Abs(x-y) < 1e-8 }

func same(t *testing.T, name string, got, want []float64) {
	t.Helper()
	slices.SortFunc(want, func(x, y float64) int {
		switch {
		case x > y:
			return -1
		case x < y:
			return 1
		}
		return 0
	})
	if len(got) != len(want) {
		t.Fatalf("%s: %d eigenvalues", name, len(got))
	}
	for i := range got {
		if !near(got[i], want[i]) {
			t.Fatalf("%s: %v, want %v", name, got, want)
		}
	}
}

func TestSpectra(t *testing.T) {
	for n := 2; n <= 8; n++ {
		want := []float64{float64(n - 1)}
		for range n - 1 {
			want = append(want, -1)
		}
		same(t, "K_n", Eigenvalues(Adjacency(graphs.Complete(n))), want)
	}
	for n := 3; n <= 9; n++ {
		var c, p []float64
		for j := range n {
			c = append(c, 2*math.Cos(2*math.Pi*float64(j)/float64(n)))
			p = append(p, 2*math.Cos(math.Pi*float64(j+1)/float64(n+1)))
		}
		same(t, "C_n", Eigenvalues(Adjacency(graphs.Cycle(n))), c)
		same(t, "P_n", Eigenvalues(Adjacency(graphs.Path(n))), p)
	}
	for m := 1; m <= 4; m++ {
		for n := 1; n <= 4; n++ {
			s := math.Sqrt(float64(m * n))
			want := []float64{s, -s}
			for range m + n - 2 {
				want = append(want, 0)
			}
			same(t, "K_m,n", Eigenvalues(Adjacency(graphs.CompleteBipartite(m, n))), want)
		}
	}
	for d := 1; d <= 5; d++ { // d - 2i with multiplicity C(d, i)
		var want []float64
		for i := 0; i <= d; i++ {
			for range binom(d, i) {
				want = append(want, float64(d-2*i))
			}
		}
		same(t, "Q_d", Eigenvalues(Adjacency(graphs.Hypercube(d))), want)
	}
	same(t, "Petersen", Eigenvalues(Adjacency(graphs.Petersen())), []float64{3, 1, 1, 1, 1, 1, -2, -2, -2, -2})
	// the cospectral pair: the star K_1,4 and C_4 with a vertex
	star := graphs.CompleteBipartite(1, 4)
	c4 := graphs.New(5)
	for i := range 4 {
		_ = c4.AddEdge(i, (i+1)%4)
	}
	same(t, "star", Eigenvalues(Adjacency(star)), []float64{2, 0, 0, 0, -2})
	same(t, "C_4 + K_1", Eigenvalues(Adjacency(c4)), []float64{2, 0, 0, 0, -2})
	// tau from the Laplacian eigenvalues: (1/n) mu_2 ... mu_n
	mu := Eigenvalues(LaplacianFloat(graphs.Petersen()))
	prod := 1.0
	for _, x := range mu[:len(mu)-1] {
		prod *= x
	}
	if !near(prod/10, 2000) {
		t.Fatalf("Petersen: product of Laplacian eigenvalues / 10 = %v", prod/10)
	}
}

func binom(n, k int) int {
	r := 1
	for i := range k {
		r = r * (n - i) / (i + 1)
	}
	return r
}

// The helpers below compute the quantities that the bounds of Sections 10.5 to 10.7 compare.

func bipartite(g *graphs.Graph) bool {
	side := make([]int, g.N())
	for i := range side {
		side[i] = -1
	}
	for s := range g.N() {
		if side[s] >= 0 {
			continue
		}
		side[s] = 0
		queue := []int{s}
		for len(queue) > 0 {
			v := queue[0]
			queue = queue[1:]
			for _, w := range g.Neighbors(v) {
				if side[w] < 0 {
					side[w] = 1 - side[v]
					queue = append(queue, w)
				} else if side[w] == side[v] {
					return false
				}
			}
		}
	}
	return true
}

// diameter returns the diameter of g, or -1 when g is not connected.
func diameter(g *graphs.Graph) int {
	d := 0
	for s := range g.N() {
		dist := make([]int, g.N())
		for i := range dist {
			dist[i] = -1
		}
		dist[s] = 0
		queue := []int{s}
		for len(queue) > 0 {
			v := queue[0]
			queue = queue[1:]
			for _, w := range g.Neighbors(v) {
				if dist[w] < 0 {
					dist[w] = dist[v] + 1
					queue = append(queue, w)
				}
			}
		}
		for _, x := range dist {
			if x < 0 {
				return -1
			}
			d = max(d, x)
		}
	}
	return d
}

func chromatic(g *graphs.Graph) int {
	p := coloring.ChromaticPolynomial(g)
	for k := int64(1); ; k++ {
		if coloring.Eval(p, k).Sign() > 0 {
			return int(k)
		}
	}
}

// connectivity returns kappa(g): the least size of a set whose deletion disconnects g, or n - 1 for K_n.
func connectivity(g *graphs.Graph) int {
	n := g.N()
	best := n - 1
	for mask := 0; mask < 1<<n; mask++ {
		var rest []int
		for v := range n {
			if mask&(1<<v) == 0 {
				rest = append(rest, v)
			}
		}
		if len(rest) >= 2 && n-len(rest) < best && diameter(g.Induced(rest)) < 0 {
			best = n - len(rest)
		}
	}
	return best
}

func independence(g *graphs.Graph) int {
	n := g.N()
	best := 0
	for mask := 0; mask < 1<<n; mask++ {
		ok := true
		for _, e := range g.Edges() {
			if mask&(1<<e[0]) != 0 && mask&(1<<e[1]) != 0 {
				ok = false
				break
			}
		}
		if ok {
			c := 0
			for v := range n {
				c += mask >> v & 1
			}
			best = max(best, c)
		}
	}
	return best
}

func distinct(ev []float64) int {
	d := 1
	for i := 1; i < len(ev); i++ {
		if ev[i-1]-ev[i] > 1e-6 {
			d++
		}
	}
	return d
}

func TestBounds(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 8))
	const eps = 1e-9
	for range 300 {
		n := 2 + r.IntN(7)
		g := random(r, n, 0.2+0.6*r.Float64())
		ev := Eigenvalues(Adjacency(g))
		l1, ln := ev[0], ev[n-1]
		delta := 0
		for v := range n {
			delta = max(delta, g.Degree(v))
		}
		avg := 2 * float64(g.M()) / float64(n)
		if avg > l1+eps || l1 > float64(delta)+eps {
			t.Fatalf("average degree %v, lambda_1 %v, Delta %d", avg, l1, delta)
		}
		sym := true
		for i := range n {
			if !near(ev[i], -ev[n-1-i]) {
				sym = false
			}
		}
		if sym != bipartite(g) {
			t.Fatalf("symmetric spectrum %v, bipartite %v, %v", sym, bipartite(g), g.Edges())
		}
		if d := diameter(g); d >= 0 && distinct(ev) <= d {
			t.Fatalf("%d distinct eigenvalues, diameter %d", distinct(ev), d)
		}
		chi := chromatic(g)
		if float64(chi) > 1+l1+eps {
			t.Fatalf("Wilf: chi %d, lambda_1 %v", chi, l1)
		}
		if g.M() > 0 && float64(chi) < 1-l1/ln-eps {
			t.Fatalf("Hoffman: chi %d < 1 - %v / %v", chi, l1, ln)
		}
		// interlacing with vertex 0 deleted
		var rest []int
		for v := 1; v < n; v++ {
			rest = append(rest, v)
		}
		sub := Eigenvalues(Adjacency(g.Induced(rest)))
		for i := range sub {
			if ev[i+1] > sub[i]+eps || sub[i] > ev[i]+eps {
				t.Fatalf("interlacing: %v and %v", ev, sub)
			}
		}
		// Fiedler: mu_2 <= kappa for a graph that is not complete
		if g.M() < n*(n-1)/2 {
			mu := Eigenvalues(LaplacianFloat(g))
			if mu2 := mu[n-2]; mu2 > float64(connectivity(g))+eps {
				t.Fatalf("Fiedler: mu_2 %v > kappa %d", mu2, connectivity(g))
			}
		}
	}
	// the ratio bound on regular graphs, with equality for Petersen and the cube
	for _, c := range []struct {
		name  string
		g     *graphs.Graph
		k     int
		tight bool
	}{{"Petersen", graphs.Petersen(), 3, true}, {"Q_3", graphs.Hypercube(3), 3, true}, {"C_7", graphs.Cycle(7), 2, false}, {"K_5", graphs.Complete(5), 4, true}} {
		ev := Eigenvalues(Adjacency(c.g))
		ln := ev[len(ev)-1]
		bound := float64(c.g.N()) * (-ln) / (float64(c.k) - ln)
		a := float64(independence(c.g))
		if a > bound+eps || c.tight && !near(a, bound) {
			t.Errorf("%s: alpha %v, ratio bound %v", c.name, a, bound)
		}
	}
}
