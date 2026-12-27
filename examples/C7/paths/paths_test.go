package paths

import (
	"fmt"
	"math/rand/v2"
	"reflect"
	"testing"
)

const (
	townA = 0
	townG = 6
)

func random(rng *rand.Rand, n, m, low, high int) Digraph {
	d := Digraph{N: n}
	for range m {
		d.Arcs = append(d.Arcs, Arc{rng.IntN(n), rng.IntN(n), low + rng.IntN(high-low+1)})
	}
	return d
}

// cheapestPath tries all paths from s to t.
func cheapestPath(d Digraph, s, t int) int {
	best := None
	on := make([]bool, d.N)
	var rec func(v, cost int)
	rec = func(v, cost int) {
		if v == t {
			best = min(best, cost)
			return
		}
		on[v] = true
		for _, a := range d.Arcs {
			if a.From == v && !on[a.To] {
				rec(a.To, cost+a.Cost)
			}
		}
		on[v] = false
	}
	rec(s, 0)
	return best
}

func word(vs []int) string {
	s := ""
	for _, v := range vs {
		s += Names[v : v+1]
	}
	return s
}

func TestMap(t *testing.T) {
	d := TwoWays(8, Roads())
	zero := make([]int, 8)
	r := Search(d, townA, townG, zero)
	if fmt.Sprint(r.Dist) != "[0 5 6 11 9 11 15 5]" || len(r.Finished) != 8 {
		t.Error(r.Dist, word(r.Finished))
	}
	back := Search(d, townG, townA, zero)
	if fmt.Sprint(back.Dist) != "[15 12 9 4 8 6 0 12]" {
		t.Error(back.Dist)
	}
	guess := make([]int, 8)
	for v := range guess {
		guess[v] = Along(Places[v], Places[townG])
	}
	if fmt.Sprint(guess) != "[15 10 9 4 6 6 0 10]" {
		t.Error(guess)
	}
	g := Search(d, townA, townG, guess)
	if word(g.Finished) != "ACDG" || g.Dist[townG] != 15 || g.Dist[4] != 15 || g.Dist[5] != 11 {
		t.Error(word(g.Finished), g.Dist)
	}
	for _, c := range []struct {
		r     Result
		guess []int
	}{{r, zero}, {g, guess}} {
		if err := CheckPath(d, townA, townG, c.r.Path(d, townG), c.r.Potential(townG, c.guess)); err != nil {
			t.Error(err)
		}
	}
	// the 15 cuts of Section 3.3
	got := ""
	for _, c := range Layers(r.Potential(townG, zero), townG) {
		got += fmt.Sprintf("%d %s ", c.Times, word(c.Set))
	}
	if got != "5 A 1 ABH 3 ABCH 2 ABCEH 4 ABCDEFH " {
		t.Error(got)
	}
}

func TestGrid(t *testing.T) {
	const w, h = 26, 13
	d := Grid(w, h, Wall)
	at := func(x, y int) int { return x + w*y }
	s, end := at(6, 6), at(20, 6)
	guesses := map[string]func(dx, dy int) int{
		"zero":   func(dx, dy int) int { return 0 },
		"larger": func(dx, dy int) int { return max(dx, dy) },
		"sum":    func(dx, dy int) int { return dx + dy },
	}
	for name, want := range map[string]int{"zero": 284, "larger": 175, "sum": 74} {
		guess := make([]int, d.N)
		for v := range guess {
			x, y := v%w, v/w
			guess[v] = guesses[name](max(x-20, 20-x), max(y-6, 6-y))
		}
		r := Search(d, s, end, guess)
		if r.Dist[end] != 22 || len(r.Finished) != want {
			t.Error(name, r.Dist[end], len(r.Finished))
		}
		if err := CheckPath(d, s, end, r.Path(d, end), r.Potential(end, guess)); err != nil {
			t.Error(name, err)
		}
	}
	free := 0
	for v := range d.N {
		if !Wall(v%w, v/w) {
			free++
		}
	}
	if free != 325 {
		t.Error(free)
	}
}

func TestSearchRandom(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 1))
	found := 0
	for range 2000 {
		n := 2 + rng.IntN(5)
		// costs that are not negative, moved by a random potential: some costs are negative, and no cycle is
		d := random(rng, n, rng.IntN(3*n), 0, 9)
		move := make([]int, n)
		for v := range move {
			move[v] = rng.IntN(10)
		}
		for i, a := range d.Arcs {
			d.Arcs[i].Cost += move[a.To] - move[a.From]
		}
		pi := RandomPotential(d, 12, rng)
		guess := make([]int, n)
		for v := range guess {
			guess[v] = pi[n-1] - pi[v]
		}
		r := Search(d, 0, n-1, guess)
		if r.Dist[n-1] != cheapestPath(d, 0, n-1) {
			t.Fatal(d, r)
		}
		if r.Dist[n-1] == None {
			continue
		}
		found++
		if err := CheckPath(d, 0, n-1, r.Path(d, n-1), r.Potential(n-1, guess)); err != nil {
			t.Fatal(err)
		}
	}
	if found < 500 {
		t.Error(found)
	}
}

