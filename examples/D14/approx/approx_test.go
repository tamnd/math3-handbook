package approx

import (
	"math"
	"math/bits"
	"math/rand/v2"
	"slices"
	"testing"
)

func near(a, b, e float64) bool { return math.Abs(a-b) <= e }

func total(x, chosen []int) int {
	sum := 0
	for _, i := range chosen {
		sum += x[i]
	}
	return sum
}

// largest tries all sets of items.
func largest(weights, values []int, capacity int) int {
	best := 0
	for s := range 1 << len(weights) {
		w, v := 0, 0
		for i := range weights {
			if s>>i&1 == 1 {
				w += weights[i]
				v += values[i]
			}
		}
		if w <= capacity {
			best = max(best, v)
		}
	}
	return best
}

func TestKnapsackExample(t *testing.T) {
	weights, values := []int{3, 4, 5, 6}, []int{297, 401, 498, 612}
	if scale := 0.5 * 612 / 4; scale != 76.5 {
		t.Errorf("scale %v", scale)
	}
	rounded := []int{3, 5, 6, 8}
	for i, v := range values {
		if v*2*4/612 != rounded[i] {
			t.Errorf("value %d is rounded to %d, want %d", v, v*2*4/612, rounded[i])
		}
	}
	if chosen := Best(weights, rounded, 10); total(rounded, chosen) != 13 {
		t.Errorf("rounded value %d, want 13", total(rounded, chosen))
	}
	chosen := Scheme(weights, values, 10, 1, 2)
	slices.Sort(chosen)
	if !slices.Equal(chosen, []int{1, 3}) || total(values, chosen) != 1013 || largest(weights, values, 10) != 1013 {
		t.Errorf("items %v with the value %d", chosen, total(values, chosen))
	}
}

func TestKnapsackRandom(t *testing.T) {
	rng := rand.New(rand.NewPCG(12, 1))
	for range 2000 {
		n := rng.IntN(9)
		weights, values := make([]int, n), make([]int, n)
		for i := range weights {
			weights[i], values[i] = 1+rng.IntN(12), rng.IntN(60)
		}
		capacity, a := rng.IntN(30), 1+rng.IntN(9)
		opt := largest(weights, values, capacity)
		if got := total(values, Best(weights, values, capacity)); got != opt {
			t.Fatalf("Best finds %d, want %d", got, opt)
		}
		chosen := Scheme(weights, values, capacity, a, 10)
		if total(weights, chosen) > capacity || 10*total(values, chosen) < (10-a)*opt {
			t.Fatalf("Scheme finds %d of %d with a = %d", total(values, chosen), opt, a)
		}
	}
	if Scheme([]int{5}, []int{7}, 4, 1, 2) != nil || Scheme([]int{1}, []int{0}, 4, 1, 2) != nil {
		t.Error("no item fits, or all values are 0: want no items")
	}
}

func TestEightClauses(t *testing.T) {
	for w := range 8 {
		good := 0
		for signs := range 8 {
			if w^signs != 0 { // the clause is violated by one assignment only
				good++
			}
		}
		if good != 7 {
			t.Errorf("assignment %d satisfies %d clauses, want 7", w, good)
		}
	}
}

// neighbours has the eight neighbours of (x, y) in the graph of Section 5.8.
func neighbours(x, y, n int) [8][2]int {
	m := func(a int) int { return ((a % n) + n) % n }
	return [8][2]int{
		{m(x + 2*y), y}, {m(x - 2*y), y}, {m(x + 2*y + 1), y}, {m(x - 2*y - 1), y},
		{x, m(y + 2*x)}, {x, m(y - 2*x)}, {x, m(y + 2*x + 1)}, {x, m(y - 2*x - 1)},
	}
}

