package npsets

import (
	"math/rand/v2"
	"slices"
	"testing"
)

func words(n int) [][]int {
	var all [][]int
	for v := range 1 << n {
		x := make([]int, n)
		for i := range x {
			x[i] = v >> (n - 1 - i) & 1
		}
		all = append(all, x)
	}
	return all
}

func value(x []int) int {
	v := 0
	for _, a := range x {
		v = 2*v + a
	}
	return v
}

// The machine has one accepting path for each of the divisors 3 and 5, and the formula has one
// satisfying assignment for each accepting path, with the snapshots of this path.
func TestFormulaAndMachine(t *testing.T) {
	for n := 0; n <= 6; n++ {
		f := NewShort(n, true)
		if f.Vars != 266*n+164 || len(f.Clauses)+n != 878*n+509 { // 962 and 3143 for n = 3
			t.Fatal(n, f.Vars, len(f.Clauses)+n)
		}
		for _, x := range words(n) {
			want := map[string]bool{}
			paths := Paths(x, func(path []Snapshot) { want[key(path)] = true })
			direct := 0
			for _, m := range []int{3, 5} {
				if value(x)%m == 0 {
					direct++
				}
			}
			if paths != direct || len(want) != paths {
				t.Fatal(x, paths, direct)
			}
			got := f.WithInput(x).Count(func(a []bool) {
				path := make([]Snapshot, Steps(n))
				for s := range path {
					bit := func(vars []int) []bool {
						var b []bool
						for _, v := range vars {
							b = append(b, a[v])
						}
						return b
					}
					path[s] = Snapshot{number(bit(f.State(s + 1))), number(bit(f.In(s + 1))),
						number(bit(f.Work(s + 1))), number(bit(f.Choice(s + 1)))}
				}
				if !want[key(path)] {
					t.Fatal(x, path)
				}
			})
			if got != paths {
				t.Fatal(x, got, paths)
			}
		}
	}
}

func key(path []Snapshot) string {
	var b []byte
	for _, s := range path {
		b = append(b, byte(s.State), byte(s.In), byte(s.Work), byte(s.Choice))
	}
	return string(b)
}

// The positions and the last visits that Pos and Last give are those of the machine.
func TestLast(t *testing.T) {
	for n := range 8 {
		seen := map[int]int{}
		for s := 1; s <= Steps(n); s++ {
			if Last(n, s) != seen[Pos(n, s)] {
				t.Fatal(n, s)
			}
			seen[Pos(n, s)] = s
		}
	}
	if Steps(3) != 8 || Last(3, 5) != 3 || Last(3, 6) != 2 || Last(3, 7) != 1 || Last(3, 8) != 0 {
		t.Fatal("example")
	}
}

// ex:npcr-snapshots: the path on 110, and the number of paths on 1111 and 111.
func TestExampleSnapshots(t *testing.T) {
	if Paths([]int{1, 1, 1, 1}, nil) != 2 || Paths([]int{1, 1, 1}, nil) != 0 {
		t.Fatal("15 and 7")
	}
	want := []Snapshot{{0, 1, 2, 0}, {0, 1, 2, 1}, {0, 0, 2, 0}, {0, 2, 2, 0}, {1, 0, 0, 0}, {1, 1, 1, 0}, {2, 1, 0, 0}, {1, 2, 2, 0}}
	if n := Paths([]int{1, 1, 0}, func(p []Snapshot) {
		if !slices.Equal(p, want) {
			t.Fatal(p)
		}
	}); n != 1 {
		t.Fatal("6 = 3 * 2 has one path")
	}
}

// exr:npcr-clause-count: the formula with full trees.
func TestTreeClauses(t *testing.T) {
	for n := range 5 {
		f := NewShort(n, false)
		if len(f.Clauses) != TreeClauses(n) {
			t.Fatal(n, len(f.Clauses), TreeClauses(n))
		}
	}
	if TreeClauses(3)+3 != 204468 || NewShort(3, false).Vars != 68230 {
		t.Fatal("n = 3")
	}
	// A condition with m variables has 2^m - 1 new variables and 3 * 2^m - 3 clauses.
	for m := 1; m <= 8; m++ {
		f := CNF{Vars: m}
		vars := make([]int, m)
		for i := range vars {
			vars[i] = i + 1
		}
		g := func(x []bool) bool { return number(x)%3 == 1 }
		f.Condition(vars, g, false)
		if f.Vars-m != 1<<m-1 || len(f.Clauses) != 3<<m-3 {
			t.Fatal(m, f.Vars, len(f.Clauses))
		}
		want := 0
		for v := range 1 << m {
			if v%3 == 1 {
				want++
			}
		}
		if got := f.Count(nil); got != want {
			t.Fatal(m, got, want)
		}
	}
}

// A condition that is always true needs no clause, and one that is never true gives a formula
// without a satisfying assignment, with and without shared nodes.
func TestConstantCondition(t *testing.T) {
	for m := 1; m <= 4; m++ {
		for _, merge := range []bool{false, true} {
			for _, value := range []bool{false, true} {
				f := CNF{Vars: m}
				vars := make([]int, m)
				for i := range vars {
					vars[i] = i + 1
				}
				f.Condition(vars, func([]bool) bool { return value }, merge)
				want := 0
				if value {
					want = 1 << m
				}
				if got := f.Count(nil); got != want {
					t.Fatal(m, merge, value, got, want)
				}
			}
		}
	}
}

