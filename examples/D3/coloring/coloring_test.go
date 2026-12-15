package coloring

import (
	"math/big"
	"math/bits"
	"math/rand"
	"slices"
	"testing"

	d1col "github.com/tamnd/math3-handbook/examples/D1/coloring"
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

// randomRegular returns a d-regular simple graph on n vertices by random pairing, or nil after many failures.
func randomRegular(r *rand.Rand, n, d int) *graphs.Graph {
	for try := 0; try < 1000; try++ {
		pts := make([]int, 0, n*d)
		for v := 0; v < n; v++ {
			for i := 0; i < d; i++ {
				pts = append(pts, v)
			}
		}
		r.Shuffle(len(pts), func(i, j int) { pts[i], pts[j] = pts[j], pts[i] })
		g := graphs.New(n)
		ok := true
		for i := 0; i < len(pts); i += 2 {
			if g.AddEdge(pts[i], pts[i+1]) != nil {
				ok = false
				break
			}
		}
		if ok {
			return g
		}
	}
	return nil
}

// bruteDegeneracy is the largest over all vertex sets S of the least degree of G[S].
func bruteDegeneracy(g *graphs.Graph) int {
	n := g.N()
	best := 0
	for s := uint(1); s < 1<<n; s++ {
		least := n
		for v := 0; v < n; v++ {
			if s>>v&1 == 1 {
				d := 0
				for _, w := range g.Neighbors(v) {
					d += int(s >> w & 1)
				}
				least = min(least, d)
			}
		}
		best = max(best, least)
	}
	return best
}

func TestDegeneracy(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		g := random(r, 1+r.Intn(10), r.Float64())
		order, d := Degeneracy(g)
		if want := bruteDegeneracy(g); d != want {
			t.Fatalf("degeneracy %d, want %d", d, want)
		}
		pos := make([]int, g.N())
		for i, v := range order {
			pos[v] = i
		}
		for v := 0; v < g.N(); v++ {
			back := 0
			for _, w := range g.Neighbors(v) {
				if pos[w] < pos[v] {
					back++
				}
			}
			if back > d {
				t.Fatalf("vertex %d has %d earlier neighbours, d = %d", v, back, d)
			}
		}
		c := d1col.Greedy(g, order)
		if !d1col.Proper(g, c) || d1col.Colors(c) > d+1 {
			t.Fatalf("greedy in the order uses %d colors, d = %d", d1col.Colors(c), d)
		}
	}
	if _, d := Degeneracy(graphs.Petersen()); d != 3 {
		t.Fatalf("Petersen degeneracy %d", d)
	}
}

func checkBrooks(t *testing.T, g *graphs.Graph) {
	t.Helper()
	c := Brooks(g)
	if c == nil {
		t.Fatalf("Brooks returned nil on %v", g)
	}
	if !d1col.Proper(g, c) || d1col.Colors(c) > MaxDegree(g) {
		t.Fatalf("Brooks used %d colors, maxdeg %d, on %v", d1col.Colors(c), MaxDegree(g), g)
	}
}

func TestBrooks(t *testing.T) {
	for n := 1; n <= 7; n++ {
		if Brooks(graphs.Complete(n)) != nil {
			t.Fatalf("Brooks colored K_%d", n)
		}
	}
	for n := 3; n <= 11; n += 2 {
		if Brooks(graphs.Cycle(n)) != nil {
			t.Fatalf("Brooks colored C_%d", n)
		}
		checkBrooks(t, graphs.Cycle(n+1))
	}
	checkBrooks(t, graphs.Petersen())
	for d := 2; d <= 5; d++ {
		checkBrooks(t, graphs.Hypercube(d))
	}
	checkBrooks(t, d1col.Mycielski(d1col.Mycielski(graphs.Complete(2))))
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 2000; trial++ {
		var g *graphs.Graph
		if trial%2 == 0 {
			g = random(r, 2+r.Intn(14), 0.15+0.6*r.Float64())
		} else {
			n := 4 + r.Intn(14)
			d := 3 + r.Intn(3)
			if n*d%2 == 1 || d >= n {
				continue
			}
			g = randomRegular(r, n, d)
		}
		if g == nil || !connectedWithout(g) || g.M() == g.N()*(g.N()-1)/2 {
			continue
		}
		if _, ok := d1col.TwoColor(g); !ok && MaxDegree(g) == 2 {
			continue // an odd cycle
		}
		checkBrooks(t, g)
	}
	// Two copies of K_5 minus an edge, joined by two edges: 4-regular and 2-connected.
	g := graphs.New(10)
	for _, part := range [][]int{{0, 1, 2, 3, 4}, {5, 6, 7, 8, 9}} {
		for i := range part {
			for j := i + 1; j < len(part); j++ {
				if !(i == 0 && j == 1) {
					_ = g.AddEdge(part[i], part[j])
				}
			}
		}
	}
	_ = g.AddEdge(0, 5)
	_ = g.AddEdge(1, 6) // 4-regular and 2-connected
	checkBrooks(t, g)
	h := graphs.New(11) // the vertex 10 is a cut vertex of a 4-regular graph
	for _, part := range [][]int{{0, 1, 2, 3, 4}, {5, 6, 7, 8, 9}} {
		for i := range part {
			for j := i + 1; j < len(part); j++ {
				if !(i == 0 && j == 1) {
					_ = h.AddEdge(part[i], part[j])
				}
			}
		}
	}
	for _, v := range []int{0, 1, 5, 6} {
		_ = h.AddEdge(v, 10)
	}
	if MaxDegree(h) != 4 || slices.Min(h.Degrees()) != 4 || connectedWithout(h, 10) {
		t.Fatalf("h is not a 4-regular graph with the cut vertex 10")
	}
	checkBrooks(t, h)
}

