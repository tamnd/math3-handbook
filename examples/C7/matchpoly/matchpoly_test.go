package matchpoly

import (
	"math/big"
	"math/bits"
	"math/rand/v2"
	"reflect"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C7/flows"
	"github.com/tamnd/math3-handbook/examples/C7/matching"
	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// The players of Section 6.1: halves without the odd cut, and the right cost with it.
func TestPlayers(t *testing.T) {
	g := Prism()
	cost := []int64{1, 1, 1, 1, 1, 1, 10, 10, 10}
	rounds, _, err := Cheapest(g, cost)
	if err != nil || len(rounds) != 2 {
		t.Fatal(rounds, err)
	}
	if rounds[0].Cost.RatString() != "3" || Halves(rounds[0].X) != 6 || rounds[1].Cost.RatString() != "12" {
		t.Fatal(rounds)
	}
	p := g.PerfectMatchings()
	if len(p) != 4 || polyhedra.Dim(p) != 3 {
		t.Fatal(len(p))
	}
}

// The numbers of Sections 6.1 and 6.5, and the facets of PM(K₆) a second time from the points only.
func TestCompleteGraphs(t *testing.T) {
	p := Complete(4).PerfectMatchings()
	if len(p) != 3 || polyhedra.Dim(p) != 2 {
		t.Fatal("K4")
	}
	for _, c := range Complete(4).Candidates(p) {
		if c.Dim != 1 || c.Points != 2 || c.Set != nil {
			t.Fatal("K4", c)
		}
	}
	p = Complete(6).PerfectMatchings()
	if len(p) != 15 || polyhedra.Dim(p) != 9 {
		t.Fatal("K6")
	}
	edges, cuts := 0, 0
	for _, c := range Complete(6).Candidates(p) {
		switch {
		case c.Dim == 8 && c.Set == nil && c.Points == 12:
			edges++
		case c.Dim == 8 && c.Set != nil && c.Points == 9:
			cuts++
		}
	}
	if edges != 15 || cuts != 10 {
		t.Fatal(edges, cuts)
	}
	// The edges 01, 05, 15, 25, 35, 45 are determined by the nine others.
	var q [][]*big.Rat
	for _, x := range p {
		var y []*big.Rat
		for i, e := range Complete(6).Edges {
			if e[1] != 5 && e != [2]int{0, 1} {
				y = append(y, x[i])
			}
		}
		q = append(q, y)
	}
	if polyhedra.Dim(q) != 9 || len(polyhedra.Facets(q)) != 25 {
		t.Fatal("facets of the projection")
	}
	for n, want := range map[int]int{6: 25, 8: 84, 10: 291, 20: 262314} {
		if n*(n-1)/2+1<<(n-2)-n != want {
			t.Fatal(n)
		}
	}
}

func randomGraph(n, m int, rng *rand.Rand) Graph {
	g := Complete(n)
	rng.Shuffle(len(g.Edges), func(i, j int) { g.Edges[i], g.Edges[j] = g.Edges[j], g.Edges[i] })
	g.Edges = g.Edges[:min(m, len(g.Edges))]
	return g
}

// inside returns the number of the edges of g inside the set, and the size of a largest matching there.
func inside(g Graph, set int) (edges, size int) {
	h := Graph{N: g.N}
	for _, e := range g.Edges {
		if set>>e[0]&1 == 1 && set>>e[1]&1 == 1 {
			h.Edges = append(h.Edges, e)
		}
	}
	for _, x := range h.Matchings() {
		k := 0
		for _, a := range x {
			k += a.Sign()
		}
		size = max(size, k)
	}
	return len(h.Edges), size
}

// connected says if the vertices of the set are connected inside the set.
func connected(g Graph, set int) bool {
	reach := set & -set
	for range g.N {
		for _, e := range g.Edges {
			a, b := 1<<e[0], 1<<e[1]
			if set&a != 0 && set&b != 0 && reach&(a|b) != 0 {
				reach |= a | b
			}
		}
	}
	return reach == set
}

// The criterion of Pulleyblank and Edmonds counts the facets of the matching polytope.
func TestGeneralFacets(t *testing.T) {
	rng := rand.New(rand.NewPCG(6, 1))
	for range 40 {
		g := randomGraph(4+rng.IntN(3), 3+rng.IntN(4), rng)
		want := len(g.Edges)
		for v := range g.N {
			var next []int
			for _, e := range g.Edges {
				if e[0] == v || e[1] == v {
					next = append(next, e[0]+e[1]-v)
				}
			}
			slices.Sort(next)
			if len(next) >= 3 || len(next) == 2 && !slices.Contains(g.Edges, [2]int{next[0], next[1]}) {
				want++
			}
			if len(next) == 1 && next[0] > v {
				if k, _ := inside(Graph{g.N, g.Edges}, 1<<g.N-1); k > 0 && single(g, v, next[0]) {
					want++
				}
			}
		}
		for set := range 1 << g.N {
			k := bits.OnesCount(uint(set))
			if k < 3 || k%2 == 0 {
				continue
			}
			ok := connected(g, set)
			for v := range g.N {
				if set>>v&1 == 1 {
					_, size := inside(g, set&^(1<<v))
					ok = ok && size == (k-1)/2 && connected(g, set&^(1<<v))
				}
			}
			if ok {
				want++
			}
		}
		if got := len(polyhedra.Facets(g.Matchings())); got != want {
			t.Fatal(g, got, want)
		}
	}
}

// single says if the edge vw is a component of g.
func single(g Graph, v, w int) bool {
	k := 0
	for _, e := range g.Edges {
		if e[0] == v || e[1] == v || e[0] == w || e[1] == w {
			k++
		}
	}
	return k == 1
}

// Two perfect matchings are neighbors if and only if the union has one cycle with more than two edges.
func TestNeighbors(t *testing.T) {
	g := Complete(8)
	p := g.PerfectMatchings()
	if len(p) != 105 {
		t.Fatal(len(p))
	}
	x := p[0]
	near := 0
	for _, y := range p[1:] {
		// The smallest face with x and y has all z that are 0 where both are 0 and have one edge in each cut where
		// both have one.
		both := 0
		for _, z := range p {
			ok := true
			for i := range z {
				ok = ok && (z[i].Sign() == 0 || x[i].Sign()+y[i].Sign() > 0)
			}
			if ok {
				both++
			}
		}
		if both == 2 {
			near++
		}
	}
	if near != 12+32+48 { // one cycle of length 4, 6 or 8
		t.Fatal(near)
	}
}

func TestDecompose(t *testing.T) {
	m := func(q int64, rows ...[]int64) (a [][]*big.Rat) {
		for _, r := range rows {
			var b []*big.Rat
			for _, x := range r {
				b = append(b, big.NewRat(x, q))
			}
			a = append(a, b)
		}
		return a
	}
	cooks := Decompose(m(6, []int64{3, 2, 1}, []int64{0, 4, 2}, []int64{3, 0, 3}))
	weights := map[string][]int{"1/2": {0, 1, 2}, "1/3": {1, 2, 0}, "1/6": {2, 1, 0}}
	if len(cooks) != 3 {
		t.Fatal(cooks)
	}
	for _, c := range cooks {
		if !slices.Equal(c.Col, weights[c.Weight.RatString()]) {
			t.Fatal(c)
		}
	}
	if Decompose(m(2, []int64{1, 2}, []int64{1, 0})) != nil {
		t.Fatal("wrong sums")
	}
	rng := rand.New(rand.NewPCG(6, 2))
	for range 100 {
		n, k := 1+rng.IntN(6), 1+rng.IntN(12)
		rows := make([][]int64, n)
		for i := range rows {
			rows[i] = make([]int64, n)
		}
		total := int64(0)
		for range k {
			w := 1 + rng.Int64N(9)
			total += w
			for i, j := range rng.Perm(n) {
				rows[i][j] += w
			}
		}
		a := m(total, rows...)
		terms := Decompose(a)
		if len(terms) > n*n-n+1 {
			t.Fatal("too many", len(terms))
		}
		for _, c := range terms {
			for i, j := range c.Col {
				a[i][j].Sub(a[i][j], c.Weight)
			}
		}
		for _, r := range a {
			for _, x := range r {
				if x.Sign() != 0 {
					t.Fatal("not the matrix")
				}
			}
		}
	}
}

// The tree of Section 6.7, its odd cuts, and random graphs and sets T against all cuts.
func TestSmallestOddCut(t *testing.T) {
	all := []bool{true, true, true, true, true, true}
	tree, _ := flows.CutTree(6, Example())
	caps := map[[2]int]int{}
	odd := map[int]int{}
	for _, s := range Splits(6, tree, all) {
		caps[[2]int{min(s.Edge.U, s.Edge.V), max(s.Edge.U, s.Edge.V)}] = s.Edge.Cap
		if s.Odd {
			odd[s.Edge.Cap]++
		}
	}
	if !reflect.DeepEqual(caps, map[[2]int]int{{0, 1}: 10, {1, 2}: 4, {4, 5}: 4, {2, 4}: 8, {3, 5}: 10}) ||
		!reflect.DeepEqual(odd, map[int]int{8: 1, 10: 2}) {
		t.Fatal(caps, odd)
	}
	if s := SmallestOddCut(6, Example(), all); s.Edge.Cap != 8 || s.Side[0] != s.Side[1] || s.Side[0] != s.Side[2] ||
		s.Side[3] != s.Side[4] || s.Side[3] != s.Side[5] || s.Side[0] == s.Side[3] {
		t.Fatal(s)
	}
	if s := SmallestOddCut(6, Example(), []bool{true, false, false, false, false, true}); s.Edge.Cap != 4 {
		t.Fatal(s)
	}
	rng := rand.New(rand.NewPCG(6, 3))
	for range 300 {
		n := 2 + rng.IntN(7)
		edges := flows.RandomGraph(n, 0.6, 9, rng)
		inT := make([]bool, n)
		for _, v := range rng.Perm(n)[:2+2*rng.IntN(n/2)] {
			inT[v] = true
		}
		s := SmallestOddCut(n, edges, inT)
		best := -1
		flows.AllCuts(n, edges, func(side []bool, value int) {
			odd := false
			for v, in := range side {
				odd = odd != (in && inT[v])
			}
			if odd && (best < 0 || value < best) {
				best = value
			}
		})
		odd := false
		for v, in := range s.Side {
			odd = odd != (in && inT[v])
		}
		if s.Edge.Cap != best || flows.CutValue(edges, s.Side) != best || !odd {
			t.Fatal(n, edges, inT, s, best)
		}
	}
}

// blossomCost is the cost of a cheapest perfect matching from the program of Chapter 5.
func blossomCost(t *testing.T, g Graph, cost []int64) int64 {
	h := matching.Graph{N: g.N}
	for i, e := range g.Edges {
		h.Edges = append(h.Edges, matching.Edge{U: e[0], V: e[1], Cost: int(cost[i])})
	}
	m, d, _, _ := matching.Perfect(h)
	if err := matching.CheckPerfect(h, m, d); err != nil {
		t.Fatal(err)
	}
	sum := 0
	for _, e := range m {
		sum += h.Edges[e].Cost
	}
	return int64(sum)
}

// The loop and the algorithm of Chapter 5 find the same cost, on random graphs and for small costs with many ties.
func TestLoopAgainstBlossom(t *testing.T) {
	rng := rand.New(rand.NewPCG(6, 4))
	cuts := 0
	for k := range 60 {
		g := Complete(4 + 2*(k%5))
		cost := make([]int64, len(g.Edges))
		for i := range cost {
			cost[i] = rng.Int64N(int64(2 + k))
		}
		rounds, _, err := Cheapest(g, cost)
		if err != nil {
			t.Fatal(err)
		}
		last := rounds[len(rounds)-1]
		if Halves(last.X) != 0 || last.Cost.Cmp(big.NewRat(blossomCost(t, g, cost), 1)) != 0 {
			t.Fatal(g.N, cost, last)
		}
		for _, r := range rounds {
			cuts += r.Cuts
		}
	}
	if cuts == 0 {
		t.Fatal("no cut was needed")
	}
}

// The table of Section 6.9 and the solution of the exercise with 40 points.
func TestTables(t *testing.T) {
	type run struct {
		n           int
		seed        uint64
		first, last string
		cuts        []int
		halves      int
		pivots      int
	}
	for _, w := range []run{
		{10, 1, "1693", "1693", []int{0}, 0, 12},
		{20, 1, "1814", "1814", []int{0}, 0, 20},
		{30, 1, "1748", "1798", []int{2, 2, 0}, 6, 33},
		{40, 1, "3891/2", "2060", []int{2, 2, 2, 2, 0}, 6, 53},
		{60, 1, "4545/2", "2386", []int{4, 2, 2, 2, 0}, 12, 84},
		{40, 10, "4203/2", "2238", []int{4, 2, 0}, 12, 51},
		{40, 11, "3679/2", "2046", []int{4, 2, 2, 2, 0}, 12, 49},
		{40, 12, "4433/2", "2254", []int{4, 0}, 12, 47},
		{40, 13, "3947/2", "2029", []int{4, 1, 0}, 12, 51},
		{40, 14, "1950", "1973", []int{2, 0}, 6, 44},
		{40, 15, "4021/2", "2091", []int{2, 2, 2, 0}, 6, 54},
		{40, 19, "2203", "2203", []int{0}, 0, 37},
		{40, 20, "3657/2", "1945", []int{4, 3, 0}, 12, 55},
	} {
		_, c := Points(w.n, w.seed)
		rounds, pivots, err := Cheapest(Complete(w.n), c)
		if err != nil {
			t.Fatal(err)
		}
		var cuts []int
		for _, r := range rounds {
			cuts = append(cuts, r.Cuts)
		}
		last := rounds[len(rounds)-1]
		got := run{w.n, w.seed, rounds[0].Cost.RatString(), last.Cost.RatString(), cuts, Halves(rounds[0].X), pivots}
		if !reflect.DeepEqual(got, w) || Halves(last.X) != 0 {
			t.Error(got, w)
		}
		if last.Cost.Cmp(big.NewRat(blossomCost(t, Complete(w.n), c), 1)) != 0 {
			t.Error("not the cost of Chapter 5", w.n, w.seed)
		}
	}
}

func TestHexagon(t *testing.T) {
	s, a, b := Hexagon()
	if !reflect.DeepEqual(s, Mul(a, b)) {
		t.Fatal(Mul(a, b))
	}
	// The slack matrix belongs to the hexagon |s| ≤ 1, |s| + |t| ≤ 2 with its corners in order, up to a permutation.
	corner := [][2]int{{-1, -1}, {0, -2}, {1, -1}, {1, 1}, {0, 2}, {-1, 1}}
	side := [][3]int{{-1, -1, 2}, {1, -1, 2}, {1, 0, 1}, {1, 1, 2}, {-1, 1, 2}, {-1, 0, 1}} // as + bt ≤ c
	for i, r := range side {
		for j, p := range corner {
			d := r[2] - r[0]*p[0] - r[1]*p[1]
			if r[1] != 0 {
				if d%2 != 0 {
					t.Fatal("odd")
				}
				d /= 2 // the slanted sides have the slacks 0, 2, 4
			}
			if d != s[i][j] {
				t.Fatal(i, j, d, s[i][j])
			}
		}
	}
	// The five sides of the roof at the corners. All but the bottom have the unit 2.
	for j, p := range corner {
		z := 1 - max(p[0], -p[0])
		if got := []int{z, 1 + p[0] - z, 1 - p[0] - z, 1 + z + p[1], 1 + z - p[1]}; !slices.Equal(got,
			[]int{b[0][j], 2 * b[1][j], 2 * b[2][j], 2 * b[3][j], 2 * b[4][j]}) {
			t.Fatal(j, got)
		}
	}
}

func TestIsolated(t *testing.T) {
	if good, all := Isolated(Complete(4), 12); good != 2741508 || all != 2985984 {
		t.Fatal(good, all)
	}
}