func TestPad(t *testing.T) {
	r := rand.New(rand.NewPCG(2, 14))
	for range 200 {
		f := Random3(5, r.IntN(30), r)
		y := make([]int, r.IntN(6))
		for i := range y {
			y[i] = r.IntN(2)
		}
		sat := f.Count(nil) > 0
		g, h := Pad(f, y), Pad3(f, y)
		if !slices.Equal(Unpad(g), y) || !slices.Equal(Unpad(h), y) {
			t.Fatal(f, y)
		}
		if (g.Count(nil) > 0) != sat || (len(y) <= 2 && (h.Count(nil) > 0) != sat) {
			t.Fatal("the padded formula is different")
		}
	}
}

func TestPadGraphs(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 14))
	paths, cliques := 0, 0
	for range 200 {
		g := make(Graph, 0).grow(1 + r.IntN(6))
		for a := range g {
			for b := range a {
				if r.IntN(5) < 2 {
					g.join(a, b)
				}
			}
		}
		y := make([]int, r.IntN(3))
		for i := range y {
			y[i] = r.IntN(2)
		}
		k := 1 + r.IntN(4)
		h, k2 := PadClique(g, k, y)
		if !slices.Equal(UnpadClique(h), y) || h.HasClique(k2) != g.HasClique(k) {
			t.Fatal(g, k, y)
		}
		p := PadPath(g, y)
		if !slices.Equal(UnpadPath(p), y) || p.HasPath() != g.HasPath() {
			t.Fatal(g, y)
		}
		if g.HasPath() {
			paths++
		}
		if g.HasClique(k) {
			cliques++
		}
	}
	if paths < 50 || cliques < 50 || paths > 150 || cliques > 150 {
		t.Fatal("too few graphs of one kind", paths, cliques)
	}
}

func TestPruned(t *testing.T) {
	const m, bound = 10, 5
	r := rand.New(rand.NewPCG(1982, 1991))
	yes := 0
	for range 200 {
		f := Random3(m, 43, r)
		first, sat := uint(0), false
		for a := range uint(1) << m {
			if f.Holds(a) {
				first, sat = a, true
				break
			}
		}
		if sat != (f.Count(nil) > 0) {
			t.Fatal(f)
		}
		a, found, levels := Pruned(m, bound, Labels(m, bound, 9, f.Holds, r), f.Holds)
		if found != sat || sat && a != first {
			t.Fatal(f, a, first)
		}
		for _, l := range levels {
			if len(l.Kept) > bound || len(l.Before) > 2*bound {
				t.Fatal(levels)
			}
		}
		if sat {
			yes++
		}
	}
	if yes != 152 {
		t.Fatal(yes, "of 200 formulas are satisfiable")
	}
}

// exr:npcr-compute-pruning: the number of labels that the search computes.
func TestCompute(t *testing.T) {
	r := rand.New(rand.NewPCG(20, 26))
	// The table in the solution: ten times the mean, and the maximum.
	want := map[[2]int][2]int{{8, 4}: {509, 54}, {8, 8}: {849, 94}, {12, 4}: {831, 86},
		{12, 8}: {1492, 158}, {16, 4}: {1154, 118}, {16, 8}: {2107, 220}}
	for _, m := range []int{8, 12, 16} {
		for _, bound := range []int{4, 8} {
			sum, most := 0, 0
			for range 50 {
				f := Random3(m, 43*m/10, r)
				steps := 0
				_, _, levels := Pruned(m, bound, Labels(m, bound, 9, f.Holds, r), f.Holds)
				for _, l := range levels {
					steps += len(l.Before)
				}
				sum, most = sum+steps, max(most, steps)
			}
			if w := want[[2]int{m, bound}]; (sum+2)/5 != w[0] || most != w[1] {
				t.Errorf("m = %d, bound %d: ten times the mean is %d / 5, and the most is %d", m, bound, sum, most)
			}
			t.Logf("m = %d, bound %d: mean %.1f, most %d, of at most %d; the tree has %d nodes",
				m, bound, float64(sum)/50, most, 2*bound*m, 1<<(m+1)-2)
		}
	}
}

func TestPratt(t *testing.T) {
	for p := int64(2); p < 600; p++ {
		prime := true
		for d := int64(2); d*d <= p; d++ {
			prime = prime && p%d != 0
		}
		if c, ok := Prove(p); ok != prime || ok && !c.Check() {
			t.Fatal(p)
		}
	}
	// ex:npcr-10403
	a, b := Cert{101, 2, []Cert{{P: 2}, {5, 2, []Cert{{P: 2}}}}}, Cert{103, 5, []Cert{{P: 2}, {3, 2, []Cert{{P: 2}}}, {17, 3, []Cert{{P: 2}}}}}
	if a.P*b.P != 10403 || !a.Check() || !b.Check() || a.Numbers() != 4 || b.Numbers() != 6 {
		t.Fatal("proofs")
	}
	got := []int64{Pow(2, 50, 101), Pow(2, 20, 101), Pow(5, 51, 103), Pow(5, 34, 103), Pow(5, 6, 103), Pow(2, 2, 5), Pow(3, 8, 17)}
	if !slices.Equal(got, []int64{100, 95, 102, 56, 72, 4, 16}) {
		t.Fatal(got)
	}
}