func TestLayersRandom(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 2))
	for range 1000 {
		n := 2 + rng.IntN(5)
		d := random(rng, n, 3*n, 0, 6)
		zero := make([]int, n)
		r := Search(d, 0, n-1, zero)
		if r.Dist[n-1] == None {
			continue
		}
		used, total := make([]int, len(d.Arcs)), 0
		for _, c := range Layers(r.Potential(n-1, zero), n-1) {
			in := map[int]bool{}
			for _, v := range c.Set {
				in[v] = true
			}
			if !in[0] || in[n-1] {
				t.Fatal(c)
			}
			total += c.Times
			for i, a := range d.Arcs {
				if in[a.From] && !in[a.To] {
					used[i] += c.Times
				}
			}
		}
		for i, a := range d.Arcs {
			if used[i] > a.Cost {
				t.Fatal(a, used[i])
			}
		}
		if total != r.Dist[n-1] {
			t.Fatal(total, r.Dist)
		}
	}
}

// The table of the exercise with four random potentials on the map, and the numbers of finished towns for 1000 of them.
func TestFourPotentials(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 3))
	d := TwoWays(8, Roads())
	var got []string
	count := make([]int, 9)
	for i := range 1000 {
		pi := RandomPotential(d, 40, rng)
		guess := make([]int, 8)
		for v := range guess {
			guess[v] = pi[townG] - pi[v]
		}
		r := Search(d, townA, townG, guess)
		if err := CheckPath(d, townA, townG, r.Path(d, townG), r.Potential(townG, guess)); err != nil || r.Dist[townG] != 15 {
			t.Error(r.Dist, err)
		}
		if i < 4 {
			got = append(got, fmt.Sprint(pi, word(r.Finished)))
		}
		count[len(r.Finished)]++
	}
	want := []string{
		"[16 15 11 16 15 16 20 11]ABEHCDG",
		"[7 6 1 6 7 6 7 3]ABEHCDFG",
		"[18 15 12 7 11 9 3 14]ABHCEFDG",
		"[1 6 5 7 10 9 3 6]ABEHCFDG",
	}
	if !reflect.DeepEqual(got, want) || fmt.Sprint(count) != "[0 0 0 0 24 33 135 364 444]" {
		t.Errorf("%q %v", got, count)
	}
}

// bestMean tries all cycles.
func bestMean(d Digraph) (int, int) {
	num, den := None, 1
	on := make([]bool, d.N)
	var rec func(s, v, cost, length int)
	rec = func(s, v, cost, length int) {
		on[v] = true
		for _, a := range d.Arcs {
			if a.From != v || a.To < s {
				continue
			}
			if a.To == s {
				if (cost+a.Cost)*den < num*(length+1) {
					num, den = cost+a.Cost, length+1
				}
			} else if !on[a.To] {
				rec(s, a.To, cost+a.Cost, length+1)
			}
		}
		on[v] = false
	}
	for s := range d.N {
		rec(s, s, 0, 0)
	}
	return num, den
}

func TestKarp(t *testing.T) {
	d := TwoCycles()
	cost, _ := Walks(d, 0)
	const x = None
	want := [][]int{{0, x, x, x, x}, {x, 1, x, 4, x}, {x, 6, 3, x, 5}, {x, x, 8, 4, x}, {x, 6, x, 9, 5}, {x, 11, 8, 7, 10}}
	if !reflect.DeepEqual(cost, want) {
		t.Error(cost)
	}
	m, ok := MeanCycle(d)
	if !ok || m.Cost != 3 || m.Len != 2 || CheckMean(d, m) != nil {
		t.Error(m, ok, CheckMean(d, m))
	}
	rng := rand.New(rand.NewPCG(3, 4))
	cycles := 0
	for range 2000 {
		n := 1 + rng.IntN(6)
		d := random(rng, n, rng.IntN(2*n+1), -9, 9)
		num, den := bestMean(d)
		m, ok := MeanCycle(d)
		if ok != (num != None) || ok && (m.Cost*den != num*m.Len || CheckMean(d, m) != nil) {
			t.Fatal(d, num, den, m, CheckMean(d, m))
		}
		if ok {
			cycles++
		}
	}
	if cycles < 500 {
		t.Error(cycles)
	}
}