// stay counts the walks of t steps that never leave the set.
func stay(n, t int, inside func(x, y int) bool) int {
	count := make(map[[2]int]int)
	for v := range n * n {
		if inside(v/n, v%n) {
			count[[2]int{v / n, v % n}] = 1
		}
	}
	for range t {
		next := make(map[[2]int]int)
		for v := range count {
			for _, w := range neighbours(v[0], v[1], n) {
				next[v] += count[w]
			}
		}
		count = next
	}
	sum := 0
	for _, c := range count {
		sum += c
	}
	return sum
}

func TestWalk(t *testing.T) {
	inside := func(x, y int) bool { return x != 0 && y != 0 }
	for k, want := range []int{4, 20, 102, 524} {
		if got := stay(3, k, inside); got != want {
			t.Errorf("%d walks of %d steps stay in S, want %d", got, k, want)
		}
	}
	share := 524.0 / (9 * 8 * 8 * 8)
	density, rate := 4.0/9, 4.606/8 // the eigenvalue 4.606 is computed in Section 5.8
	bound := density * math.Pow(density+rate*(1-density), 3)
	if !near(share, 0.1137, 5e-5) || !near(bound, 0.1984, 5e-5) || !near(math.Pow(density, 4), 0.0390, 5e-5) {
		t.Errorf("share %.5f, bound %.5f, independent %.5f", share, bound, math.Pow(density, 4))
	}
}

func TestQuotient(t *testing.T) {
	angle, value := Quotient()
	if !near(angle, 2.3311223704, 1e-10) || !near(angle*180/math.Pi, 133.5635, 5e-5) || !near(value, 0.8785672058, 5e-11) {
		t.Errorf("angle %.10f, value %.10f", angle, value)
	}
	if low := 2.3311223; math.Tan(low/2) >= low || 2/(math.Pi*math.Sin(low)) <= 0.878567 {
		t.Error("the bound in the text needs a smaller interval")
	}
	for i := 1; i <= 200000; i++ {
		x := math.Pi * float64(i) / 200000
		if x/math.Pi < value*(1-math.Cos(x))/2-1e-15 {
			t.Fatalf("the angle %v gives a smaller quotient", x)
		}
	}
}

func cycle(n int) Graph {
	g := Graph{N: n}
	for v := range n {
		g.Edges = append(g.Edges, Edge{v, (v + 1) % n, 1})
	}
	return g
}

func complete(n int) Graph {
	g := Graph{N: n}
	for v := range n {
		for u := range v {
			g.Edges = append(g.Edges, Edge{u, v, 1})
		}
	}
	return g
}

func petersen() Graph {
	g := Graph{N: 10}
	for v := range 5 {
		g.Edges = append(g.Edges, Edge{v, (v + 1) % 5, 1}, Edge{v, v + 5, 1}, Edge{v + 5, (v+2)%5 + 5, 1})
	}
	return g
}

