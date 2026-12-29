package matroid

import (
	"math/rand/v2"
	"slices"
	"testing"
)

// fromFamily turns a family on n elements with the three laws into a Matroid.
func fromFamily(t *testing.T, n int, f Family) *Matroid {
	t.Helper()
	m, err := New(n, func(s Set) bool { return f>>uint(s)&1 == 1 })
	if err != nil {
		t.Fatal(err)
	}
	return m
}

// checkLaws checks that the rank function, the bases, the circuits and the closure of m have their laws, and that
// the rank function, the bases and the circuits give back the independent sets.
func checkLaws(t *testing.T, m *Matroid) {
	t.Helper()
	for a := range Set(1 << m.N) {
		if m.Rk[a] < 0 || m.Rk[a] > a.Len() {
			t.Fatalf("(R1) fails at %b", a)
		}
		if m.Indep[a] != (m.Rk[a] == a.Len()) {
			t.Fatalf("r(%b) = %d does not give the independence of %b", a, m.Rk[a], a)
		}
		for b := range Set(1 << m.N) {
			if a&b == a && m.Rk[a] > m.Rk[b] {
				t.Fatalf("(R2) fails at %b and %b", a, b)
			}
			if m.Rk[a&b]+m.Rk[a|b] > m.Rk[a]+m.Rk[b] {
				t.Fatalf("(R3) fails at %b and %b", a, b)
			}
		}
		c := m.Closure(a)
		if a&c != a || m.Closure(c) != c {
			t.Fatalf("cl(%b) = %b is not a closure", a, c)
		}
		for b := range Set(1 << m.N) {
			if a&b == a && m.Closure(a)&m.Closure(b) != m.Closure(a) {
				t.Fatalf("the closure is not monotone at %b and %b", a, b)
			}
		}
		for e := range m.N {
			for f := range m.N {
				ce := m.Closure(a | 1<<f)
				if ce.Has(e) && !c.Has(e) && !m.Closure(a|1<<e).Has(f) {
					t.Fatalf("the exchange law fails at %b, e = %d, f = %d", a, e, f)
				}
			}
		}
	}
	bases := m.Bases()
	for _, b1 := range bases {
		for _, b2 := range bases {
			for e := range m.N {
				if !b1.Has(e) || b2.Has(e) {
					continue
				}
				ok := false
				for f := range m.N {
					if b2.Has(f) && !b1.Has(f) && slices.Contains(bases, b1&^(1<<e)|1<<f) {
						ok = true
					}
				}
				if !ok {
					t.Fatalf("base exchange fails for %b, %b and e = %d", b1, b2, e)
				}
			}
		}
	}
	circuits := m.Circuits()
	for _, c := range circuits {
		if c == 0 {
			t.Fatal("(C1) fails: the empty set is a circuit")
		}
		for _, d := range circuits {
			if c != d && c&d == c {
				t.Fatalf("(C2) fails: %b lies in %b", c, d)
			}
			if c == d || c&d == 0 {
				continue
			}
			for e := range m.N {
				if !(c & d).Has(e) {
					continue
				}
				u := (c | d) &^ (1 << e)
				if !slices.ContainsFunc(circuits, func(x Set) bool { return x&u == x }) {
					t.Fatalf("(C3) fails for %b, %b and e = %d", c, d, e)
				}
			}
		}
	}
	for s := range Set(1 << m.N) {
		dep := slices.ContainsFunc(circuits, func(c Set) bool { return c&s == c })
		if dep == m.Indep[s] {
			t.Fatalf("the circuits do not give the independence of %b", s)
		}
		inBase := slices.ContainsFunc(bases, func(b Set) bool { return s&b == s })
		if inBase != m.Indep[s] {
			t.Fatalf("the bases do not give the independence of %b", s)
		}
	}
}