func TestMycielski(t *testing.T) {
	g := graphs.Complete(2)
	for k := 2; k <= 4; k++ {
		if chi := d1col.ChromaticNumber(g); chi != k {
			t.Fatalf("chi = %d, want %d", chi, k)
		}
		if want := map[int]int{2: 0, 3: 5, 4: 4}[k]; Girth(g) != want {
			t.Fatalf("girth %d at k = %d, want %d", Girth(g), k, want)
		}
		g = d1col.Mycielski(g)
	}
	grotzsch := d1col.Mycielski(graphs.Cycle(5))
	if grotzsch.N() != 11 || grotzsch.M() != 20 || Girth(grotzsch) != 4 || d1col.ChromaticNumber(grotzsch) != 4 {
		t.Fatalf("Grötzsch graph wrong")
	}
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 60; trial++ {
		g := random(r, 2+r.Intn(5), r.Float64())
		m := d1col.Mycielski(g)
		if d1col.ChromaticNumber(m) != d1col.ChromaticNumber(g)+1 {
			t.Fatalf("chi(M(G)) != chi(G) + 1")
		}
		want := omega(g)
		if g.M() == 0 {
			want = 2 // the edges v'w
		}
		if omega(m) != want {
			t.Fatalf("omega(M(G)) = %d, omega(G) = %d", omega(m), omega(g))
		}
	}
}

func omega(g *graphs.Graph) int {
	n := g.N()
	best := 0
	for s := uint(1); s < 1<<n; s++ {
		ok := true
		for u := 0; u < n && ok; u++ {
			for v := u + 1; v < n && ok; v++ {
				if s>>u&1 == 1 && s>>v&1 == 1 && !g.HasEdge(u, v) {
					ok = false
				}
			}
		}
		if ok {
			best = max(best, bits.OnesCount(s))
		}
	}
	return best
}

func TestGirth(t *testing.T) {
	cases := []struct {
		g    *graphs.Graph
		want int
	}{
		{graphs.Path(6), 0}, {graphs.Cycle(7), 7}, {graphs.Complete(4), 3}, {graphs.Petersen(), 5},
		{graphs.Hypercube(3), 4}, {graphs.CompleteBipartite(3, 3), 4},
	}
	for _, c := range cases {
		if got := Girth(c.g); got != c.want {
			t.Fatalf("girth %d, want %d", got, c.want)
		}
	}
}

// countColorings counts the proper colorings of g with k colors.
func countColorings(g *graphs.Graph, k int) int64 {
	n := g.N()
	c := make([]int, n)
	var rec func(v int) int64
	rec = func(v int) int64 {
		if v == n {
			return 1
		}
		var s int64
		for x := 0; x < k; x++ {
			ok := true
			for _, w := range g.Neighbors(v) {
				if w < v && c[w] == x {
					ok = false
				}
			}
			if ok {
				c[v] = x
				s += rec(v + 1)
			}
		}
		return s
	}
	return rec(0)
}

