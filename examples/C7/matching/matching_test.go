package matching

import (
	"fmt"
	"math/rand/v2"
	"reflect"
	"slices"
	"testing"
)

func random(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(7, seed)) }

// randomGraph returns a graph with at most n vertices, with parallel edges and costs from low to high.
func randomGraph(rng *rand.Rand, n, most, low, high int) Graph {
	g := Graph{N: rng.IntN(n + 1)}
	p := rng.Float64()
	for u := range g.N {
		for v := u + 1; v < g.N; v++ {
			for range 1 + rng.IntN(5)/4 {
				if rng.Float64() < p && len(g.Edges) < most {
					g.Edges = append(g.Edges, Edge{u, v, low + rng.IntN(high-low+1)})
				}
			}
		}
	}
	return g
}

func cost(g Graph, m []int) int {
	sum := 0
	for _, i := range m {
		sum += g.Edges[i].Cost
	}
	return sum
}

// matchings calls f with the size and the cost of each matching of g.
func matchings(g Graph, f func(size, cost int)) {
	hit := make([]bool, g.N)
	var try func(i, size, cost int)
	try = func(i, size, cost int) {
		if i == len(g.Edges) {
			f(size, cost)
			return
		}
		try(i+1, size, cost)
		if e := g.Edges[i]; !hit[e.U] && !hit[e.V] {
			hit[e.U], hit[e.V] = true, true
			try(i+1, size+1, cost+e.Cost)
			hit[e.U], hit[e.V] = false, false
		}
	}
	try(0, 0, 0)
}

func TestPerfectAndHeaviest(t *testing.T) {
	rng, expanded, none := random(1), 0, 0
	for k := range 4000 {
		g := randomGraph(rng, 8, 40, -9+10*(k%2), 20)
		best, heavy, large := None, 0, 0
		matchings(g, func(size, cost int) {
			if 2*size == g.N {
				best = min(best, cost)
			}
			heavy, large = max(heavy, cost), max(large, size)
		})
		m, d, barrier, log := Perfect(g)
		if best == None {
			none++
			if m != nil || CheckBarrier(g, barrier) != nil {
				t.Fatal(g, m, barrier)
			}
		} else if err := CheckPerfect(g, m, d); err != nil || cost(g, m) != best {
			t.Fatal(g, m, d, best, err)
		}
		phase := map[int]int{}
		for _, ev := range log {
			phase[ev.Phase]++
			if ev.Kind == "expand" {
				expanded++
			}
		}
		for _, rounds := range phase {
			if rounds > 3*g.N/2 {
				t.Fatal("too many rounds", g, rounds)
			}
		}
		h, dual := Heaviest(g)
		if err := CheckHeaviest(g, h, dual); err != nil || cost(g, h) != heavy {
			t.Fatal(g, h, dual, heavy, err)
		}
		mate, _ := Largest(g)
		size := 0
		for v, w := range mate {
			if w >= 0 && mate[w] != v {
				t.Fatal(g, mate)
			}
			if w >= 0 {
				size++
			}
		}
		if size != 2*large {
			t.Fatal(g, mate, large)
		}
	}
	if expanded < 20 || none < 100 {
		t.Fatal(expanded, none)
	}
}

func TestLaminar(t *testing.T) {
	rng := random(2)
	for range 30 {
		g, _ := RandomPoints(30, rng)
		m, d, _, _ := Perfect(g)
		if err := CheckPerfect(g, m, d); err != nil {
			t.Fatal(err)
		}
		for _, y := range d.Y { // the triangle inequality holds
			if y < 0 {
				t.Fatal("a negative number at a vertex", d.Y)
			}
		}
		for i, a := range d.Sets {
			for _, b := range d.Sets[:i] {
				in, both := map[int]bool{}, 0
				for _, v := range a.V {
					in[v] = true
				}
				for _, v := range b.V {
					if in[v] {
						both++
					}
				}
				if both != 0 && both != len(a.V) && both != len(b.V) {
					t.Fatal("the sets cross", a, b)
				}
			}
		}
	}
}

func TestHungarian(t *testing.T) {
	rng := random(3)
	for k := range 2000 {
		n := rng.IntN(6)
		c := make([][]int, n)
		g := Graph{N: 2 * n}
		for i := range c {
			for j := range n {
				x := rng.IntN(20) - 5
				if rng.IntN(4) < k%4 {
					x = None
				} else {
					g.Edges = append(g.Edges, Edge{i, n + j, x})
				}
				c[i] = append(c[i], x)
			}
		}
		best := None
		matchings(g, func(size, cost int) {
			if size == n {
				best = min(best, cost)
			}
		})
		job, u, v, hall, _ := Hungarian(c)
		if best == None {
			known := map[int]bool{}
			for _, i := range hall {
				for j := range n {
					if c[i][j] < None {
						known[j] = true
					}
				}
			}
			if job != nil || len(known) >= len(hall) {
				t.Fatal(c, job, hall)
			}
			continue
		}
		if err := CheckAssignment(c, job, u, v); err != nil {
			t.Fatal(c, job, u, v, err)
		}
		sum := 0
		for i, j := range job {
			sum += c[i][j]
		}
		if sum != best {
			t.Fatal(c, job, best)
		}
	}
}

