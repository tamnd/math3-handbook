package sat

import (
	"flag"
	"math/rand"
	"testing"
	"time"

	"github.com/tamnd/math3-handbook/examples/D12/graphs"
	"github.com/tamnd/math3-handbook/examples/D12/np"
)

var threshold = flag.Bool("threshold", false, "print the threshold table")

// randomCNF returns m clauses over n variables with lengths from 0 to maxLen.
func randomCNF(r *rand.Rand, n, m, maxLen int) CNF {
	f := CNF{N: n}
	for range m {
		k := r.Intn(maxLen + 1)
		c := make([]int, k)
		for i := range c {
			c[i] = 2*r.Intn(n) + r.Intn(2)
		}
		f.Clauses = append(f.Clauses, c)
	}
	return f
}

func TestSolvers(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for range 3000 {
		f := randomCNF(r, 1+r.Intn(6), r.Intn(12), 4)
		_, b := BruteSAT(f)
		x, d := DPLL(f)
		if b != d || (d && !f.Eval(x)) {
			t.Fatalf("DPLL and brute force differ on %v", f)
		}
	}
}

func TestThreeSAT(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for range 2000 {
		f := randomCNF(r, 1+r.Intn(4), r.Intn(5), 6)
		g := ToThreeSAT(f)
		_, a := BruteSAT(f)
		_, b := DPLL(g)
		if !IsThreeCNF(g) || a != b {
			t.Fatalf("ToThreeSAT fails on %v: %v", f, g)
		}
	}
}

func TestTwoSAT(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for range 2000 {
		n := 1 + r.Intn(5)
		f := CNF{N: n}
		var cl [][2]int
		for range r.Intn(10) {
			a, b := 2*r.Intn(n)+r.Intn(2), 2*r.Intn(n)+r.Intn(2)
			f.Clauses = append(f.Clauses, []int{a, b})
			cl = append(cl, [2]int{a, b})
		}
		x, ok := graphs.TwoSAT(n, cl)
		_, b := BruteSAT(f)
		if ok != b || (ok && !f.Eval(x)) {
			t.Fatalf("TwoSAT fails on %v", f)
		}
	}
}

func TestReductions(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for range 400 {
		f := Random3CNF(r, 3+r.Intn(2), 1+r.Intn(3))
		_, want := BruteSAT(f)
		g, k := ToIndependentSet(f)
		if np.HasIndependentSet(g, k) != want {
			t.Fatalf("independent set fails on %v", f)
		}
		if Colourable(ToColouring(f), 3) != want {
			t.Fatalf("colouring fails on %v", f)
		}
		if HasDirectedHamiltonianCycle(ToHamiltonian(f)) != want {
			t.Fatalf("Hamiltonian cycle fails on %v", f)
		}
		nums, target := ToSubsetSum(f)
		if HasSubsetSum(nums, target) != want {
			t.Fatalf("subset sum fails on %v", f)
		}
	}
}

// TestReductionsUnsatisfiable checks the reductions on formulas with three variables
// and eight clauses: all eight sign patterns, which no assignment satisfies, and
// random choices of eight patterns, some of them satisfiable.
func TestReductionsUnsatisfiable(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	seen := map[bool]int{}
	for trial := range 12 {
		f := CNF{N: 3}
		for s := range 8 {
			if trial > 0 {
				s = r.Intn(8)
			}
			f.Clauses = append(f.Clauses, []int{s & 1, 2 + s>>1&1, 4 + s>>2&1})
		}
		_, want := BruteSAT(f)
		seen[want]++
		g, k := ToIndependentSet(f)
		if np.HasIndependentSet(g, k) != want {
			t.Fatalf("independent set fails on %v", f)
		}
		if Colourable(ToColouring(f), 3) != want {
			t.Fatalf("colouring fails on %v", f)
		}
		if HasDirectedHamiltonianCycle(ToHamiltonian(f)) != want {
			t.Fatalf("Hamiltonian cycle fails on %v", f)
		}
		nums, target := ToSubsetSum(f)
		if HasSubsetSum(nums, target) != want {
			t.Fatalf("subset sum fails on %v", f)
		}
	}
	if seen[false] == 0 || seen[true] == 0 {
		t.Fatalf("the trials should include both answers: %v", seen)
	}
}