func TestChromaticPolynomial(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 200; trial++ {
		g := random(r, 1+r.Intn(7), r.Float64())
		p := ChromaticPolynomial(g)
		for k := 0; k <= 5; k++ {
			if got := Eval(p, int64(k)); got.Int64() != countColorings(g, k) {
				t.Fatalf("P(%d) = %v, want %d", k, got, countColorings(g, k))
			}
		}
		n := g.N()
		if p[n].Int64() != 1 || p[n-1].Int64() != -int64(g.M()) || p[0].Sign() != 0 {
			t.Fatalf("leading coefficients wrong: %v", p)
		}
		for i := 1; i <= n; i++ {
			if s := p[i].Sign(); s != 0 && (s > 0) != ((n-i)%2 == 0) {
				t.Fatalf("sign of the coefficient of k^%d wrong: %v", i, p)
			}
		}
	}
	for n := 1; n <= 9; n++ { // paths are trees: k (k-1)^(n-1)
		p := ChromaticPolynomial(graphs.Path(n))
		for k := int64(0); k <= 6; k++ {
			want := new(big.Int).Exp(big.NewInt(k-1), big.NewInt(int64(n-1)), nil)
			want.Mul(want, big.NewInt(k))
			if Eval(p, k).Cmp(want) != 0 {
				t.Fatalf("P(P_%d, %d) wrong", n, k)
			}
		}
	}
	for n := 3; n <= 10; n++ { // cycles: (k-1)^n + (-1)^n (k-1)
		p := ChromaticPolynomial(graphs.Cycle(n))
		for k := int64(0); k <= 6; k++ {
			want := new(big.Int).Exp(big.NewInt(k-1), big.NewInt(int64(n)), nil)
			sign := int64(1 - 2*(n%2))
			want.Add(want, big.NewInt(sign*(k-1)))
			if Eval(p, k).Cmp(want) != 0 {
				t.Fatalf("P(C_%d, %d) wrong", n, k)
			}
		}
	}
	pet := ChromaticPolynomial(graphs.Petersen())
	if Eval(pet, 2).Sign() != 0 || Eval(pet, 3).Int64() != 120 {
		t.Fatalf("Petersen P(2) = %v, P(3) = %v", Eval(pet, 2), Eval(pet, 3))
	}
}

// bruteChordal decides chordality by removing simplicial vertices for as long as possible.
func bruteChordal(g *graphs.Graph) bool {
	n := g.N()
	left := make([]bool, n)
	for v := range left {
		left[v] = true
	}
	for removed := 0; removed < n; removed++ {
		found := false
		for v := 0; v < n && !found; v++ {
			if !left[v] {
				continue
			}
			simplicial := true
			nb := g.Neighbors(v)
			for i, a := range nb {
				for _, b := range nb[i+1:] {
					if left[a] && left[b] && !g.HasEdge(a, b) {
						simplicial = false
					}
				}
			}
			if simplicial {
				left[v] = false
				found = true
			}
		}
		if !found {
			return false
		}
	}
	return true
}

// randomChordal adds vertices one at a time, each joined to a clique of the graph so far.
func randomChordal(r *rand.Rand, n int) *graphs.Graph {
	g := graphs.New(n)
	for v := 1; v < n; v++ {
		var cl []int
		for _, u := range r.Perm(v) {
			ok := r.Intn(3) > 0
			for _, w := range cl {
				ok = ok && g.HasEdge(u, w)
			}
			if ok {
				cl = append(cl, u)
			}
		}
		for _, u := range cl {
			_ = g.AddEdge(u, v)
		}
	}
	// rename the vertices at random so that the order of the numbers is no help
	perm := r.Perm(n)
	h := graphs.New(n)
	for _, e := range g.Edges() {
		_ = h.AddEdge(perm[e[0]], perm[e[1]])
	}
	return h
}

// randomInterval returns the intersection graph of n random intervals.
func randomInterval(r *rand.Rand, n int) *graphs.Graph {
	lo, hi := make([]int, n), make([]int, n)
	for i := range lo {
		a, b := r.Intn(30), r.Intn(30)
		lo[i], hi[i] = min(a, b), max(a, b)
	}
	g := graphs.New(n)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			if lo[i] <= hi[j] && lo[j] <= hi[i] {
				_ = g.AddEdge(i, j)
			}
		}
	}
	return g
}

func TestChordal(t *testing.T) {
	for n := 4; n <= 9; n++ {
		if Chordal(graphs.Cycle(n)) {
			t.Fatalf("C_%d reported chordal", n)
		}
	}
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 600; trial++ {
		var g *graphs.Graph
		switch trial % 3 {
		case 0:
			g = randomChordal(r, 1+r.Intn(12))
		case 1:
			g = randomInterval(r, 1+r.Intn(12))
		default:
			g = random(r, 1+r.Intn(9), r.Float64())
		}
		want := bruteChordal(g)
		if trial%3 < 2 && !want {
			t.Fatalf("generator made a graph that is not chordal")
		}
		if Chordal(g) != want {
			t.Fatalf("Chordal = %v, want %v on %v", !want, want, g)
		}
		if want && g.N() <= 12 {
			c := ChordalColor(g)
			if !d1col.Proper(g, c) || d1col.Colors(c) != omega(g) {
				t.Fatalf("chordal coloring uses %d colors, omega %d", d1col.Colors(c), omega(g))
			}
		}
	}
}