func TestJoinsAndCovers(t *testing.T) {
	rng := random(4)
	for k := range 1500 {
		g := randomGraph(rng, 6, 9, -6+7*(k%2), 9)
		var set []int
		for v := range g.N {
			if rng.IntN(2) == 0 {
				set = append(set, v)
			}
		}
		join, cover := None, None
		for mask := range 1 << len(g.Edges) {
			var js []int
			covered := map[int]bool{}
			for i, e := range g.Edges {
				if mask>>i&1 == 1 {
					js = append(js, i)
					covered[e.U], covered[e.V] = true, true
				}
			}
			if fmt.Sprint(OddVertices(g, js)) == fmt.Sprint(set) {
				join = min(join, cost(g, js))
			}
			if len(covered) == g.N {
				cover = min(cover, cost(g, js))
			}
		}
		js, _, ok := TJoin(g, set)
		if ok != (join < None) || ok && (cost(g, js) != join || fmt.Sprint(OddVertices(g, js)) != fmt.Sprint(set)) {
			t.Fatal(g, set, js, join)
		}
		if cover < None {
			f := CheapestCover(g)
			covered := map[int]bool{}
			for _, i := range f {
				covered[g.Edges[i].U], covered[g.Edges[i].V] = true, true
			}
			if len(covered) != g.N || cost(g, f) != cover {
				t.Fatal(g, f, cover)
			}
		}
	}
}

// shortestWalk finds the length of a shortest closed walk through all edges by a search over the pairs of a vertex and the set
// of the used edges.
func shortestWalk(g Graph) int {
	full := 1<<len(g.Edges) - 1
	dist := make([]int, g.N<<len(g.Edges))
	for i := range dist {
		dist[i] = None
	}
	dist[0] = 0
	for changed := true; changed; {
		changed = false
		for s, d := range dist {
			if d == None {
				continue
			}
			v, mask := s%g.N, s/g.N
			for i, e := range g.Edges {
				if e.U == v || e.V == v {
					next := (mask|1<<i)*g.N + e.U + e.V - v
					if d+e.Cost < dist[next] {
						dist[next], changed = d+e.Cost, true
					}
				}
			}
		}
	}
	return dist[full*g.N]
}

func TestPostman(t *testing.T) {
	rng, tests := random(5), 0
	for tests < 200 {
		g := randomGraph(rng, 5, 7, 0, 9)
		if g.N == 0 || len(g.Edges) == 0 {
			continue
		}
		d, _ := Distances(g)
		if slices.Max(d[0]) >= None { // not connected
			continue
		}
		tests++
		walk, length := Postman(g, 0)
		if err := CheckWalk(g, 0, walk); err != nil || length != cost(g, walk) || length != shortestWalk(g) {
			t.Fatal(g, walk, length, shortestWalk(g), err)
		}
	}
}

// towns returns the complete graph of the eight towns with their distances.
func towns() Graph {
	d, _ := Distances(Roads())
	return Complete(d)
}

func names(g Graph, m []int) string {
	s := ""
	for i, e := range m {
		if i > 0 {
			s += " "
		}
		s += Names[g.Edges[e].U:g.Edges[e].U+1] + Names[g.Edges[e].V:g.Edges[e].V+1]
	}
	return s
}

// Section 5.1.
func TestTowns(t *testing.T) {
	g := towns()
	count := map[int]int{}
	pairings := 0
	matchings(g, func(size, cost int) {
		if size == 4 {
			pairings++
			count[cost]++
		}
	})
	if pairings != 105 || count[18] != 2 || count[17] != 0 {
		t.Fatal(pairings, count)
	}
	circles := Dual{Y: []int{6, 4, 4, 4, 4, 6, 4, 4}}
	find := func(pairs ...string) []int {
		var m []int
		for i := range g.Edges {
			for _, p := range pairs {
				if names(g, []int{i}) == p {
					m = append(m, i)
				}
			}
		}
		return m
	}
	for _, m := range [][]int{find("AB", "CF", "DG", "EH"), find("AH", "BE", "CF", "DG")} {
		if err := CheckPerfect(g, m, circles); err != nil {
			t.Fatal(err)
		}
	}
	m, d, _, _ := Perfect(g)
	t.Log(names(g, m), d)
	if err := CheckPerfect(g, m, d); err != nil || cost(g, m) != 18 {
		t.Fatal(m, d, err)
	}
	if f := CheapestCover(Roads()); cost(Roads(), f) != 18 {
		t.Fatal(f)
	}
}

