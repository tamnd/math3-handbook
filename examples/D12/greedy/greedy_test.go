package greedy

import (
	"math"
	"math/rand"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D12/unionfind"
)

func randIntervals(r *rand.Rand, n int) []Interval {
	iv := make([]Interval, n)
	for i := range iv {
		s := r.Intn(20)
		iv[i] = Interval{s, s + 1 + r.Intn(8)}
	}
	return iv
}

func disjoint(iv []Interval, set []int) bool {
	for a := range set {
		for b := a + 1; b < len(set); b++ {
			x, y := iv[set[a]], iv[set[b]]
			if x.S < y.F && y.S < x.F {
				return false
			}
		}
	}
	return true
}

// TestSchedule compares the earliest finish time with all subsets for n <= 12.
func TestSchedule(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		iv := randIntervals(r, 1+r.Intn(12))
		got := Schedule(iv)
		if !disjoint(iv, got) {
			t.Fatalf("overlap in %v", got)
		}
		best := 0
		for mask := 0; mask < 1<<len(iv); mask++ {
			var set []int
			for i := range iv {
				if mask>>i&1 == 1 {
					set = append(set, i)
				}
			}
			if len(set) > best && disjoint(iv, set) {
				best = len(set)
			}
		}
		if len(got) != best {
			t.Fatalf("%v: greedy %d, best %d", iv, len(got), best)
		}
	}
}

// TestPartition checks that each room holds disjoint intervals and that the rooms equal the depth.
func TestPartition(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 300; trial++ {
		iv := randIntervals(r, 1+r.Intn(30))
		room, k := Partition(iv)
		for c := 0; c < k; c++ {
			var set []int
			for i := range iv {
				if room[i] == c {
					set = append(set, i)
				}
			}
			if !disjoint(iv, set) {
				t.Fatalf("room %d overlaps", c)
			}
		}
		if k != Depth(iv) {
			t.Fatalf("rooms %d, depth %d", k, Depth(iv))
		}
	}
}

func perms(n int, f func(p []int)) {
	p := make([]int, n)
	for i := range p {
		p[i] = i
	}
	var rec func(k int)
	rec = func(k int) {
		if k == n {
			f(p)
			return
		}
		for i := k; i < n; i++ {
			p[k], p[i] = p[i], p[k]
			rec(k + 1)
			p[k], p[i] = p[i], p[k]
		}
	}
	rec(0)
}

// TestEDFAndSmith compares earliest deadline first and Smith's rule with all orders for n <= 7.
func TestEDFAndSmith(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 200; trial++ {
		n := 1 + r.Intn(7)
		jobs := make([]Job, n)
		for i := range jobs {
			jobs[i] = Job{P: 1 + r.Intn(6), D: r.Intn(25), W: 1 + r.Intn(5)}
		}
		lat, wc := 1<<30, 1<<30
		perms(n, func(p []int) {
			lat = min(lat, MaxLateness(jobs, p))
			wc = min(wc, WeightedCompletion(jobs, p))
		})
		if got := MaxLateness(jobs, EDF(jobs)); got != lat {
			t.Fatalf("EDF %d, best %d", got, lat)
		}
		if got := WeightedCompletion(jobs, SmithOrder(jobs)); got != wc {
			t.Fatalf("Smith %d, best %d", got, wc)
		}
	}
}

// bestPrefixCost is the least cost over all codeword lengths of at most 6 with Kraft sum at most 1,
// which are exactly the lengths of binary prefix codes.
func bestPrefixCost(f []int) int {
	best := 1 << 30
	l := make([]int, len(f))
	var rec func(i int, kraft float64)
	rec = func(i int, kraft float64) {
		if kraft > 1 {
			return
		}
		if i == len(f) {
			c := 0
			for j := range f {
				c += f[j] * l[j]
			}
			best = min(best, c)
			return
		}
		for d := 1; d <= 6; d++ {
			l[i] = d
			rec(i+1, kraft+1/float64(int(1)<<d))
		}
	}
	rec(0, 0)
	return best
}