func TestTree(t *testing.T) {
	// the roads of 4 km in the order BE, BH, DG, DE, EH, so that the sets form a tree that is not a chain
	roads := Roads()
	roads[2], roads[3] = roads[3], roads[2]
	tree := Kruskal(8, roads)
	if err := CheckTree(8, roads, tree); err != nil {
		t.Error(err)
	}
	got, cost := "", 0
	for i, s := range tree.Sets {
		e := roads[tree.Edges[i]]
		cost += e.Cost
		got += fmt.Sprintf("%s%s:%s%+d ", Names[e.U:e.U+1], Names[e.V:e.V+1], word(s.Set), s.Times)
	}
	if cost != 31 || got != "BE:BE+0 BH:BEH+0 DG:DG+0 DE:BDEGH-1 AB:ABDEGH+0 BC:ABCDEGH+0 CF:ABCDEFGH+5 " {
		t.Error(cost, got)
	}
	// the growth of the components: 31 = 4·7 + 1·3, and half of the sum of the numbers of components is 18
	phases := Growth(8, Roads())
	if len(phases) != 2 || len(phases[0].Parts) != 8 || phases[0].Time != 4 || len(phases[1].Parts) != 4 ||
		phases[1].Time != 1 {
		t.Error(phases)
	}
}

func TestTreeRandom(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 5))
	for range 1000 {
		n := 2 + rng.IntN(6)
		var edges, plus []Edge
		for v := 1; v < n; v++ { // a tree first, then more edges, some of them parallel
			edges = append(edges, Edge{rng.IntN(v), v, rng.IntN(15) - 5})
		}
		for range rng.IntN(2 * n) {
			if u, v := rng.IntN(n), rng.IntN(n); u != v {
				edges = append(edges, Edge{u, v, rng.IntN(15) - 5})
			}
		}
		if err := CheckTree(n, edges, Kruskal(n, edges)); err != nil {
			t.Fatal(edges, err)
		}
		for _, e := range edges {
			e.Cost += 5
			plus = append(plus, e)
		}
		cost, sum := 0, 0
		for _, i := range Kruskal(n, plus).Edges {
			cost += plus[i].Cost
		}
		used := make([]int, len(plus))
		for _, p := range Growth(n, plus) {
			sum += p.Time * (len(p.Parts) - 1)
			part := make([]int, n)
			for k, vs := range p.Parts {
				for _, v := range vs {
					part[v] = k
				}
			}
			for i, e := range plus {
				if part[e.U] != part[e.V] {
					used[i] += p.Time
				}
			}
		}
		for i, e := range plus {
			if used[i] > e.Cost {
				t.Fatal(e, used[i])
			}
		}
		if sum != cost {
			t.Fatal(sum, cost)
		}
	}
}

// The value of the cut relaxation on the map is 19: half of the shortest tour is feasible, and the radii 3 at A and F
// and 2 at the other towns, with a ring of width 1 around C and F, are a dual solution.
func TestCutRelaxation(t *testing.T) {
	tour := map[string]bool{"AB": true, "BC": true, "CF": true, "FG": true, "DG": true, "DE": true, "EH": true, "AH": true}
	twice := 0
	x := map[string]int{} // two times the vector x
	for _, e := range Roads() {
		if n := Names[e.U:e.U+1] + Names[e.V:e.V+1]; tour[n] {
			x[n] = 1
			twice += e.Cost
		}
	}
	if twice != 38 {
		t.Error(twice)
	}
	sets := map[int]int{}
	for v := range 8 {
		sets[1<<v] = 2
	}
	sets[1<<0], sets[1<<5], sets[1<<2|1<<5] = 3, 3, 1
	sum := 0
	for _, y := range sets {
		sum += y
	}
	if sum != 19 {
		t.Error(sum)
	}
	for _, e := range Roads() {
		y := 0
		for set, v := range sets {
			if set>>e.U&1 != set>>e.V&1 {
				y += v
			}
		}
		if y > e.Cost {
			t.Error(e, y)
		}
	}
	for set := 1; set < 255; set++ {
		k := 0
		for _, e := range Roads() {
			if set>>e.U&1 != set>>e.V&1 {
				k += x[Names[e.U:e.U+1]+Names[e.V:e.V+1]]
			}
		}
		if k < 2 {
			t.Error(set, k)
		}
	}
}