func TestVectors(t *testing.T) {
	rng := rand.New(rand.NewPCG(12, 8))
	odd := func(n int) float64 { return float64(n) / 2 * (1 + math.Cos(math.Pi/float64(n))) }
	for _, c := range []struct {
		name       string
		g          Graph
		cut, value float64
	}{
		{"cycle 3", cycle(3), 2, 2.25}, {"cycle 5", cycle(5), 4, odd(5)}, {"cycle 7", cycle(7), 6, odd(7)},
		{"cycle 9", cycle(9), 8, odd(9)}, {"complete 4", complete(4), 4, 4}, {"complete 5", complete(5), 6, 6.25},
		{"complete 6", complete(6), 9, 9}, {"Petersen", petersen(), 12, 12.5},
	} {
		x := c.g.Vectors(c.g.N, 5000, rng)
		if c.g.MaxCut() != c.cut || !near(c.g.Value(x), c.value, 1e-6) {
			t.Errorf("%s: largest cut %v, value %v", c.name, c.g.MaxCut(), c.g.Value(x))
		}
		mean, sample := 0.0, 0.0
		for _, e := range c.g.Edges {
			mean += e.W * math.Acos(max(-1, dot(x[e.U], x[e.V]))) / math.Pi
		}
		for range 10000 {
			sample += c.g.Weight(Round(x, Direction(c.g.N, rng))) / 10000
		}
		t.Logf("%-11s vectors %.4f, largest cut %v, mean of the planes %.3f, sample %.3f", c.name, c.value, c.cut, mean, sample)
		if mean < 0.878567*c.value || !near(mean, sample, 0.05) {
			t.Errorf("%s: the expected cut is %v, the mean of the sample %v", c.name, mean, sample)
		}
	}
	x := cycle(5).Vectors(5, 5000, rng)
	if !near(odd(5), 4.5225, 5e-5) || !near(4/odd(5), 0.88446, 5e-6) || !near(math.Acos(dot(x[0], x[1])), 0.8*math.Pi, 1e-6) {
		t.Errorf("cycle 5: value %v, angle %v", odd(5), math.Acos(dot(x[0], x[1])))
	}
	for range 1000 {
		if w := cycle(5).Weight(Round(x, Direction(5, rng))); w != 4 {
			t.Fatalf("a plane cuts %v edges of the cycle, want 4", w)
		}
	}
}

func TestGames(t *testing.T) {
	two := Game{Left: 2, Right: 1, A: 1, B: 2, Edges: []Arrow{{0, 0, []int{0}}, {1, 0, []int{1}}}}
	id, flip := []int{0, 1}, []int{1, 0}
	square := Game{Left: 2, Right: 2, A: 2, B: 2, Edges: []Arrow{{0, 0, id}, {0, 1, id}, {1, 0, id}, {1, 1, flip}}}
	for _, c := range []struct {
		name string
		g    Game
		want int
	}{{"two edges", two, 1}, {"two edges, squared", two.Square(), 1}, {"four edges", square, 3}, {"four edges, squared", square.Square(), 10}} {
		if most, _, _ := c.g.Best(); most != c.want {
			t.Errorf("%s: %d edges, want %d", c.name, most, c.want)
		}
	}
	if points, sets := two.Cover(); points != 16 || len(sets) != 6 || leastCover(points, sets) != 6 {
		t.Errorf("%d points, %d sets, least cover %d", points, len(sets), leastCover(points, sets))
	}
	// the two maps are equal now: the game has the value 1, and one set for each copy is enough
	two.Edges[1].Map = []int{0}
	if points, sets := two.Cover(); points != 16 || leastCover(points, sets) != 4 {
		t.Errorf("least cover %d, want 4", leastCover(points, sets))
	}
}

func leastCover(points int, sets [][]int) int {
	least := len(sets) + 1
	for s := range 1 << len(sets) {
		if bits.OnesCount(uint(s)) >= least {
			continue
		}
		seen, n := make([]bool, points), 0
		for i, set := range sets {
			if s>>i&1 == 0 {
				continue
			}
			for _, p := range set {
				if !seen[p] {
					seen[p] = true
					n++
				}
			}
		}
		if n == points {
			least = bits.OnesCount(uint(s))
		}
	}
	return least
}

// TestSetSystem checks the eight subsets of three elements: sets without an opposite pair never cover.
func TestSetSystem(t *testing.T) {
	for f := range 27 { // for each i: no set, the set C_i, or its complement
		covered := 0
		for x := range 8 {
			for i, r := 0, f; i < 3; i, r = i+1, r/3 {
				if r%3 == 1 && x>>i&1 == 1 || r%3 == 2 && x>>i&1 == 0 {
					covered |= 1 << x
				}
			}
		}
		if covered == 255 {
			t.Errorf("the family %d covers", f)
		}
	}
}

// best is the largest cut of g with fixed sides of the first k vertices.
func best(g Graph, fixed, k int) float64 {
	most, side := 0.0, make([]bool, g.N)
	for s := range 1 << (g.N - k) {
		for v := range side {
			side[v] = (fixed|s<<k)>>v&1 == 1
		}
		most = max(most, g.Weight(side))
	}
	return most
}

