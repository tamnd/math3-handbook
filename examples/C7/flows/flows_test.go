package flows

import (
	"maps"
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

// carry returns the residual network of a flow.
func carry(d Network, flow []int) *Residual {
	r := NewResidual(d)
	for i, x := range flow {
		r.Push(2*i, x)
	}
	return r
}

// value checks that the residual network belongs to a flow from s to t and that the vertices reached from s form a cut
// of the same value. It returns the value.
func value(t *testing.T, r *Residual, s, x int) int {
	t.Helper()
	side := r.Reach(s)
	ex := Excess(r.Net, r.Flow())
	if !IsFlow(r.Net, r.Flow(), s, x) || side[x] || Leaving(r.Net, side) != ex[x] {
		t.Fatalf("no largest flow: %v", r.Flow())
	}
	return ex[x]
}

func TestThreeHeights(t *testing.T) {
	d := Four()
	want := []int{6, 5, 4}
	for i, side := range [][]bool{set(4, 0), set(4, 0, 1), set(4, 0, 1, 2)} {
		if got := Leaving(d, side); got != want[i] {
			t.Errorf("cut %v: %d, want %d", side, got, want[i])
		}
	}
	pi, sum := []int{0, 4, 7, 10}, 0 // in tenths
	for _, a := range d.Arcs {
		sum += a.Cap * max(0, pi[a.To]-pi[a.From])
	}
	if sum != 51 || 4*6+3*5+3*4 != 51 {
		t.Errorf("the fractional cut has the value %d/10", sum)
	}
}

func TestDecompose(t *testing.T) {
	d, flow := Mixed()
	parts := Decompose(d, flow, 0, 5)
	want := []Part{{[]int{3, 4, 2, 3}, 1}, {[]int{0, 1, 3, 5}, 2}, {[]int{0, 1, 4, 5}, 1}, {[]int{0, 2, 3, 5}, 1}}
	if !slices.EqualFunc(parts, want, func(p, q Part) bool { return p.Amount == q.Amount && slices.Equal(p.Vertices, q.Vertices) }) {
		t.Errorf("parts %v", parts)
	}
	rng := rand.New(rand.NewPCG(4, 1))
	for range 200 {
		d := RandomNetwork(8, 3, rng)
		r, _, _ := Dinitz(d, 0, 7)
		flow := r.Flow()
		sum := make([]int, 8*8)
		parts := Decompose(d, flow, 0, 7)
		if len(parts) > len(d.Arcs) {
			t.Fatal("too many parts")
		}
		for _, p := range parts {
			for i := 1; i < len(p.Vertices); i++ {
				sum[8*p.Vertices[i-1]+p.Vertices[i]] += p.Amount
			}
		}
		for i, a := range d.Arcs {
			sum[8*a.From+a.To] -= flow[i]
		}
		if slices.Max(sum) != 0 || slices.Min(sum) != 0 {
			t.Fatal("the parts do not add up to the flow")
		}
	}
}

func TestFourVertices(t *testing.T) {
	r := PushRelabel(Four(), 0, 3, Rule{})
	want := []Event{{1, -1, 1}, {1, 2, 2}, {1, 3, 1}, {1, -1, 5}, {1, 0, 1}, {2, -1, 1}, {2, 3, 3}, {2, -1, 5}, {2, 0, 1}}
	if !slices.Equal(r.Log, want) || !slices.Equal(r.Flow(), []int{3, 1, 2, 1, 3}) || !slices.Equal(r.Height, []int{4, 5, 5, 0}) {
		t.Errorf("steps %v, flow %v, heights %v", r.Log, r.Flow(), r.Height)
	}
	if value(t, r.Residual, 0, 3) != 4 || r.Count != (Counts{4, 3, 2}) {
		t.Errorf("counts %v", r.Count)
	}
}

func TestPushRelabelBounds(t *testing.T) {
	rng := rand.New(rand.NewPCG(4, 3))
	for range 300 {
		n := 4 + rng.IntN(8)
		d := RandomNetwork(n, 3, rng)
		m := len(d.Arcs)
		dz, _, _ := Dinitz(d, 0, n-1)
		want := value(t, dz, 0, n-1)
		for _, rule := range []Rule{{}, {Highest: true}, {Gaps: true}, {true, true}} {
			r := PushRelabel(d, 0, n-1, rule)
			if value(t, r.Residual, 0, n-1) != want || slices.Max(r.Height) > 2*n-1 {
				t.Fatal("wrong value or height")
			}
			if r.Count.Relabels > (n-2)*(2*n-1) || r.Count.Full > 2*n*m || r.Count.Other > 4*n*n*m {
				t.Fatalf("too many steps: %v", r.Count)
			}
		}
	}
}

// TestSteps checks the table of Section 4.9: sums over ten networks for each size.
func TestSteps(t *testing.T) {
	rng := rand.New(rand.NewPCG(4, 9))
	want := [2][4][5]int{
		{
			{37518, 114648, 112832, 26902, 25182}, {75977, 436741, 430644, 57687, 58131},
			{161733, 6726362, 6698917, 148906, 160709}, {322881, 18597587, 18520774, 310238, 360385},
		},
		{
			{33748, 57995, 54245, 21681, 15221}, {110415, 202561, 178181, 62895, 35310},
			{277203, 1493563, 1607523, 218743, 122957}, {933259, 3992700, 4155252, 531364, 256831},
		},
	}
	for kind := range 2 {
		for size, k := range []int{7, 10, 14, 20} {
			var seen [5]int
			for range 10 {
				d, s, x := RandomNetwork(k*k+2, 5, rng), k*k, k*k+1
				if kind == 1 {
					d = RandomGrid(k, rng)
				}
				r, _, _ := Dinitz(d, s, x)
				most := value(t, r, s, x)
				seen[0] += r.Seen
				for i, rule := range []Rule{{}, {Highest: true}, {Gaps: true}, {Highest: true, Gaps: true}} {
					r := PushRelabel(d, s, x, rule)
					if value(t, r.Residual, s, x) != most {
						t.Fatal("different values")
					}
					seen[i+1] += r.Seen
				}
			}
			if seen != want[kind][size] {
				t.Errorf("kind %d, %d vertices: %v", kind, k*k+2, seen)
			}
		}
	}
}

func TestTransport(t *testing.T) {
	d, plan := Transport()
	r := carry(d, plan)
	if !slices.Equal(Excess(d, plan), []int{-5, -4, 3, 2, 4}) || Total(d, plan) != 24 {
		t.Error("the first plan is wrong")
	}
	list := CancelMean(r)
	best := r.Flow()
	if len(list) != 1 || list[0].Cost != -2 || list[0].Amount != 1 || !slices.Equal(best, []int{3, 1, 1, 0, 1, 3}) || Total(d, best) != 22 {
		t.Errorf("cancelled %v, plan %v", list, best)
	}
	prices := []int{0, 2, 2, 3, 6}
	if !Proves(d, best, prices) || Proves(d, plan, prices) {
		t.Error("the prices do not prove the plan")
	}
	d.Arcs[5].Cap = 4 // one more unit on the road from Q to Z
	r = carry(d, best)
	CancelMean(r)
	if Total(d, r.Flow()) != 20 {
		t.Error("one more unit of capacity does not save 2")
	}
}

func TestSuccessive(t *testing.T) {
	d := Three()
	r, rounds := Successive(d, 0, 3, 9, nil)
	want := []Round{
		{[]int{0, 1, 2, 3}, 3, 2, []int{0, 1, 2, 3}},
		{[]int{0, 2, 3}, 4, 1, []int{0, 2, 3, 4}},
		{[]int{0, 2, 1, 3}, 6, 1, []int{0, 2, 3, 6}},
	}
	for i := range want {
		a, b := rounds[i], want[i]
		if !slices.Equal(a.Path, b.Path) || a.Cost != b.Cost || a.Amount != b.Amount || !slices.Equal(a.Potential, b.Potential) {
			t.Errorf("round %d: %v", i+1, a)
		}
	}
	if len(rounds) != 3 || !slices.Equal(r.Flow(), []int{2, 2, 1, 1, 3}) || Total(d, r.Flow()) != 16 {
		t.Errorf("flow %v", r.Flow())
	}
}

func TestAssign(t *testing.T) {
	job, pi, total := Assign(Jobs)
	if !slices.Equal(job, []int{2, 1, 0}) || !slices.Equal(pi, []int{1, 0, 0, 4, 2, 5, 0, 5}) || total != 10 {
		t.Errorf("jobs %v, potential %v, cost %d", job, pi, total)
	}
	for i, row := range Jobs {
		for j, c := range row {
			if pi[3+j]-pi[i] > c {
				t.Error("the potential is not feasible")
			}
		}
	}
	_, rounds := Successive(Bipartite(Jobs), 6, 7, 3, []int{0, 0, 0, 3, 1, 4, 0, 1})
	paths, costs := [][]int{{6, 0, 4, 7}, {6, 2, 3, 7}, {6, 1, 4, 0, 5, 7}}, []int{1, 4, 5}
	for i, r := range rounds {
		if !slices.Equal(r.Path, paths[i]) || r.Cost != costs[i] || r.Amount != 1 {
			t.Errorf("round %d: %v", i+1, r)
		}
	}
	rng := rand.New(rand.NewPCG(4, 5))
	for range 200 {
		n := 1 + rng.IntN(6)
		cost := make([][]int, n)
		for i := range cost {
			cost[i] = make([]int, n)
			for j := range cost[i] {
				cost[i][j] = rng.IntN(41) - 10
			}
		}
		_, _, total := Assign(cost)
		best := math.MaxInt
		var try func(i, sum int, used []bool)
		try = func(i, sum int, used []bool) {
			if i == n {
				best = min(best, sum)
				return
			}
			for j := range n {
				if !used[j] {
					used[j] = true
					try(i+1, sum+cost[i][j], used)
					used[j] = false
				}
			}
		}
		try(0, 0, make([]bool, n))
		if best != total {
			t.Fatalf("cost %d, want %d", total, best)
		}
	}
}

func TestRing(t *testing.T) {
	r := NewResidual(Ring())
	list := CancelMean(r)
	if len(list) != 2 || list[0].Cost != -3 || list[0].Amount != 2 || len(list[0].Vertices) != 4 ||
		list[1].Cost != -2 || list[1].Amount != 1 || len(list[1].Vertices) != 3 ||
		!slices.Equal(r.Flow(), []int{3, 3, 1, 2, 2}) || Total(Ring(), r.Flow()) != -8 {
		t.Errorf("cancelled %v, flow %v", list, r.Flow())
	}
}

// TestTwoMethods compares the two algorithms for flows of minimum cost on random networks.
func TestTwoMethods(t *testing.T) {
	rng := rand.New(rand.NewPCG(4, 6))
	for range 200 {
		n := 4 + rng.IntN(5)
		d := RandomNetwork(n, 3, rng)
		for i := range d.Arcs {
			d.Arcs[i].Cap = 1 + rng.IntN(9)
			d.Arcs[i].Cost = rng.IntN(20)
		}
		r, steps := Successive(d, 0, n-1, 1<<30, nil)
		value(t, r, 0, n-1)
		if len(steps) > 0 && !Proves(d, r.Flow(), steps[len(steps)-1].Potential) {
			t.Fatal("the potential does not prove the flow")
		}
		for i := 1; i < len(steps); i++ {
			if steps[i].Cost < steps[i-1].Cost {
				t.Fatal("the paths become cheaper")
			}
		}
		other, _, _ := Dinitz(d, 0, n-1)
		list := CancelMean(other)
		m := len(d.Arcs)
		if len(list) > m*m*int(math.Ceil(float64(n)*math.Log(2*float64(n)))) {
			t.Fatal("too many rounds")
		}
		for i := 1; i < len(list); i++ {
			a, b := list[i-1], list[i]
			if b.Cost*len(a.Vertices) < a.Cost*len(b.Vertices) {
				t.Fatal("the smallest mean falls")
			}
		}
		if Total(d, r.Flow()) != Total(d, other.Flow()) {
			t.Fatal("different costs")
		}
	}
}

func TestTownTree(t *testing.T) {
	roads := Roads()
	table := PairCuts(8, roads)
	tree, flows := CutTree(8, roads)
	want := []Edge{{0, 1, 7}, {0, 2, 6}, {2, 3, 3}, {1, 4, 9}, {3, 6, 4}, {5, 6, 5}, {1, 7, 11}}
	if !slices.Equal(tree, want) || flows != 7 {
		t.Errorf("tree %v with %d flows", tree, flows)
	}
	values := map[int]int{}
	for v := range 8 {
		for w := range v {
			values[table[v][w]]++
			r, _, _ := Dinitz(TwoWays(8, roads), v, w)
			if x := value(t, r, v, w); x != table[v][w] || OnPath(8, tree, v, w) != x {
				t.Errorf("%c%c: flow %d, table %d", Names[v], Names[w], x, table[v][w])
			}
		}
	}
	if !maps.Equal(values, map[int]int{3: 15, 4: 2, 5: 1, 6: 4, 7: 3, 9: 2, 11: 1}) {
		t.Errorf("values %v", values)
	}
}

func TestCutTree(t *testing.T) {
	rng := rand.New(rand.NewPCG(4, 7))
	for range 100 {
		n := 2 + rng.IntN(8)
		edges := RandomGraph(n, 0.5, 9, rng)
		table := PairCuts(n, edges)
		tree, flows := CutTree(n, edges)
		if len(tree) != n-1 || flows != n-1 {
			t.Fatal("wrong number of edges or flows")
		}
		for v := range n {
			for w := range v {
				if OnPath(n, tree, v, w) != table[v][w] {
					t.Fatal("wrong value")
				}
			}
		}
		for i, e := range tree { // the two parts without e are a smallest cut between the ends of e
			d := TwoWays(n, slices.Delete(slices.Clone(tree), i, i+1))
			if side := NewResidual(d).Reach(e.U); side[e.V] || CutValue(edges, side) != e.Cap {
				t.Fatal("wrong side")
			}
		}
		best, side, _ := StoerWagner(n, edges)
		low := Infinite
		for _, e := range tree {
			low = min(low, e.Cap)
		}
		if best != low || CutValue(edges, side) != best {
			t.Fatal("wrong smallest cut")
		}
	}
}

// TestRandomTrees is the program of the exercise on random graphs with ten vertices.
func TestRandomTrees(t *testing.T) {
	rng := rand.New(rand.NewPCG(4, 10))
	want := map[float64][2]int{0.2: {734, 6620}, 0.3: {868, 7127}, 0.5: {976, 7660}}
	for _, p := range []float64{0.2, 0.3, 0.5} {
		single, different, connected := 0, 0, 0
		for connected < 1000 {
			edges := RandomGraph(10, p, 9, rng)
			best, _, _ := StoerWagner(10, edges)
			if best == 0 {
				continue
			}
			connected++
			tree, _ := CutTree(10, edges)
			values, around := map[int]bool{}, make([]int, 10)
			for _, e := range tree {
				values[e.Cap] = true
			}
			different += len(values)
			for _, e := range edges {
				around[e.U] += e.Cap
				around[e.V] += e.Cap
			}
			if best == slices.Min(around) {
				single++
			}
		}
		if want[p] != [2]int{single, different} {
			t.Errorf("p = %v: %d, %d", p, single, different)
		}
	}
}

func TestStoerWagnerTowns(t *testing.T) {
	best, side, phases := StoerWagner(8, Roads())
	orders := []string{"ACBHEDGF", "ACBHEDG", "ACBHED", "ACBHE", "ACHB", "AHC", "AH"}
	values := []int{5, 4, 3, 10, 13, 7, 9}
	for i, p := range phases {
		s := ""
		for _, v := range p.Order {
			s += Names[v : v+1]
		}
		if s != orders[i] || p.Value != values[i] {
			t.Errorf("phase %d: %s %d", i+1, s, p.Value)
		}
	}
	if best != 3 || !slices.Equal(Members(side), []int{3, 5, 6}) {
		t.Errorf("smallest cut %d with %v", best, Members(side))
	}
}

func TestSmallestCutsOfCycles(t *testing.T) {
	for n := 3; n <= 10; n++ {
		count := 0
		AllCuts(n, Cycle(n), func(_ []bool, value int) {
			if value < 2 {
				t.Fatal("a cut with one edge")
			}
			if value == 2 {
				count++
			}
		})
		if count != n*(n-1)/2 {
			t.Errorf("the cycle with %d vertices has %d smallest cuts", n, count)
		}
	}
}

func TestContract(t *testing.T) {
	const runs = 100000
	rng := rand.New(rand.NewPCG(4, 8))
	for _, g := range []struct {
		name  string
		edges []Edge
		in    []bool
		want  int
	}{{"map", Roads(), set(8, 3, 5, 6), 27518}, {"cycle", Cycle(8), set(8, 0, 1, 2), 3519}} {
		hits := 0
		for range runs {
			class, _ := Contract(8, 2, g.edges, rng)
			same := true
			for v := range class {
				same = same && (class[v] == class[0]) == (g.in[v] == g.in[0])
			}
			if same {
				hits++
			}
		}
		if hits != g.want || float64(hits) < 0.95*runs/28 {
			t.Errorf("%s: %d of %d runs", g.name, hits, runs)
		}
	}
}