// Section 5.2.
func TestTable(t *testing.T) {
	job, u, v, _, log := Hungarian(Table())
	if !reflect.DeepEqual(job, []int{0, 2, 3, 1}) || !reflect.DeepEqual(u, []int{3, 1, 2, 3}) ||
		!reflect.DeepEqual(v, []int{0, -2, 0, -1}) {
		t.Fatal(job, u, v)
	}
	want := []Change{{0, 0, 1, 0}, {1, 0, 2, 1}, {2, 0, 3, 2}, {3, 0, 1, 3}, {3, 1, 3, 0}, {3, 1, 0, 0}}
	if !reflect.DeepEqual(log, want) {
		t.Fatal(log)
	}
}

// Section 5.4.
func TestTwoTriangles(t *testing.T) {
	g := TwoTriangles()
	m, d, _, _ := Perfect(g)
	if err := CheckPerfect(g, m, d); err != nil || cost(g, m) != 12 {
		t.Fatal(m, d, err)
	}
	book := Dual{[]int{1, 1, 1, 1, 1, 1}, []Set{{[]int{0, 1, 2}, 18}}}
	if err := CheckPerfect(g, m, book); err != nil {
		t.Fatal(err)
	}
	t.Log(d)
}

// Section 5.5.
func TestNet(t *testing.T) {
	g := Net()
	m, d, _, log := Perfect(g)
	if err := CheckPerfect(g, m, d); err != nil || cost(g, m) != 17 {
		t.Fatal(m, d, err)
	}
	for _, ev := range log {
		t.Log(ev)
	}
	t.Log(d)
}

// Section 5.8.
func TestTownsPostman(t *testing.T) {
	g := Roads()
	var all []int
	for i := range g.Edges {
		all = append(all, i)
	}
	odd := OddVertices(g, all)
	join, pairs, _ := TJoin(g, odd)
	if !reflect.DeepEqual(odd, []int{0, 3, 4, 7}) || names(g, join) != "DE AH" || cost(g, join) != 9 {
		t.Fatal(odd, join)
	}
	walk, length := Postman(g, 0)
	if err := CheckWalk(g, 0, walk); err != nil || length != 66 || cost(g, all) != 57 {
		t.Fatal(walk, length, err)
	}
	t.Log(names(g, walk), pairs)
}

func TestExperiment(t *testing.T) {
	for _, n := range []int{20, 40, 80, 160} {
		g, _ := RandomPoints(n, random(uint64(n)))
		m, d, _, log := Perfect(g)
		if err := CheckPerfect(g, m, d); err != nil {
			t.Fatal(err)
		}
		kinds, moats, halves := map[string]int{}, 0, 0
		for _, ev := range log {
			kinds[ev.Kind]++
		}
		for _, s := range d.Sets {
			moats += s.Y
		}
		for _, y := range d.Y {
			halves += y % 2
		}
		t.Log(n, cost(g, m), len(log), kinds, len(d.Sets), moats, halves)
	}
	g, p := RandomPoints(30, random(30))
	m, d, _, log := Perfect(g)
	t.Log(p, cost(g, m), len(d.Sets), len(log), d)
}

func TestLargestWork(t *testing.T) {
	for _, n := range []int{50, 100, 200, 400} {
		rng := random(uint64(n))
		g := Graph{N: n}
		for u := range n {
			for v := u + 1; v < n; v++ {
				if rng.IntN(n) < 3 {
					g.Edges = append(g.Edges, Edge{u, v, 1})
				}
			}
		}
		mate, w := Largest(g)
		size := 0
		for _, x := range mate {
			if x >= 0 {
				size++
			}
		}
		t.Log(n, len(g.Edges), size/2, w)
	}
}

// Section 5.3: the path r a b c d e f g with one more edge bd, and the matching ab, cd, ef.
func TestBridge(t *testing.T) {
	g := Graph{N: 8}
	for v := range 7 {
		g.Edges = append(g.Edges, Edge{v, v + 1, 1})
	}
	g.Edges = append(g.Edges, Edge{2, 4, 1})
	mate := []int{-1, 2, 1, 4, 3, 6, 5, -1}
	adj := make([][]int, 8)
	for _, e := range g.Edges {
		adj[e.U], adj[e.V] = append(adj[e.U], e.V), append(adj[e.V], e.U)
	}
	var w Work
	ok := phase(adj, mate, &w)
	t.Log(ok, mate, w)
}