// cheapestArborescence tries all sets of one arc into each vertex except r.
func cheapestArborescence(d Digraph, r int) int {
	best := None
	from := make([]int, d.N)
	var rec func(v, cost int)
	rec = func(v, cost int) {
		if v == d.N {
			for u := range d.N {
				w := u
				for range d.N {
					if w != r {
						w = from[w]
					}
				}
				if w != r {
					return
				}
			}
			best = min(best, cost)
			return
		}
		if v == r {
			rec(v+1, cost)
			return
		}
		for _, a := range d.Arcs {
			if a.To == v && a.From != v {
				from[v] = a.From
				rec(v+1, cost+a.Cost)
			}
		}
	}
	rec(0, 0)
	return best
}

func TestArborescence(t *testing.T) {
	d := FiveVertices()
	b, ok := Arborescence(d, 0)
	if !ok || CheckArborescence(d, 0, b) != nil || cheapestArborescence(d, 0) != 14 {
		t.Error(b, ok, CheckArborescence(d, 0, b))
	}
	if fmt.Sprint(b.Arcs) != "[1 4 5 6]" || fmt.Sprint(b.Cuts) != "[{[1] 3} {[2] 2} {[3] 1} {[4] 4} {[1 2 3] 4}]" {
		t.Error(b)
	}
	d.Arcs[7].Cost = 5 // the question at the end of Section 3.7
	b, _ = Arborescence(d, 0)
	if fmt.Sprint(b.Arcs) != "[1 4 5 6]" ||
		fmt.Sprint(b.Cuts) != "[{[1] 3} {[2] 2} {[3] 1} {[4] 4} {[1 2 3] 3} {[1 2 3 4] 1}]" {
		t.Error(b)
	}
	rng := rand.New(rand.NewPCG(3, 6))
	found := 0
	for i := range 3000 {
		n, low := 1+rng.IntN(6), 0
		if i%2 == 1 {
			low = -6
		}
		d := random(rng, n, rng.IntN(4*n+1), low, 9)
		r := rng.IntN(n)
		b, ok := Arborescence(d, r)
		best := cheapestArborescence(d, r)
		if ok != (best != None) {
			t.Fatal(d, r, b, best)
		}
		if !ok {
			continue
		}
		found++
		cost := 0
		for _, i := range b.Arcs {
			cost += d.Arcs[i].Cost
		}
		if err := CheckArborescence(d, r, b); err != nil || cost != best {
			t.Fatal(d, r, b, err, cost, best)
		}
	}
	if found < 1000 {
		t.Error(found)
	}
}

func TestDisjoint(t *testing.T) {
	d := FourVertices()
	trees, ok := Disjoint(d, 0, 2)
	if !ok || fmt.Sprint(trees) != "[[0 2 4] [1 3 5]]" {
		t.Error(trees, ok)
	}
	left := []bool{true, true, true, true, true, true}
	tight := 0
	for set := 2; set < 16; set += 2 {
		if entering(d, left, set) == 2 {
			tight++
		}
	}
	if tight != 5 {
		t.Error(tight)
	}
	rng := rand.New(rand.NewPCG(3, 7))
	found := 0
	for range 300 {
		n := 2 + rng.IntN(4)
		d := random(rng, n, 5*n, 0, 0)
		k, _ := Weakest(d, 0)
		trees, ok := Disjoint(d, 0, k)
		if _, more := Disjoint(d, 0, k+1); !ok || more || len(trees) != k {
			t.Fatal(d, k)
		}
		used := map[int]bool{}
		for _, tree := range trees {
			if err := CheckArborescence(d, 0, Branch{Arcs: tree}); err != nil {
				t.Fatal(err)
			}
			for _, i := range tree {
				if used[i] {
					t.Fatal("a common arc")
				}
				used[i] = true
			}
		}
		if k >= 2 {
			found++
		}
	}
	if found < 50 {
		t.Error(found)
	}
}

// CheckArborescence must refuse wrong certificates.
func TestCheckersRefuse(t *testing.T) {
	d := FiveVertices()
	b, _ := Arborescence(d, 0)
	b.Cuts[4].Times = 5
	if CheckArborescence(d, 0, b) == nil {
		t.Error("a wrong number was accepted")
	}
	roads := TwoWays(8, Roads())
	r := Search(roads, townA, townG, make([]int, 8))
	pi := r.Potential(townG, make([]int, 8))
	pi[townG]++
	if CheckPath(roads, townA, townG, r.Path(roads, townG), pi) == nil {
		t.Error("a wrong potential was accepted")
	}
	tree := Kruskal(8, Roads())
	tree.Edges[6] = 4 // the road EH closes the cycle B, E, H
	if CheckTree(8, Roads(), tree) == nil {
		t.Error("a tree with a cycle was accepted")
	}
	two := TwoCycles()
	m, _ := MeanCycle(two)
	m.Pi[0]--
	if CheckMean(two, m) == nil {
		t.Error("a wrong potential for the mean was accepted")
	}
}
