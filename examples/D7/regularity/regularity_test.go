package regularity

import (
	"math"
	"testing"
)

func span(from, to int) (s []int) {
	for v := from; v < to; v++ {
		s = append(s, v)
	}
	return s
}

func near(t *testing.T, name string, got, want float64) {
	t.Helper()
	if math.Abs(got-want) > 1e-9 {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func isPartition(parts [][]int, n int) bool {
	seen, total := make([]bool, n), 0
	for _, p := range parts {
		for _, v := range p {
			if seen[v] {
				return false
			}
			seen[v] = true
		}
		total += len(p)
		if len(p) == 0 {
			return false
		}
	}
	return total == n
}

// blocks is the matrix of probabilities of the opening example and of fig:szrl-iteration.
var blocks = [][]float64{{0.9, 0.5, 0.1}, {0.5, 0.1, 0.8}, {0.1, 0.8, 0.4}}

func groups(group []int, k int) [][]int {
	parts := make([][]int, k)
	for v, i := range group {
		parts[i] = append(parts[i], v)
	}
	return parts
}

// The worked example: a pair of density 1/2 with blocks of density 1 and 0.
func TestBlocks(t *testing.T) {
	g := New(16)
	for a := 0; a < 8; a++ {
		for b := 0; b < 8; b++ {
			if (a < 4) == (b < 4) {
				g.AddEdge(a, 8+b)
			}
		}
	}
	near(t, "d(A, B)", g.Density(span(0, 8), span(8, 16)), 0.5)
	// Both orders of the pair (A, B) have the weight 1/4, so the energy of the graph is half of the energy of the pair.
	near(t, "energy before", g.Energy([][]int{span(0, 8), span(8, 16)}), 0.25/2)
	near(t, "energy after", g.Energy([][]int{span(0, 4), span(4, 8), span(8, 12), span(12, 16)}), 0.5/2)
}

func TestHalf(t *testing.T) {
	g := Half(8)
	near(t, "d(A, B)", g.Density(span(0, 8), span(8, 16)), 9.0/16)
	near(t, "first, last", g.Density(span(0, 4), span(12, 16)), 1)
	near(t, "last, first", g.Density(span(4, 8), span(8, 12)), 0)
	near(t, "first, first", g.Density(span(0, 4), span(8, 12)), 5.0/8)
	near(t, "last, last", g.Density(span(4, 8), span(12, 16)), 5.0/8)
}

func TestPaley(t *testing.T) {
	for n, want := range map[int]int{5: 30, 13: 1482, 17: 4488, 29: 40194, 101: 0} {
		k := (n - 1) / 2
		formula := k*k*k*k + (n-1)*(n*n+6*n+1)/16
		if want == 0 {
			want = formula
		}
		if got := Paley(n).ClosedWalks(); got != want || got != formula {
			t.Errorf("closed walks of P(%d) = %d, want %d and %d", n, got, want, formula)
		}
	}
}

// The energy never falls, and the number of parts stays below the bound of lem:szrl-energy-boost.
func TestEnergyGrows(t *testing.T) {
	for seed := uint64(1); seed <= 5; seed++ {
		g, _ := Hidden(blocks, 20, seed)
		steps := g.Partition(0.1, 0.02)
		for i, parts := range steps {
			if !isPartition(parts, 60) {
				t.Fatal("not a partition")
			}
			if i == 0 {
				continue
			}
			k := len(steps[i-1])
			if k < 20 && len(parts) > k<<(k+1) {
				t.Errorf("%d parts after %d", len(parts), k)
			}
			if g.Energy(parts) <= g.Energy(steps[i-1]) {
				t.Errorf("seed %d: the energy does not grow in step %d", seed, i)
			}
		}
	}
}

// The test finds a planted irregular pair and accepts a pair without one.
func TestWitness(t *testing.T) {
	const eta = 0.05
	r := Rand(7)
	random := New(240)
	planted := New(240)
	for a := 0; a < 120; a++ {
		for b := 120; b < 240; b++ {
			if r.Float() < 0.5 {
				random.AddEdge(a, b)
				planted.AddEdge(a, b)
			} else if a < 40 && b >= 200 {
				planted.AddEdge(a, b)
			}
		}
	}
	as, bs := span(0, 120), span(120, 240)
	if _, _, ok := random.Witness(as, bs, eta); !ok {
		t.Error("the random pair fails the test")
	}
	x, y, ok := planted.Witness(as, bs, eta)
	if ok {
		t.Fatal("the planted pair passes the test")
	}
	hit := 0 // the vertices of the planted set in x
	for _, v := range x {
		if v < 40 {
			hit++
		}
	}
	if dev := math.Abs(planted.Density(x, y) - planted.Density(as, bs)); dev < 0.15 || hit < 36 {
		t.Errorf("the witness has %d planted vertices and the deviation %v", hit, dev)
	}
}

// Every witness satisfies the bounds of prop:szrl-codegree-test in the form of a gain.
func TestWitnessBounds(t *testing.T) {
	for seed := uint64(1); seed <= 20; seed++ {
		r := Rand(seed)
		p, eta := r.Float(), 0.3*r.Float()
		g := New(30)
		for a := 0; a < 14; a++ {
			for b := 14; b < 30; b++ {
				if r.Float() < p {
					g.AddEdge(a, b)
				}
			}
		}
		as, bs := span(0, 14), span(14, 30)
		x, y, ok := g.Witness(as, bs, eta)
		if !ok && g.Gain(x, y, g.Density(as, bs)) < math.Pow(eta/8, 4)*14*16 {
			t.Errorf("seed %d: the gain is too small", seed)
		}
	}
}

// The numbers of fig:szrl-iteration and of the table in Section 4.8.
func TestGreedy(t *testing.T) {
	g, group := Hidden(blocks, 80, 1)
	parts := [][]int{span(0, 240)}
	t.Logf("hidden groups: energy %.4f, 2m/n^2 = %.4f", g.Energy(groups(group, 3)), g.Density(parts[0], parts[0]))
	last := g.Energy(parts)
	sizes := []int{1, 4, 6, 8, 10, 12, 14}
	energies := []float64{0.2209, 0.2625, 0.3071, 0.3098, 0.3108, 0.3129, 0.3135}
	if math.Abs(last-energies[0]) > 0.00006 {
		t.Errorf("energy of one part: %f", last)
	}
	t.Logf("step 0: 1 part, energy %.4f", last)
	for i := 1; i <= 6; i++ {
		var done bool
		if parts, done = g.Greedy(parts, 0.02); done {
			t.Fatal("stopped too early")
		}
		q := g.Energy(parts)
		size := 0
		for _, p := range parts {
			size = max(size, len(p))
		}
		t.Logf("step %d: %d parts, the largest with %d vertices, energy %.4f", i, len(parts), size, q)
		if q <= last || !isPartition(parts, 240) {
			t.Errorf("step %d is wrong", i)
		}
		if len(parts) != sizes[i] || math.Abs(q-energies[i]) > 0.00006 {
			t.Errorf("step %d: %d parts, energy %f", i, len(parts), q)
		}
		last = q
	}
	sizes = []int{1, 4, 29, 240}
	energies = []float64{0.2209, 0.2625, 0.3159, 0.4700}
	rounds := g.Partition(0.1, 0.02)
	if len(rounds) != len(sizes) {
		t.Fatalf("%d partitions, want %d", len(rounds), len(sizes))
	}
	for i, p := range rounds {
		q := g.Energy(p)
		t.Logf("full step %d: %d parts, energy %.4f", i, len(p), q)
		if len(p) != sizes[i] || math.Abs(q-energies[i]) > 0.00006 {
			t.Errorf("full step %d: %d parts, energy %f", i, len(p), q)
		}
	}
}