// TestCutGadgets checks the two graphs for an equation x + y + z = b. The vertices 0 to 3 are the
// zero and the three variables.
func TestCutGadgets(t *testing.T) {
	even, odd := Graph{N: 12}, Graph{N: 5}
	for v := range 4 {
		even.Edges = append(even.Edges, Edge{v, 4 + v, 1}, Edge{4 + v, 8 + v, 1})
		odd.Edges = append(odd.Edges, Edge{v, 4, 4})
		for u := range 4 {
			if u != v {
				even.Edges = append(even.Edges, Edge{u, 8 + v, 1})
			}
			if u < v {
				odd.Edges = append(odd.Edges, Edge{u, v, 2})
			}
		}
	}
	if len(even.Edges) != 20 {
		t.Errorf("%d edges, want 20", len(even.Edges))
	}
	for s := range 16 {
		b := float64(bits.OnesCount(uint(s)) % 2)
		if e, o := best(even, s, 4), best(odd, s, 4); e != 16-2*b || o != 16+2*b {
			t.Errorf("sides %04b: %v and %v", s, e, o)
		}
	}
}

// TestCutReduction checks the graph for MAX-CUT that belongs to a graph and its independent sets.
func TestCutReduction(t *testing.T) {
	for n := 1; n <= 5; n++ {
		for code := range 1 << (n * (n - 1) / 2) {
			h, degree, i := Graph{N: n + 2}, make([]int, n), 0
			for v := range n {
				for u := range v {
					if code>>i&1 == 1 {
						h.Edges = append(h.Edges, Edge{u, v, 1})
						degree[u]++
						degree[v]++
					}
					i++
				}
			}
			independent := 0
			for s := range 1 << n {
				ok := true
				for _, e := range h.Edges {
					ok = ok && s>>e.U&1+s>>e.V&1 < 2
				}
				if ok {
					independent = max(independent, bits.OnesCount(uint(s)))
				}
			}
			excess := 0
			for v, d := range degree {
				if d < 2 {
					h.Edges = append(h.Edges, Edge{n, v, float64(2 - d)})
				} else {
					h.Edges = append(h.Edges, Edge{n + 1, v, float64(d - 2)})
					excess += d - 2
				}
			}
			h.Edges = append(h.Edges, Edge{n, n + 1, float64(excess)})
			if got := h.MaxCut(); got != float64(2*excess+2*independent) {
				t.Fatalf("n = %d, code %d: cut %v, independent set %d", n, code, got, independent)
			}
			// Each edge becomes a path with two new vertices. The number of sides limits the size.
			paths, edges := Graph{N: h.N}, 0
			for _, e := range h.Edges {
				for range int(e.W) {
					p, q := paths.N, paths.N+1
					paths.Edges = append(paths.Edges, Edge{e.U, p, 1}, Edge{p, q, 1}, Edge{q, e.V, 1})
					paths.N += 2
					edges++
				}
			}
			if paths.N <= 20 && paths.MaxCut() != h.MaxCut()+float64(2*edges) {
				t.Fatalf("n = %d, code %d: the paths change the cut", n, code)
			}
		}
	}
}

// TestTwoLiterals checks the ten clauses with at most two literals for one clause with three.
func TestTwoLiterals(t *testing.T) {
	for s := range 8 {
		x := [3]int{s & 1, s >> 1 & 1, s >> 2 & 1}
		most := 0
		for w := range 2 {
			good := w
			for i := range 3 {
				j := (i + 1) % 3
				good += x[i] + (1 - x[i]*x[j]) + max(x[i], 1-w)
			}
			most = max(most, good)
		}
		want := 7
		if s == 0 {
			want = 6
		}
		if most != want {
			t.Errorf("values %v: %d clauses, want %d", x, most, want)
		}
	}
}