func TestUndirect(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for range 3000 {
		n := 1 + r.Intn(5)
		g := graphs.New(n)
		for u := range n {
			for v := range n {
				if u != v && r.Intn(3) == 0 {
					g.AddArc(u, v, 0)
				}
			}
		}
		if HasDirectedHamiltonianCycle(g) != np.HasHamiltonianCycle(Undirect(g)) {
			t.Fatalf("Undirect fails on %v", g.Out)
		}
	}
}

// parity accepts the words with an odd number of 1s.
func parity() np.TM {
	d := map[np.Key]np.Action{}
	d[np.Key{State: "even", Sym: '0'}] = np.Action{State: "even", Write: '0', Move: 1}
	d[np.Key{State: "even", Sym: '1'}] = np.Action{State: "odd", Write: '1', Move: 1}
	d[np.Key{State: "odd", Sym: '0'}] = np.Action{State: "odd", Write: '0', Move: 1}
	d[np.Key{State: "odd", Sym: '1'}] = np.Action{State: "even", Write: '1', Move: 1}
	d[np.Key{State: "odd", Sym: '_'}] = np.Action{State: "yes", Write: '_', Move: 1}
	return np.TM{Start: "even", Accept: "yes", Reject: "no", Delta: d}
}

func words(n int) []string {
	out := []string{""}
	for k := 1; k <= n; k++ {
		for mask := 0; mask < 1<<k; mask++ {
			b := make([]byte, k)
			for i := range b {
				b[i] = '0' + byte(mask>>i&1)
			}
			out = append(out, string(b))
		}
	}
	return out
}

func TestTableau(t *testing.T) {
	for _, m := range []np.TM{parity(), np.Palindromes()} {
		for _, x := range words(3) {
			for steps := 0; steps <= 7; steps++ {
				acc, _, _ := m.Run(x, steps)
				_, sat := DPLL(NewTableau(m, x, 0, steps).CNF)
				if acc != sat {
					t.Fatalf("tableau of %q in %d steps: run %v, formula %v", x, steps, acc, sat)
				}
			}
		}
	}
	// free cells: a satisfying assignment gives an accepted certificate
	for free := 0; free <= 3; free++ {
		tb := NewTableau(parity(), "", free, free+1)
		a, sat := DPLL(tb.CNF)
		if sat != (free > 0) {
			t.Fatalf("parity with %d free cells: %v", free, sat)
		}
		if sat {
			y := make([]byte, free)
			for j := range y {
				for s, name := range tb.Symbols {
					if a[tb.Var(0, j, s)] {
						y[j] = name[len(name)-1]
					}
				}
			}
			if acc, _, _ := parity().Run(string(y), free+1); !acc {
				t.Fatalf("certificate %q is not accepted", y)
			}
		}
	}
}

// TestThreshold prints the fraction of satisfiable random formulas for the compute
// exercise. Run it with go test -run Threshold -v -threshold.
func TestThreshold(t *testing.T) {
	if !*threshold {
		t.Skip("needs -threshold")
	}
	r := rand.New(rand.NewSource(6))
	for ratio := 1.0; ratio <= 8.0; ratio += 0.5 {
		t.Logf("n=20 ratio=%.1f satisfiable=%.3f", ratio, SatisfiableFraction(r, 20, ratio, 400))
	}
	for _, n := range []int{10, 20, 40} {
		for ratio := 2.0; ratio <= 7.0; ratio += 0.5 {
			start := time.Now()
			frac := SatisfiableFraction(r, n, ratio, 400)
			t.Logf("n=%d ratio=%.1f satisfiable=%.3f time per formula=%v", n, ratio, frac, time.Since(start)/400)
		}
	}
}

func TestSizes(t *testing.T) {
	for _, steps := range []int{2, 4, 8} {
		tb := NewTableau(parity(), "1", 0, steps)
		t.Logf("parity, steps=%d: symbols=%d rows=%d width=%d variables=%d clauses=%d", steps, len(tb.Symbols), tb.Rows, tb.Width, tb.N, len(tb.Clauses))
	}
	f := CNF{N: 3, Clauses: [][]int{{Pos(0), Neg(1), Pos(2)}, {Neg(0), Pos(1), Pos(2)}}}
	nums, target := ToSubsetSum(f)
	t.Logf("subset sum: %v target %d", nums, target)
}
