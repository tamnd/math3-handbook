package hierarchy

import (
	"math/rand/v2"
	"slices"
	"strings"
	"testing"
)

// minterms returns the full disjunctive normal form of the function with the truth table f on
// the variables 0, ..., k-1: one term for each assignment a with the bit a of f set.
func minterms(k int, f uint64) DNF {
	var d DNF
	for a := range 1 << k {
		if f>>a&1 == 0 {
			continue
		}
		var term []Lit
		for v := range k {
			term = append(term, Lit{v, a>>v&1 == 0})
		}
		d = append(d, term)
	}
	return d
}

// Every function of two plus two variables: the solver agrees with the recursive evaluation,
// and the true formulas are those with a full row, 2^16 - 15^4 of them.
func TestSigma2AllFunctions(t *testing.T) {
	q := []bool{true, true, false, false}
	count := 0
	for f := range uint64(1 << 16) {
		d := minterms(4, f)
		got := Sigma2(2, 2, d)
		if got != Quantified(q, d) {
			t.Fatalf("function %d: solver %v", f, got)
		}
		if got {
			count++
		}
	}
	if 1<<16-15*15*15*15 != 14911 || count != 14911 {
		t.Fatalf("true formulas: %d", count)
	}
}

func TestSigma2Example(t *testing.T) {
	x, y := Lit{0, false}, Lit{1, false}
	if !Sigma2(1, 1, DNF{{x}, {y}}) {
		t.Fatal("there is x for all y (x or y) is true")
	}
	nx, ny := Lit{0, true}, Lit{1, true}
	if Sigma2(1, 1, DNF{{x, y}, {nx, ny}}) {
		t.Fatal("there is x equal to all y is false")
	}
}

func TestSigma2Random(t *testing.T) {
	r := rand.New(rand.NewPCG(4, 1))
	q := []bool{true, true, true, false, false, false}
	for range 2000 {
		var d DNF
		for range 1 + r.IntN(6) {
			var term []Lit
			for range 1 + r.IntN(4) {
				term = append(term, Lit{r.IntN(6), r.IntN(2) == 1})
			}
			d = append(d, term)
		}
		if Sigma2(3, 3, d) != Quantified(q, d) {
			t.Fatalf("formula %v", d)
		}
	}
}

func ceilLog(k int) int {
	q := 0
	for 1<<q < k {
		q++
	}
	return q
}

func graph(n int, edges uint64) Graph {
	g := Graph{n, make([]uint64, n)}
	e := 0
	for u := range n {
		for v := u + 1; v < n; v++ {
			if edges>>e&1 == 1 {
				g.Adj[u] |= 1 << v
				g.Adj[v] |= 1 << u
			}
			e++
		}
	}
	return g
}

func bruteAlpha(g Graph) int {
	best := 0
	for s := range uint64(1 << g.N) {
		ok := true
		for v := range g.N {
			if s>>v&1 == 1 && g.Adj[v]&s != 0 {
				ok = false
			}
		}
		if ok {
			best = max(best, popcount(s))
		}
	}
	return best
}

func popcount(s uint64) int {
	c := 0
	for ; s != 0; s &= s - 1 {
		c++
	}
	return c
}

// All graphs with at most 6 vertices: both searches find the independence number, and the
// binary search asks at most ceil(log(n+1)) questions, a bound reached for each n >= 1.
func TestSearchAllGraphs(t *testing.T) {
	for n := 0; n <= 6; n++ {
		most := 0
		for edges := range uint64(1 << (n * (n - 1) / 2)) {
			g := graph(n, edges)
			a := bruteAlpha(g)
			if g.Alpha() != a {
				t.Fatalf("n=%d edges=%b: Alpha %d, brute %d", n, edges, g.Alpha(), a)
			}
			at := func(s int) bool { return a >= s }
			v, q := Search(n, at)
			if v != a || q > ceilLog(n+1) {
				t.Fatalf("n=%d: value %d of %d with %d questions", n, v, a, q)
			}
			most = max(most, q)
			if w, _ := Doubling(n, at); w != a {
				t.Fatalf("n=%d: doubling %d of %d", n, w, a)
			}
		}
		if most != ceilLog(n+1) {
			t.Fatalf("n=%d: at most %d questions", n, most)
		}
	}
	c5 := Graph{5, []uint64{0b10010, 0b00101, 0b01010, 0b10100, 0b01001}}
	v, q := Search(5, func(s int) bool { return c5.Alpha() >= s })
	if v != 2 || q != 2 {
		t.Fatalf("5-cycle: %d after %d questions", v, q)
	}
}

// The compute exercise: 100 random graphs G(n, 1/2) for n = 16, 32, 64. The numbers are the
// sums over the 100 graphs of the independence number and of the questions of both searches.
func TestRandomGraphs(t *testing.T) {
	want := map[int][3]int{16: {495, 400, 600}, 32: {639, 500, 602}, 64: {816, 600, 798}}
	for _, n := range []int{16, 32, 64} {
		r := rand.New(rand.NewPCG(uint64(n), 7))
		var sum [3]int
		for range 100 {
			g := Graph{n, make([]uint64, n)}
			for u := range n {
				for v := u + 1; v < n; v++ {
					if r.IntN(2) == 1 {
						g.Adj[u] |= 1 << v
						g.Adj[v] |= 1 << u
					}
				}
			}
			a := g.Alpha()
			at := func(s int) bool { return a >= s }
			_, q1 := Search(n, at)
			_, q2 := Doubling(n, at)
			sum[0] += a
			sum[1] += q1
			sum[2] += q2
		}
		t.Logf("n=%d: alpha %d, binary %d, doubling %d", n, sum[0], sum[1], sum[2])
		if sum != want[n] {
			t.Errorf("n=%d: sums %v", n, sum)
		}
	}
}

func TestLeastNotAsked(t *testing.T) {
	for n := 1; n <= 4; n++ {
		words := make([]string, 1<<n)
		for v := range words {
			words[v] = word(n, v)
		}
		for set := range uint64(1<<(1<<n)) - 1 {
			asked := map[string]bool{}
			for v, w := range words {
				if set>>v&1 == 1 {
					asked[w] = true
				}
			}
			i := slices.IndexFunc(words, func(w string) bool { return !asked[w] })
			if got := leastNotAsked(n, asked); got != words[i] {
				t.Fatalf("n=%d set=%b: %s, not %s", n, set, got, words[i])
			}
		}
	}
}

// The stages of the example, and a fourth machine that asks 1^n and accepts after no. Each
// machine, run again with the final B, gives the same answer as in its stage, and it is wrong.
func TestStages(t *testing.T) {
	ms := append(Small(), Machine{
		func(n int, o func(string) bool) bool { return !o(strings.Repeat("1", n)) },
		func(n int) int { return 2 * n }})
	lengths, b := Stages(ms[:3])
	if !slices.Equal(lengths, []int{3, 7, 99}) || len(b) != 2 || !b["001"] || !b["0000111"] {
		t.Fatalf("lengths %v, B %v", lengths, b)
	}
	if 4*99*99 != 39204 {
		t.Fatal("bound of stage 3")
	}
	lengths, b = Stages(ms)
	for i, m := range ms {
		n := lengths[i]
		has := false
		for w := range b {
			has = has || len(w) == n
		}
		if m.Run(n, func(w string) bool { return b[w] }) == has {
			t.Fatalf("machine %d is right on 1^%d", i+1, n)
		}
	}
	if lengths[3] != 39205 {
		t.Fatalf("stage 4 at %d", lengths[3])
	}
}
