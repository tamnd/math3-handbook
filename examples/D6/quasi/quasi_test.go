package quasi

import (
	"testing"
)

func sum(terms ...QSym) QSym {
	r := QSym{}
	for _, t := range terms {
		r = r.Add(t, 1)
	}
	return r
}

func scale(f QSym, c int64) QSym { return QSym{}.Add(f, c) }

func TestCompositions(t *testing.T) {
	if len(Compositions(0)) != 1 {
		t.Fatal("one composition of 0")
	}
	for n := 1; n <= 8; n++ {
		cs := Compositions(n)
		if len(cs) != 1<<(n-1) {
			t.Fatalf("n=%d: %d compositions", n, len(cs))
		}
		for _, a := range cs {
			if b := FromSet(n, a.Set()); b.Key() != a.Key() {
				t.Fatalf("D does not invert: %v %v", a, b)
			}
		}
	}
}

func TestProducts(t *testing.T) {
	c := func(p ...int) Composition { return Composition(p) }
	got := M(c(1)).Mul(M(c(2)))
	want := sum(M(c(1, 2)), M(c(2, 1)), M(c(3)))
	if !got.Equal(want) {
		t.Fatalf("M1 M2 = %v", got)
	}
	got = M(c(1)).Mul(M(c(1, 1)))
	want = sum(M(c(2, 1)), M(c(1, 2)), scale(M(c(1, 1, 1)), 3))
	if !got.Equal(want) {
		t.Fatalf("M1 M11 = %v", got)
	}
	if !F(3, []int{2}).Equal(sum(M(c(2, 1)), M(c(1, 1, 1)))) {
		t.Fatal("F21")
	}
	// m_21 = M_21 + M_12 lies in QSym, and the inversion of F gives M back.
	for n := 1; n <= 5; n++ {
		for _, a := range Compositions(n) {
			f := ToF(M(a))
			back := QSym{}
			for k, v := range f {
				b := ParseKey(k)
				back = back.Add(F(n, b.Set()), v)
			}
			if !back.Equal(M(a)) {
				t.Fatalf("inversion fails at %v", a)
			}
		}
	}
}

// posets4 lists all partial orders on {0, 1, 2, 3}.
func posets4() []Poset {
	var pairs [][2]int
	for s := 0; s < 4; s++ {
		for u := 0; u < 4; u++ {
			if s != u {
				pairs = append(pairs, [2]int{s, u})
			}
		}
	}
	var out []Poset
	for mask := 0; mask < 1<<len(pairs); mask++ {
		less := make([][]bool, 4)
		for i := range less {
			less[i] = make([]bool, 4)
		}
		for i, pr := range pairs {
			if mask&(1<<i) != 0 {
				less[pr[0]][pr[1]] = true
			}
		}
		ok := true
		for a := 0; a < 4 && ok; a++ {
			for b := 0; b < 4 && ok; b++ {
				if less[a][b] && less[b][a] {
					ok = false
				}
				for d := 0; d < 4 && ok; d++ {
					if less[a][b] && less[b][d] && !less[a][d] {
						ok = false
					}
				}
			}
		}
		if ok {
			out = append(out, Poset{N: 4, Less: less})
		}
	}
	return out
}

func perms(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range perms(n - 1) {
		for i := 0; i <= len(p); i++ {
			q := append(append(append([]int{}, p[:i]...), n), p[i:]...)
			out = append(out, q)
		}
	}
	return out
}

func TestFundamentalLemma(t *testing.T) {
	ps := posets4()
	if len(ps) != 219 {
		t.Fatalf("%d posets on 4 elements, want 219", len(ps))
	}
	cases := 0
	for _, p := range ps {
		for _, theta := range perms(4) {
			if !p.PPartitions(theta).Equal(p.ByLinearExtensions(theta)) {
				t.Fatalf("lemma fails: %v %v", p.Less, theta)
			}
			cases++
		}
	}
	if cases != 5256 {
		t.Fatal(cases)
	}
}

func TestVPoset(t *testing.T) {
	// a = 0 is below b = 1 and c = 2.
	v := Poset{N: 3, Less: [][]bool{{false, true, true}, {false, false, false}, {false, false, false}}}
	nat := v.ByLinearExtensions([]int{1, 2, 3})
	if !nat.Equal(sum(F(3, nil), F(3, []int{2}))) {
		t.Fatal("natural labelling")
	}
	str := v.ByLinearExtensions([]int{3, 1, 2})
	if !str.Equal(sum(F(3, []int{1}), F(3, []int{1, 2}))) {
		t.Fatal("strict labelling")
	}
}