func TestCounts(t *testing.T) {
	labelled := []int{1, 2, 5, 16, 68}
	classes := []int{1, 2, 4, 8, 17}
	for n := range 5 {
		if got := len(AllMatroids(n)); got != labelled[n] {
			t.Errorf("n = %d: %d matroids, want %d", n, got, labelled[n])
		}
		if got := len(IsoClasses(n)); got != classes[n] {
			t.Errorf("n = %d: %d classes, want %d", n, got, classes[n])
		}
	}
	byRank := make([]int, 5)
	for _, f := range IsoClasses(4) {
		byRank[FamilyRank(f)]++
	}
	if !slices.Equal(byRank, []int{1, 4, 7, 4, 1}) {
		t.Errorf("classes on four elements by rank: %v, want [1 4 7 4 1]", byRank)
	}
}

func TestLawsSmall(t *testing.T) {
	for n := range 5 {
		for _, f := range AllMatroids(n) {
			checkLaws(t, fromFamily(t, n, f))
		}
	}
}

// opening is the graph of Section 8.1 with the edges a = 12, b = 13, c = 23, d = 24, e = 34, numbered from 0.
var opening = [][2]int{{0, 1}, {0, 2}, {1, 2}, {1, 3}, {2, 3}}

func TestOpening(t *testing.T) {
	g := Graphic(4, opening)
	v := Binary([]uint32{0b100, 0b010, 0b110, 0b001, 0b111})
	if !slices.Equal(g.Indep, v.Indep) {
		t.Fatal("the graph and the vectors give different matroids")
	}
	n := 0
	for _, ok := range g.Indep {
		if ok {
			n++
		}
	}
	const a, b, c, d, e = 1, 2, 4, 8, 16
	if n != 24 || len(g.Bases()) != 8 || !slices.Equal(g.Circuits(), []Set{a | b | c, a | b | d | e, c | d | e}) {
		t.Fatalf("%d independent sets, %d bases, circuits %b", n, len(g.Bases()), g.Circuits())
	}
	checkLaws(t, g)
}

func TestVamos(t *testing.T) {
	m := Vamos()
	if m.Rank() != 4 || len(m.Bases()) != 65 {
		t.Fatalf("rank %d and %d bases, want 4 and 65", m.Rank(), len(m.Bases()))
	}
	size := map[int]int{}
	for _, c := range m.Circuits() {
		size[c.Len()]++
	}
	if len(m.Circuits()) != 41 || size[4] != 5 || size[5] != 36 {
		t.Fatalf("circuits by size %v, want 5 with four and 36 with five", size)
	}
	for s := range Set(1 << 8) {
		if s.Len() <= 3 && !m.Indep[s] {
			t.Fatalf("%b is dependent, so V_8 is not simple", s)
		}
	}
	checkLaws(t, m)
	if _, err := Sparse(8, 4, []Set{0b1111, 0b11110}); err == nil {
		t.Fatal("two sets with three common elements gave a matroid")
	}
}

func TestFano(t *testing.T) {
	m := Binary([]uint32{1, 2, 3, 4, 5, 6, 7})
	three := 0
	for _, c := range m.Circuits() {
		if c.Len() == 3 {
			three++
		}
	}
	if m.Rank() != 3 || len(m.Bases()) != 28 || three != 7 {
		t.Fatalf("rank %d, %d bases, %d lines", m.Rank(), len(m.Bases()), three)
	}
	checkLaws(t, m)
	u := Uniform(2, 4)
	if len(u.Bases()) != 6 || len(u.Circuits()) != 4 {
		t.Fatalf("U_{2,4} has %d bases and %d circuits", len(u.Bases()), len(u.Circuits()))
	}
	checkLaws(t, u)
}

// onTime reports whether the jobs in s can be done by their deadlines: N_t(s) <= t for each t.
func onTime(deadline []int, s Set) bool {
	for t := 1; t <= len(deadline); t++ {
		n := 0
		for j, d := range deadline {
			if s.Has(j) && d <= t {
				n++
			}
		}
		if n > t {
			return false
		}
	}
	return true
}

func TestJobs(t *testing.T) {
	deadline := []int{2, 1, 2, 3}
	profit := []float64{8, 6, 5, 3}
	m, err := New(4, func(s Set) bool { return onTime(deadline, s) })
	if err != nil {
		t.Fatal(err)
	}
	const a, b, c, d = 1, 2, 4, 8
	if !slices.Equal(m.Bases(), []Set{a | b | d, a | c | d, b | c | d}) {
		t.Fatalf("bases %b", m.Bases())
	}
	x := Greedy(4, func(s Set) bool { return m.Indep[s] }, profit)
	if x != a|b|d || Weight(profit, x) != 17 {
		t.Fatalf("greedy took %b with profit %v", x, Weight(profit, x))
	}
}

