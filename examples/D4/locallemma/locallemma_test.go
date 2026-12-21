package locallemma

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

// proper reports whether no edge is monochromatic under x, by counting the colors of each edge.
func proper(edges [][]int, x []int) bool {
	for _, f := range edges {
		ones := 0
		for _, v := range f {
			ones += x[v]
		}
		if ones == 0 || ones == len(f) {
			return false
		}
	}
	return true
}

// satisfied reports whether each clause has a true literal under x.
func satisfied(clauses [][]Literal, x []int) bool {
	for _, c := range clauses {
		ok := false
		for _, l := range c {
			if (l.Neg && x[l.Var] == 0) || (!l.Neg && x[l.Var] == 1) {
				ok = true
			}
		}
		if !ok {
			return false
		}
	}
	return true
}

func hypergraphEvents(edges [][]int) []Event {
	events := make([]Event, len(edges))
	for i, f := range edges {
		events[i] = Event{Vars: f}
	}
	return events
}

// symmetricWeights returns x = 1/(d+1) for each of m events, where d is the largest degree.
func symmetricWeights(m, d int) []float64 {
	x := make([]float64, m)
	for i := range x {
		x[i] = 1 / float64(d+1)
	}
	return x
}

func TestDependencyGraph(t *testing.T) {
	events := []Event{{Vars: []int{0, 1}}, {Vars: []int{1, 2}}, {Vars: []int{3}}, {Vars: []int{2, 0}}}
	got := DependencyGraph(4, events)
	want := [][]int{{1, 3}, {0, 3}, nil, {0, 1}}
	for i := range want {
		if !slices.Equal(got[i], want[i]) {
			t.Fatalf("event %d: neighbors %v, want %v", i, got[i], want[i])
		}
	}
	if MaxDegree(got) != 2 {
		t.Fatalf("max degree %d, want 2", MaxDegree(got))
	}
}

func TestMeanBound(t *testing.T) {
	// With x = 1/(d+1) for all m events, the bound is m/d.
	for _, c := range []struct{ m, d int }{{10, 1}, {150, 40}, {7, 6}} {
		b := MeanBound(symmetricWeights(c.m, c.d))
		if math.Abs(b-float64(c.m)/float64(c.d)) > 1e-9 {
			t.Fatalf("m = %d, d = %d: bound %v, want %v", c.m, c.d, b, float64(c.m)/float64(c.d))
		}
	}
}

func TestGeneralCondition(t *testing.T) {
	// Two events that share a variable, each of probability 1/4: x = 1/2 gives 1/2 * 1/2 = 1/4, enough.
	nbrs := [][]int{{1}, {0}}
	if !GeneralCondition([]float64{0.25, 0.25}, []float64{0.5, 0.5}, nbrs) {
		t.Fatal("p = 1/4, x = 1/2: the condition should hold")
	}
	if GeneralCondition([]float64{0.26, 0.25}, []float64{0.5, 0.5}, nbrs) {
		t.Fatal("p = 0.26, x = 1/2: the condition should fail")
	}
	if GeneralCondition([]float64{0.1, 0.1}, []float64{1, 0.5}, nbrs) {
		t.Fatal("x = 1 is not allowed")
	}
}

func TestSmallFormula(t *testing.T) {
	// (x0 or x1) and (not x0 or x1) and (x0 or not x1): the only solution is x0 = x1 = 1.
	clauses := [][]Literal{
		{{0, false}, {1, false}},
		{{0, true}, {1, false}},
		{{0, false}, {1, true}},
	}
	for seed := uint64(1); seed <= 20; seed++ {
		x, _, ok := SolveKSAT(2, clauses, 10000, rand.New(rand.NewPCG(seed, 0)))
		if !ok || x[0] != 1 || x[1] != 1 {
			t.Fatalf("seed %d: got %v, %v", seed, x, ok)
		}
	}
}

func TestFanoFails(t *testing.T) {
	// The Fano plane has no property B, so the algorithm never stops by itself: it must stop at maxSteps.
	fano := [][]int{{0, 1, 2}, {0, 3, 4}, {0, 5, 6}, {1, 3, 5}, {1, 4, 6}, {2, 3, 6}, {2, 4, 5}}
	x, steps, ok := ColorHypergraph(7, fano, 1000, rand.New(rand.NewPCG(1, 0)))
	if ok || steps != 1000 || proper(fano, x) {
		t.Fatalf("Fano plane: ok = %v after %d steps", ok, steps)
	}
}

func TestEdgeCases(t *testing.T) {
	rng := rand.New(rand.NewPCG(2, 0))
	// An empty edge is always monochromatic, so the run stops at maxSteps, and a negative maxSteps acts as 0.
	if !Monochromatic(nil, nil) {
		t.Fatal("an empty edge should count as monochromatic")
	}
	if _, steps, ok := ColorHypergraph(3, [][]int{{0, 1}, {}}, 5, rng); ok || steps != 5 {
		t.Fatalf("empty edge: ok = %v after %d steps", ok, steps)
	}
	if _, steps, ok := ColorHypergraph(3, [][]int{{}}, -1, rng); ok || steps != 0 {
		t.Fatalf("negative maxSteps: ok = %v after %d steps", ok, steps)
	}
	defer func() {
		if recover() == nil {
			t.Fatal("Resample with q = 0 should panic")
		}
	}()
	Resample(3, 0, nil, 10, rng)
}