func TestShuffle(t *testing.T) {
	// The disjoint union of the chains 2 < 1 and 3 carries the words 21, 3.
	p := Poset{N: 3, Less: [][]bool{{false, true, false}, {false, false, false}, {false, false, false}}}
	got := p.ByLinearExtensions([]int{2, 1, 3})
	want := sum(F(3, []int{1}), F(3, []int{2}), F(3, []int{1, 2}))
	if !got.Equal(want) || !got.Equal(F(2, []int{1}).Mul(F(1, nil))) {
		t.Fatalf("shuffle of 21 and 3: %v", got)
	}
}

func partitions(n, max int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for p := min(n, max); p >= 1; p-- {
		for _, rest := range partitions(n-p, p) {
			out = append(out, append([]int{p}, rest...))
		}
	}
	return out
}

func contains(lam, mu []int) bool {
	if len(mu) > len(lam) {
		return false
	}
	for i, m := range mu {
		if m > lam[i] {
			return false
		}
	}
	return true
}

func TestSkewByDescents(t *testing.T) {
	// All λ/μ with 1 ≤ |λ/μ| = m ≤ 5 and |λ| ≤ 2m + 2.
	pairs := 0
	for m := 1; m <= 5; m++ {
		for n := m; n <= 2*m+2; n++ {
			for _, lam := range partitions(n, n) {
				for _, mu := range partitions(n-m, n-m) {
					if !contains(lam, mu) {
						continue
					}
					if !SkewSchur(lam, mu).Equal(ByDescents(lam, mu)) {
						t.Fatalf("descent expansion fails: %v/%v", lam, mu)
					}
					pairs++
				}
			}
		}
	}
	if pairs != 1872 {
		t.Fatalf("%d pairs, want 1872", pairs)
	}
}

func TestStandardize(t *testing.T) {
	u := map[Cell]int{{0, 2}: 1, {0, 3}: 2, {1, 0}: 1, {1, 1}: 1, {1, 2}: 3}
	pos := Standardize(u)
	want := []Cell{{1, 0}, {1, 1}, {0, 2}, {0, 3}, {1, 2}}
	for i := range want {
		if pos[i] != want[i] {
			t.Fatalf("std = %v", pos)
		}
	}
	if d := TableauDes(pos); len(d) != 1 || d[0] != 4 {
		t.Fatalf("Des = %v", d)
	}
}

func TestMajorIndex(t *testing.T) {
	for n := 1; n <= 9; n++ {
		for _, lam := range partitions(n, n) {
			a, b := MajorIndexSum(lam), HookFormula(lam)
			if len(a) != len(b) {
				t.Fatalf("%v: %v %v", lam, a, b)
			}
			for i := range a {
				if a[i] != b[i] {
					t.Fatalf("%v: %v %v", lam, a, b)
				}
			}
		}
	}
	got := MajorIndexSum([]int{3, 2})
	want := Poly{0, 0, 1, 1, 1, 1, 1}
	for i := range want {
		if got[i] != want[i] {
			t.Fatalf("shape 32: %v", got)
		}
	}
}

func TestRibbons(t *testing.T) {
	memo := map[string]QSym{}
	ribbon := func(a Composition) QSym {
		if r, ok := memo[a.Key()]; ok {
			return r
		}
		memo[a.Key()] = Ribbon(a)
		return memo[a.Key()]
	}
	lam, mu := RibbonShape(Composition{2, 1, 3})
	if len(lam) != 3 || lam[0] != 4 || lam[1] != 2 || lam[2] != 2 || mu[0] != 1 || mu[1] != 1 || mu[2] != 0 {
		t.Fatalf("ribbon of 213: %v/%v", lam, mu)
	}
	// <r_213, h_1^6> is the coefficient of M_111111, the number of w in S_6
	// with Des(w) = {2, 3}.
	words := 0
	for _, w := range perms(6) {
		if d := Des(w); len(d) == 2 && d[0] == 2 && d[1] == 3 {
			words++
		}
	}
	if c := ribbon(Composition{2, 1, 3})[Composition{1, 1, 1, 1, 1, 1}.Key()]; c != 26 || words != 26 {
		t.Fatalf("<r_213, h_1^6> = %d, %d words, want 26", c, words)
	}
	for n := 1; n <= 6; n++ {
		for _, a := range Compositions(n) {
			alt := QSym{}
			for _, b := range Compositions(n) {
				if subset(b.Set(), a.Set()) {
					s := int64(1)
					if (len(a)-len(b))%2 != 0 {
						s = -1
					}
					alt = alt.Add(HProduct(b), s)
				}
			}
			if !ribbon(a).Equal(alt) {
				t.Fatalf("alternating sum fails at %v", a)
			}
		}
	}
	// r_α r_β = r_{αβ} + r_{α⊙β}.
	for n := 2; n <= 6; n++ {
		for k := 1; k < n; k++ {
			for _, a := range Compositions(k) {
				for _, b := range Compositions(n - k) {
					ab := append(append(Composition{}, a...), b...)
					near := append(append(Composition{}, a[:len(a)-1]...), a[len(a)-1]+b[0])
					near = append(near, b[1:]...)
					if !ribbon(a).Mul(ribbon(b)).Equal(sum(ribbon(ab), ribbon(near))) {
						t.Fatalf("product rule fails at %v %v", a, b)
					}
				}
			}
		}
	}
}