// best returns the largest weight of a base of m.
func best(m *Matroid, w []float64) float64 {
	b := Weight(w, m.Bases()[0])
	for _, s := range m.Bases() {
		b = max(b, Weight(w, s))
	}
	return b
}

func TestKruskal(t *testing.T) {
	r := rand.New(rand.NewPCG(8, 6))
	for range 200 {
		nv := 2 + r.IntN(5)
		var edges [][2]int
		for x := range nv {
			for y := x + 1; y < nv; y++ {
				if len(edges) < 12 && r.IntN(3) > 0 {
					edges = append(edges, [2]int{x, y})
				}
			}
		}
		w := make([]float64, len(edges))
		for i := range w {
			w[i] = float64(r.IntN(7) - 2)
		}
		m := Graphic(nv, edges)
		x := Greedy(len(edges), func(s Set) bool { return isForest(nv, edges, s) }, w)
		if !slices.Contains(m.Bases(), x) || Weight(w, x) != best(m, w) {
			t.Fatalf("edges %v, weights %v: greedy gave %b of weight %v, the best base weighs %v",
				edges, w, x, Weight(w, x), best(m, w))
		}
	}
}

// TestGreedyRecognizes checks both halves of the theorem of Rado and Edmonds on four elements: on each matroid the
// greedy algorithm finds a best base for random weights, and on each other family with (I1) and (I2) the weights
// of the proof make it fail.
func TestGreedyRecognizes(t *testing.T) {
	const n = 4
	r := rand.New(rand.NewPCG(4, 4))
	failures := 0
	for f := Family(1); f < 1<<(1<<n); f += 2 {
		tab := f.table(n)
		closed := true
		for s := range tab {
			for i := range n {
				if tab[s] && Set(s).Has(i) && !tab[s&^(1<<i)] {
					closed = false
				}
			}
		}
		if !closed {
			continue
		}
		indep := func(s Set) bool { return tab[s] }
		if Laws(n, tab) == nil {
			m := fromFamily(t, n, f)
			for range 5 {
				w := make([]float64, n)
				for i := range w {
					w[i] = float64(r.IntN(4))
				}
				if x := Greedy(n, indep, w); Weight(w, x) != best(m, w) {
					t.Fatalf("family %b, weights %v: greedy gave %v, not %v", f, w, Weight(w, x), best(m, w))
				}
			}
			continue
		}
		// Find I and J that break (I3), and give weight 1 to I and t to J \ I.
		found := false
		for i := range Set(1 << n) {
			for j := range Set(1 << n) {
				if found || !tab[i] || !tab[j] || i.Len() >= j.Len() {
					continue
				}
				ok := false
				for e := range n {
					if j.Has(e) && !i.Has(e) && tab[i|1<<e] {
						ok = true
					}
				}
				if ok {
					continue
				}
				found = true
				p, q := float64((i &^ j).Len()), float64((j &^ i).Len())
				tt := (p/q + 1) / 2
				w := make([]float64, n)
				for e := range n {
					switch {
					case i.Has(e):
						w[e] = 1
					case j.Has(e):
						w[e] = tt
					}
				}
				x := Greedy(n, indep, w)
				// The best maximal member: the largest weight of a member that no other member contains.
				top := 0.0
				for s := range Set(1 << n) {
					maximal := tab[s]
					for e := range n {
						if tab[s] && !s.Has(e) && tab[s|1<<e] {
							maximal = false
						}
					}
					if maximal {
						top = max(top, Weight(w, s))
					}
				}
				if Weight(w, x) >= top {
					t.Fatalf("family %b: the weights %v do not make the greedy algorithm fail", f, w)
				}
				failures++
			}
		}
		if !found {
			t.Fatalf("family %b breaks (I3) but no pair was found", f)
		}
	}
	if failures == 0 {
		t.Fatal("no family failed")
	}
}