func TestHypergraphColorings(t *testing.T) {
	// A random 8-uniform hypergraph in which each vertex lies in at most 6 edges. Each edge meets at most
	// 8 * 5 = 40 others, and e * 2^(-7) * 41 < 1, so the general condition holds with x = 1/(d+1).
	const n, m, k, maxDeg = 300, 150, 8, 6
	edges, ok := RandomHypergraph(n, m, k, maxDeg, rand.New(rand.NewPCG(1, 0)))
	if !ok || len(edges) != m {
		t.Fatalf("drew %d edges", len(edges))
	}
	nbrs := DependencyGraph(n, hypergraphEvents(edges))
	d := MaxDegree(nbrs)
	if d > k*(maxDeg-1) || d == 0 {
		t.Fatalf("max degree %d", d)
	}
	p := make([]float64, m)
	for i := range p {
		p[i] = math.Pow(2, 1-k)
	}
	x := symmetricWeights(m, d)
	if !GeneralCondition(p, x, nbrs) {
		t.Fatalf("d = %d: the condition fails", d)
	}
	bound := MeanBound(x)
	total := 0
	for seed := uint64(1); seed <= 100; seed++ {
		col, steps, ok := ColorHypergraph(n, edges, 100000, rand.New(rand.NewPCG(seed, 0)))
		if !ok || !proper(edges, col) {
			t.Fatalf("seed %d: no proper coloring after %d steps", seed, steps)
		}
		total += steps
	}
	mean := float64(total) / 100
	if mean >= bound {
		t.Fatalf("mean resamplings %v, bound %v", mean, bound)
	}
	t.Logf("d = %d, mean resamplings %.2f, bound %.2f", d, mean, bound)
}

func TestKSATAssignments(t *testing.T) {
	// A random 5-SAT formula in which each variable lies in at most 3 clauses. Each clause shares a variable with
	// at most 5 * 2 = 10 others, and e * 2^(-5) * 11 < 1.
	const n, m, k, maxOcc = 300, 150, 5, 3
	clauses, ok := RandomKSAT(n, m, k, maxOcc, rand.New(rand.NewPCG(2, 0)))
	if !ok || len(clauses) != m {
		t.Fatalf("drew %d clauses", len(clauses))
	}
	events := make([]Event, m)
	for i, c := range clauses {
		for _, l := range c {
			events[i].Vars = append(events[i].Vars, l.Var)
		}
	}
	nbrs := DependencyGraph(n, events)
	d := MaxDegree(nbrs)
	if d > k*(maxOcc-1) || d == 0 {
		t.Fatalf("max degree %d", d)
	}
	p := make([]float64, m)
	for i := range p {
		p[i] = math.Pow(2, -k)
	}
	x := symmetricWeights(m, d)
	if !GeneralCondition(p, x, nbrs) {
		t.Fatalf("d = %d: the condition fails", d)
	}
	bound := MeanBound(x)
	total := 0
	for seed := uint64(1); seed <= 100; seed++ {
		a, steps, ok := SolveKSAT(n, clauses, 100000, rand.New(rand.NewPCG(seed, 0)))
		if !ok || !satisfied(clauses, a) {
			t.Fatalf("seed %d: no satisfying assignment after %d steps", seed, steps)
		}
		total += steps
	}
	mean := float64(total) / 100
	if mean >= bound {
		t.Fatalf("mean resamplings %v, bound %v", mean, bound)
	}
	t.Logf("d = %d, mean resamplings %.2f, bound %.2f", d, mean, bound)
}

func TestRandomHypergraphDegrees(t *testing.T) {
	edges, ok := RandomHypergraph(50, 30, 4, 3, rand.New(rand.NewPCG(3, 0)))
	if !ok {
		t.Fatal("ran out of vertices")
	}
	deg := make([]int, 50)
	for _, f := range edges {
		seen := map[int]bool{}
		for _, v := range f {
			if seen[v] {
				t.Fatalf("edge %v repeats a vertex", f)
			}
			seen[v] = true
			deg[v]++
		}
	}
	if slices.Max(deg) > 3 {
		t.Fatalf("a vertex lies in %d edges", slices.Max(deg))
	}
}

func TestResampleScan(t *testing.T) {
	// The computation of exr:lll-resample-compute: random 8-uniform hypergraphs on n = 2m vertices in which each
	// vertex lies in at most 6 edges, one hypergraph for each m (seed m), and 100 runs of the algorithm on it (seeds
	// 1 to 100). The test checks that the dependency degree d is at most 8*5 = 40, so that e*2^(1-8)*(d+1) <= 1, and
	// that the mean number of resamplings lies below the bound m/d of thm:lll-moser-tardos.
	const k, maxDeg = 8, 6
	for _, m := range []int{100, 200, 400, 800, 1600} {
		n := 2 * m
		edges, ok := RandomHypergraph(n, m, k, maxDeg, rand.New(rand.NewPCG(uint64(m), 0)))
		if !ok {
			t.Fatalf("m = %d: ran out of vertices", m)
		}
		d := MaxDegree(DependencyGraph(n, hypergraphEvents(edges)))
		if d > k*(maxDeg-1) {
			t.Fatalf("m = %d: dependency degree %d above %d", m, d, k*(maxDeg-1))
		}
		bound := float64(m) / float64(d)
		total := 0
		for seed := uint64(1); seed <= 100; seed++ {
			col, steps, ok := ColorHypergraph(n, edges, 1000000, rand.New(rand.NewPCG(seed, 0)))
			if !ok || !proper(edges, col) {
				t.Fatalf("m = %d, seed %d: no proper coloring", m, seed)
			}
			total += steps
		}
		mean := float64(total) / 100
		if mean >= bound {
			t.Fatalf("m = %d: mean %v, bound %v", m, mean, bound)
		}
		t.Logf("m = %4d  d = %d  mean %.2f  m/128 = %.2f  bound m/d = %.2f", m, d, mean, float64(m)/128, bound)
	}
}