func TestStar(t *testing.T) {
	star := Graph{N: 4, Edges: [][2]int{{0, 1}, {0, 2}, {0, 3}}}
	x := star.Chromatic()
	want := sum(EProduct([]int{2, 1, 1}), scale(EProduct([]int{2, 2}), -2),
		scale(EProduct([]int{3, 1}), 5), scale(EProduct([]int{4}), 4))
	if !x.Equal(want) {
		t.Fatalf("star: %v", x)
	}
	if x["3,1"] != 1 || x["2,1,1"] != 6 || x["1,1,1,1"] != 24 || x["2,2"] != 0 {
		t.Fatalf("star coefficients: %v", x)
	}
}

// allGraphs lists the graphs on n labelled vertices.
func allGraphs(n int) []Graph {
	var es [][2]int
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			es = append(es, [2]int{i, j})
		}
	}
	var out []Graph
	for mask := 0; mask < 1<<len(es); mask++ {
		g := Graph{N: n}
		for i, e := range es {
			if mask&(1<<i) != 0 {
				g.Edges = append(g.Edges, e)
			}
		}
		out = append(out, g)
	}
	return out
}

func TestChromaticByOrientations(t *testing.T) {
	for n := 1; n <= 4; n++ {
		for _, g := range allGraphs(n) {
			if !g.Chromatic().Equal(g.ByOrientations()) {
				t.Fatalf("orientation expansion fails: %v", g)
			}
		}
	}
}

// phi sends F_{n,[m]} to t(t-1)^{n-1-m} and the other F_{n,D} to 0.
func phi(f QSym) Poly {
	r := Poly{0}
	for k, c := range ToF(f) {
		a := ParseKey(k)
		n, d := a.Size(), a.Set()
		term := Poly{c}
		if n > 0 {
			m := len(d)
			if m > 0 && d[m-1] != m {
				continue
			}
			term = polyMul(term, Poly{0, 1})
			for i := 0; i < n-1-m; i++ {
				term = polyMul(term, Poly{-1, 1})
			}
		}
		for len(r) < len(term) {
			r = append(r, 0)
		}
		for i, x := range term {
			r[i] += x
		}
	}
	return trim(r)
}

func TestSinks(t *testing.T) {
	for _, lam := range [][]int{{1}, {2, 1}, {3, 1, 1}, {2, 2}} {
		got := phi(EProduct(lam))
		if len(got) != len(lam)+1 || got[len(lam)] != 1 {
			t.Fatalf("phi(e_%v) = %v", lam, got)
		}
	}
	for n := 1; n <= 5; n++ {
		for _, g := range allGraphs(n) {
			want := Poly{0}
			for _, arcs := range g.AcyclicOrientations() {
				out := make([]bool, n)
				for _, a := range arcs {
					out[a[0]] = true
				}
				s := 0
				for _, o := range out {
					if !o {
						s++
					}
				}
				for len(want) <= s {
					want = append(want, 0)
				}
				want[s]++
			}
			got := phi(g.Chromatic())
			if len(got) != len(want) {
				t.Fatalf("sinks: %v %v %v", g, got, want)
			}
			for i := range got {
				if got[i] != want[i] {
					t.Fatalf("sinks: %v %v %v", g, got, want)
				}
			}
		}
	}
}