// TestHuffman checks that the code is a prefix code and that no prefix code of six letters is cheaper.
func TestHuffman(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 200; trial++ {
		f := make([]int, 6)
		for i := range f {
			f[i] = 1 + r.Intn(30)
		}
		code, cost := Huffman(f)
		for i := range code {
			for j := range code {
				if i != j && len(code[i]) <= len(code[j]) && code[j][:len(code[i])] == code[i] {
					t.Fatalf("%q is a prefix of %q", code[i], code[j])
				}
			}
		}
		if b := bestPrefixCost(f); cost != b {
			t.Fatalf("%v: Huffman %d, best %d", f, cost, b)
		}
	}
	// the text of Section 7.3
	f := []int{5, 2, 2, 1, 1} // a, b, r, c, d in "abracadabra"
	if _, cost := Huffman(f); cost != 23 {
		t.Fatalf("abracadabra costs %d bits", cost)
	}
}

func randGraph(r *rand.Rand, n, m int, distinct bool) []unionfind.Edge {
	e := make([]unionfind.Edge, m)
	for i := range e {
		u, v := r.Intn(n), r.Intn(n)
		for u == v {
			v = r.Intn(n)
		}
		w := float64(r.Intn(10))
		if distinct {
			w = float64(i) + r.Float64()/2
		}
		e[i] = unionfind.Edge{U: u, V: v, W: w}
	}
	return e
}

// TestBoruvka compares Borůvka's algorithm with Kruskal's and checks the bound on the phases.
func TestBoruvka(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 300; trial++ {
		n := 2 + r.Intn(40)
		e := randGraph(r, n, r.Intn(4*n), trial%2 == 0)
		tree, w, phases := Boruvka(n, e)
		ktree, kw := unionfind.Kruskal(n, e)
		if len(tree) != len(ktree) || math.Abs(w-kw) > 1e-9 {
			t.Fatalf("Boruvka %d edges %v, Kruskal %d edges %v", len(tree), w, len(ktree), kw)
		}
		if 1<<phases > n {
			t.Fatalf("%d phases for n = %d", phases, n)
		}
	}
}

// TestMatroidGreedy compares the greedy forest with all sets of edges, and checks a uniform matroid.
func TestMatroidGreedy(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 200; trial++ {
		n := 2 + r.Intn(5)
		e := randGraph(r, n, 1+r.Intn(10), false)
		w := make([]float64, len(e))
		for i := range e {
			w[i] = e[i].W
		}
		indep := Forest(n, e)
		got := 0.0
		for _, i := range MatroidGreedy(w, indep) {
			got += w[i]
		}
		best := 0.0
		for mask := 0; mask < 1<<len(e); mask++ {
			var set []int
			s := 0.0
			for i := range e {
				if mask>>i&1 == 1 {
					set = append(set, i)
					s += w[i]
				}
			}
			if s > best && indep(set) {
				best = s
			}
		}
		if got != best {
			t.Fatalf("greedy %v, best %v", got, best)
		}
	}
	w := []float64{3, 9, 1, 7, 5}
	got := MatroidGreedy(w, func(s []int) bool { return len(s) <= 2 }) // the uniform matroid U(2, 5)
	if !slices.Equal(got, []int{1, 3}) {
		t.Fatalf("uniform matroid: %v", got)
	}
}

// TestChange checks the coins of Section 7.6.
func TestChange(t *testing.T) {
	worse := 0
	for a := 1; a <= 30; a++ {
		if GreedyChange([]int{1, 3, 4}, a) > FewestCoins([]int{1, 3, 4}, a) {
			worse++
		}
		if GreedyChange([]int{1, 5, 10, 25}, a) != FewestCoins([]int{1, 5, 10, 25}, a) {
			t.Fatalf("US coins fail at %d", a)
		}
	}
	if GreedyChange([]int{1, 3, 4}, 6) != 3 || FewestCoins([]int{1, 3, 4}, 6) != 2 {
		t.Fatal("6 = 4 + 1 + 1 = 3 + 3")
	}
	t.Logf("greedy is worse for %d of the amounts 1 to 30", worse)
}
