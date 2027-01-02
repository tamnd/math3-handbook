package slides

import (
	"fmt"
	"math/rand"
	"slices"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D6/rsk"
	"github.com/tamnd/math3-handbook/examples/D6/schur"
)

// subPartitions returns the partitions μ ⊆ λ.
func subPartitions(lam rsk.Partition) []rsk.Partition {
	var out []rsk.Partition
	var rec func(i int, cur rsk.Partition)
	rec = func(i int, cur rsk.Partition) {
		out = append(out, slices.Clone(cur))
		if i == len(lam) {
			return
		}
		hi := lam[i]
		if i > 0 {
			hi = min(hi, cur[i-1])
		}
		for v := 1; v <= hi; v++ {
			rec(i+1, append(slices.Clone(cur), v))
		}
	}
	rec(0, rsk.Partition{})
	return out
}

// skewShapes calls f for each pair λ ⊇ μ with |λ| ≤ maxLam and
// 1 ≤ |λ/μ| ≤ maxCells.
func skewShapes(maxLam, maxCells int, f func(lam, mu rsk.Partition)) {
	for n := 1; n <= maxLam; n++ {
		for _, lam := range rsk.Partitions(n) {
			for _, mu := range subPartitions(lam) {
				k := n - mu.Size()
				if k >= 1 && k <= maxCells {
					f(lam, mu)
				}
			}
		}
	}
}

func part(p rsk.Partition, i int) int {
	if i < len(p) {
		return p[i]
	}
	return 0
}

// skewCells returns the cells of λ/μ row by row.
func skewCells(lam, mu rsk.Partition) []Cell {
	var cs []Cell
	for i := range lam {
		for j := part(mu, i); j < lam[i]; j++ {
			cs = append(cs, Cell{i, j})
		}
	}
	return cs
}

func emptySkew(lam rsk.Partition) Skew {
	s := make(Skew, len(lam))
	for i := range lam {
		s[i] = make([]int, lam[i])
	}
	return s
}

// semistandard calls f for each semistandard skew tableau of shape λ/μ with
// entries at most m. The skew tableau is reused.
func semistandard(lam, mu rsk.Partition, m int, f func(Skew)) {
	s := emptySkew(lam)
	cs := skewCells(lam, mu)
	var rec func(k int)
	rec = func(k int) {
		if k == len(cs) {
			f(s)
			return
		}
		i, j := cs[k].Row, cs[k].Col
		lo := 1
		if j > part(mu, i) {
			lo = s[i][j-1]
		}
		if i > 0 && j >= part(mu, i-1) {
			lo = max(lo, s[i-1][j]+1)
		}
		for v := lo; v <= m; v++ {
			s[i][j] = v
			rec(k + 1)
		}
		s[i][j] = 0
	}
	rec(0)
}

// standard calls f for each standard skew tableau of shape λ/μ. The skew
// tableau is reused.
func standard(lam, mu rsk.Partition, f func(Skew)) {
	s := emptySkew(lam)
	cs := skewCells(lam, mu)
	n := len(cs)
	var rec func(v int)
	rec = func(v int) {
		if v > n {
			f(s)
			return
		}
		for _, c := range cs {
			i, j := c.Row, c.Col
			if s[i][j] != 0 {
				continue
			}
			if j > part(mu, i) && s[i][j-1] == 0 {
				continue
			}
			if i > 0 && j >= part(mu, i-1) && s[i-1][j] == 0 {
				continue
			}
			s[i][j] = v
			rec(v + 1)
			s[i][j] = 0
		}
	}
	rec(1)
}

// tableaux returns the semistandard tableaux of shape λ with entries at most m.
func tableaux(lam rsk.Partition, m int) []rsk.Tableau {
	var out []rsk.Tableau
	semistandard(lam, nil, m, func(s Skew) {
		t, _ := s.Tableau()
		out = append(out, rsk.Tableau(t).Copy())
	})
	return out
}

// allTableaux returns the semistandard tableaux with n cells and entries at most m.
func allTableaux(n, m int) []rsk.Tableau {
	var out []rsk.Tableau
	for _, lam := range rsk.Partitions(n) {
		out = append(out, tableaux(lam, m)...)
	}
	return out
}

// words calls f on each word of length n in the letters 1, ..., m.
func words(n, m int, f func([]int)) {
	w := make([]int, n)
	var rec func(k int)
	rec = func(k int) {
		if k == n {
			f(w)
			return
		}
		for a := 1; a <= m; a++ {
			w[k] = a
			rec(k + 1)
		}
	}
	rec(0)
}

func permutations(n int, f func([]int)) {
	w := make([]int, n)
	used := make([]bool, n+1)
	var rec func(k int)
	rec = func(k int) {
		if k == n {
			f(w)
			return
		}
		for a := 1; a <= n; a++ {
			if !used[a] {
				used[a] = true
				w[k] = a
				rec(k + 1)
				used[a] = false
			}
		}
	}
	rec(0)
}

func key(t rsk.Tableau) string { return FromTableau(t).String() }

func pOf(w []int) rsk.Tableau {
	p, _ := rsk.RS(w)
	return p
}

// TestSlide checks Proposition 7.2 for all skew shapes with |λ| ≤ 10 and at
// most 6 cells: each slide gives a semistandard skew tableau of shape
// (λ∖d)/(μ∖c), and the reverse slide from d undoes it and stops at c.
func TestSlide(t *testing.T) {
	count := 0
	check := func(s Skew) {
		for _, c := range s.InnerCorners() {
			u, d, err := Slide(s, c)
			if err != nil || !u.IsSemistandard() {
				t.Fatalf("slide of %v at %v: %v %v", s, c, u, err)
			}
			if u.Size() != s.Size() {
				t.Fatalf("slide of %v changed the size", s)
			}
			v, c2, err := ReverseSlide(u, d)
			if err != nil || c2 != c || v.String() != s.String() {
				t.Fatalf("reverse slide of %v from %v: %v at %v, want %v", u, d, v, c2, s)
			}
			count++
		}
		for _, d := range s.OuterCells() {
			u, c, err := ReverseSlide(s, d)
			if err != nil || !u.IsSemistandard() {
				t.Fatalf("reverse slide of %v at %v: %v", s, d, u)
			}
			v, d2, err := Slide(u, c)
			if err != nil || d2 != d || v.String() != s.trim().String() {
				t.Fatalf("slide of %v from %v: %v at %v, want %v", u, c, v, d2, s)
			}
		}
	}
	skewShapes(10, 6, func(lam, mu rsk.Partition) {
		standard(lam, mu, check)
		semistandard(lam, mu, 3, check)
	})
	t.Logf("%d slides checked", count)
}

// TestTie shows the fault when the right neighbor moves in a tie.
func TestTie(t *testing.T) {
	s := Skew{{0, 1}, {1, 2}}
	u, _, _ := Slide(s, Cell{0, 0})
	if u.String() != "1 1 | 2" {
		t.Fatalf("got %v", u)
	}
	wrong := Skew{{1, 2}, {1}} // the right 1 moved left, then 2 moved up
	if wrong.IsSemistandard() {
		t.Fatal("the wrong choice should put 1 over 1")
	}
}

// TestSlideKnuth checks Proposition 7.4: no move changes P of the reading
// word, for all skew shapes with |λ| ≤ 9 and at most 6 cells.
func TestSlideKnuth(t *testing.T) {
	moves := 0
	check := func(s Skew) {
		p := key(pOf(s.ReadingWord()))
		for _, c := range s.InnerCorners() {
			steps, _, _ := SlideSteps(s, c)
			for _, u := range steps {
				if key(pOf(u.ReadingWord())) != p {
					t.Fatalf("a move in %v changed the class", s)
				}
				moves++
			}
		}
	}
	skewShapes(9, 6, func(lam, mu rsk.Partition) {
		standard(lam, mu, check)
		semistandard(lam, mu, 3, check)
	})
	t.Logf("%d positions of the hole checked", moves)
}

// TestAllOrders checks Theorem 7.4 for all skew shapes with |λ| ≤ 10 and at
// most 6 cells: every order of slides ends in P(w(T)).
func TestAllOrders(t *testing.T) {
	var fillings, orders int64
	check := func(s Skew) {
		ends, n := AllRectifications(s)
		want := key(pOf(s.ReadingWord()))
		if len(ends) != 1 {
			t.Fatalf("%v has %d ends", s, len(ends))
		}
		for k := range ends {
			if k != want {
				t.Fatalf("%v rectifies to %v, want %v", s, k, want)
			}
		}
		fillings++
		orders += n
	}
	skewShapes(10, 6, func(lam, mu rsk.Partition) {
		standard(lam, mu, check)
		semistandard(lam, mu, 3, check)
	})
	t.Logf("%d skew tableaux, %d orders of slides", fillings, orders)
}

// TestRandomOrders rectifies 200 random standard skew tableaux in all orders.
func TestRandomOrders(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	var shapes [][2]rsk.Partition
	skewShapes(14, 8, func(lam, mu rsk.Partition) {
		if mu.Size() >= 4 {
			shapes = append(shapes, [2]rsk.Partition{lam, mu})
		}
	})
	for k := 0; k < 200; k++ {
		sh := shapes[r.Intn(len(shapes))]
		lam, mu := sh[0], sh[1]
		s := emptySkew(lam)
		cs := skewCells(lam, mu)
		for v := 1; v <= len(cs); v++ {
			var free []Cell // cells whose left and upper neighbors are filled
			for _, c := range cs {
				i, j := c.Row, c.Col
				if s[i][j] == 0 && (j == part(mu, i) || s[i][j-1] != 0) &&
					(i == 0 || j < part(mu, i-1) || s[i-1][j] != 0) {
					free = append(free, c)
				}
			}
			c := free[r.Intn(len(free))]
			s[c.Row][c.Col] = v
		}
		if !s.IsSemistandard() {
			t.Fatalf("bad random filling %v", s)
		}
		ends, _ := AllRectifications(s)
		if len(ends) != 1 || key(pOf(s.ReadingWord())) != key(Rectify(s)) {
			t.Fatalf("%v has %d ends", s, len(ends))
		}
	}
}

// TestRestriction checks Lemma 7.3 for words of length at most 6 in the
// letters 1, ..., 4, and finds the smallest failure for a set that is not an
// interval.
func TestRestriction(t *testing.T) {
	restrict := func(w []int, in func(int) bool) []int {
		var v []int
		for _, a := range w {
			if in(a) {
				v = append(v, a)
			}
		}
		return v
	}
	for n := 0; n <= 6; n++ {
		words(n, 4, func(w []int) {
			for _, v := range rsk.KnuthNeighbors(w) {
				for lo := 1; lo <= 4; lo++ {
					for hi := lo; hi <= 4; hi++ {
						in := func(a int) bool { return lo <= a && a <= hi }
						if key(pOf(restrict(w, in))) != key(pOf(restrict(v, in))) {
							t.Fatalf("%v and %v differ on [%d, %d]", w, v, lo, hi)
						}
					}
				}
			}
		})
	}
	// the smallest failure: length 3, the set {1, 3}
	in := func(a int) bool { return a == 1 || a == 3 }
	found := ""
	for n := 0; n <= 3 && found == ""; n++ {
		words(n, 3, func(w []int) {
			for _, v := range rsk.KnuthNeighbors(w) {
				if found == "" && key(pOf(restrict(w, in))) != key(pOf(restrict(v, in))) {
					found = fmt.Sprint(w, v)
				}
			}
		})
	}
	if found != "[1 3 2] [3 1 2]" {
		t.Fatalf("smallest failure %q", found)
	}
}

// classes returns the Knuth classes of the words in ws, found by moves.
func classes(ws [][]int) [][]string {
	in := map[string]bool{}
	for _, w := range ws {
		in[fmt.Sprint(w)] = true
	}
	seen := map[string]bool{}
	var out [][]string
	for _, w := range ws {
		if seen[fmt.Sprint(w)] {
			continue
		}
		var cl []string
		queue := [][]int{w}
		seen[fmt.Sprint(w)] = true
		for len(queue) > 0 {
			u := queue[0]
			queue = queue[1:]
			cl = append(cl, fmt.Sprint(u))
			for _, v := range rsk.KnuthNeighbors(u) {
				k := fmt.Sprint(v)
				if !in[k] {
					panic("a move left the set")
				}
				if !seen[k] {
					seen[k] = true
					queue = append(queue, v)
				}
			}
		}
		sort.Strings(cl)
		out = append(out, cl)
	}
	return out
}

// TestClasses checks Theorem 7.3 on the rearrangements of 1 1 2 3 and on S_4,
// and the count f^λ of the words in a class.
func TestClasses(t *testing.T) {
	var ws [][]int
	words(4, 3, func(w []int) {
		c := [4]int{}
		for _, a := range w {
			c[a]++
		}
		if c[1] == 2 && c[2] == 1 && c[3] == 1 {
			ws = append(ws, slices.Clone(w))
		}
	})
	cls := classes(ws)
	for _, cl := range cls {
		t.Logf("class of size %d: %v", len(cl), cl)
	}
	if len(cls) != 5 {
		t.Fatalf("%d classes of 1123", len(cls))
	}
	var perms [][]int
	permutations(4, func(w []int) { perms = append(perms, slices.Clone(w)) })
	cl4 := classes(perms)
	if len(cl4) != 10 {
		t.Fatalf("%d classes in S_4", len(cl4))
	}
	// within each class P is constant, and different classes have different P
	for _, set := range [][][]int{ws, perms} {
		byP := map[string]int{}
		cls := classes(set)
		for _, w := range set {
			p := key(pOf(w))
			c := -1
			for i, cl := range cls {
				if slices.Contains(cl, fmt.Sprint(w)) {
					c = i
				}
			}
			if old, ok := byP[p]; ok && old != c {
				t.Fatalf("P does not determine the class of %v", w)
			}
			byP[p] = c
		}
		if len(byP) != len(classes(set)) {
			t.Fatalf("two classes with one P")
		}
	}
	// the class of T has f^λ words
	for n := 1; n <= 6; n++ {
		count := map[string]int{}
		words(n, 3, func(w []int) { count[key(pOf(w))]++ })
		for _, T := range allTableaux(n, 3) {
			if int64(count[key(T)]) != rsk.NumSYT(T.Shape()).Int64() {
				t.Fatalf("class of %v has %d words", T, count[key(T)])
			}
		}
	}
}

// TestProduct checks Proposition 7.5: the three products agree, with
// associativity and the unit, for tableaux with entries at most 3.
func TestProduct(t *testing.T) {
	var ts []rsk.Tableau
	for n := 0; n <= 4; n++ {
		ts = append(ts, allTableaux(n, 3)...)
	}
	for _, a := range ts {
		for _, b := range ts {
			p := ProductByWord(a, b)
			if key(p) != key(ProductByInsertion(a, b)) || key(p) != key(ProductBySlides(a, b)) {
				t.Fatalf("%v · %v: the three products differ", a, b)
			}
			if w := ProductSkew(a, b).ReadingWord(); !slices.Equal(w, append(a.ReadingWord(), b.ReadingWord()...)) {
				t.Fatalf("reading word of the skew tableau for %v · %v", a, b)
			}
		}
		if key(ProductByWord(a, nil)) != key(a) || key(ProductByWord(nil, a)) != key(a) {
			t.Fatalf("unit fails for %v", a)
		}
	}
	small := ts[:0:0]
	for _, a := range ts {
		if a.Size() <= 3 {
			small = append(small, a)
		}
	}
	for _, a := range small {
		for _, b := range small {
			for _, c := range small {
				if key(ProductByWord(ProductByWord(a, b), c)) != key(ProductByWord(a, ProductByWord(b, c))) {
					t.Fatalf("not associative: %v %v %v", a, b, c)
				}
			}
		}
	}
	// the example of the text
	T := rsk.Tableau{{1, 2, 2}, {3}}
	U := rsk.Tableau{{1, 3}, {2}}
	t.Logf("%v · %v = %v, skew %v", T, U, ProductByWord(T, U), ProductSkew(T, U))
}

// TestCommuting checks that the product is not commutative, and the center for two letters.
func TestCommuting(t *testing.T) {
	a, b := rsk.Tableau{{1}}, rsk.Tableau{{2}}
	if key(ProductByWord(a, b)) == key(ProductByWord(b, a)) {
		t.Fatal("1 · 2 = 2 · 1")
	}
	c := rsk.Tableau{{1}, {2}}
	for n := 0; n <= 7; n++ {
		for _, T := range allTableaux(n, 2) {
			if key(ProductByWord(c, T)) != key(ProductByWord(T, c)) {
				t.Fatalf("21 does not commute with %v", T)
			}
		}
	}
}

// elem is an element of the monoid ring: a map from tableaux to coefficients.
type elem map[string]int

func (x elem) mul(y elem, tab map[string]rsk.Tableau) elem {
	z := elem{}
	for a, ca := range x {
		for b, cb := range y {
			p := ProductByWord(tab[a], tab[b])
			k := key(p)
			tab[k] = p
			z[k] += ca * cb
		}
	}
	return z
}

func sLam(lam rsk.Partition, m int, tab map[string]rsk.Tableau) elem {
	x := elem{}
	for _, T := range tableaux(lam, m) {
		tab[key(T)] = T
		x[key(T)]++
	}
	return x
}

func equal(x, y elem) bool {
	for k, v := range x {
		if y[k] != v {
			return false
		}
	}
	for k, v := range y {
		if x[k] != v {
			return false
		}
	}
	return true
}

func toSchur(p rsk.Partition) schur.Partition { return schur.Partition(slices.Clone(p)) }

// TestRing checks Section 7.6 for m = 3 up to degree 5: Pieri's rules, the
// commuting S_(p), and the coefficients of S_λ S_μ, which depend only on the
// shape and agree with s_λ s_μ in three variables.
func TestRing(t *testing.T) {
	const m = 3
	tab := map[string]rsk.Tableau{}
	for n := 0; n <= 5; n++ {
		for _, lam := range rsk.Partitions(n) {
			if len(lam) > m {
				continue
			}
			for p := 1; n+p <= 5; p++ {
				for _, vertical := range []bool{false, true} {
					var row rsk.Partition
					var nus []schur.Partition
					if vertical {
						for i := 0; i < p; i++ {
							row = append(row, 1)
						}
						nus = schur.VerticalStrips(toSchur(lam), p, m)
					} else {
						row = rsk.Partition{p}
						nus = schur.HorizontalStrips(toSchur(lam), p, m)
					}
					got := sLam(lam, m, tab).mul(sLam(row, m, tab), tab)
					want := elem{}
					for _, nu := range nus {
						for k, v := range sLam(rsk.Partition(nu), m, tab) {
							want[k] += v
						}
					}
					if !equal(got, want) {
						t.Fatalf("Pieri fails for %v and %v", lam, row)
					}
				}
			}
		}
	}
	for p := 1; p <= 4; p++ {
		for q := 1; p+q <= 5; q++ {
			a, b := sLam(rsk.Partition{p}, m, tab), sLam(rsk.Partition{q}, m, tab)
			if !equal(a.mul(b, tab), b.mul(a, tab)) {
				t.Fatalf("S_(%d) and S_(%d) do not commute", p, q)
			}
		}
	}
	var parts []rsk.Partition
	for n := 0; n <= 5; n++ {
		parts = append(parts, rsk.Partitions(n)...)
	}
	for _, lam := range parts {
		for _, mu := range parts {
			if lam.Size()+mu.Size() > 5 {
				continue
			}
			x := sLam(lam, m, tab).mul(sLam(mu, m, tab), tab)
			y := sLam(mu, m, tab).mul(sLam(lam, m, tab), tab)
			if !equal(x, y) {
				t.Fatalf("S_%v and S_%v do not commute", lam, mu)
			}
			coef := map[string]int{}
			poly := schur.Poly{}
			for k, v := range x {
				sh := fmt.Sprint(tab[k].Shape())
				if c, ok := coef[sh]; ok && c != v {
					t.Fatalf("S_%v S_%v: the coefficient is not constant on %s", lam, mu, sh)
				}
				coef[sh] = v
			}
			for _, nu := range rsk.Partitions(lam.Size() + mu.Size()) {
				if len(nu) <= m {
					poly = poly.Add(schur.ByTableaux(toSchur(nu), nil, m), int64(coef[fmt.Sprint(nu)]))
				}
			}
			want := schur.ByTableaux(toSchur(lam), nil, m).Mul(schur.ByTableaux(toSchur(mu), nil, m))
			if !poly.Equal(want) {
				t.Fatalf("coefficients of S_%v S_%v do not match s_λ s_μ", lam, mu)
			}
		}
	}
	// the example S_(1) S_(2) = S_(3) + S_(2,1) for m = 2
	for _, a := range tableaux(rsk.Partition{1}, 2) {
		for _, b := range tableaux(rsk.Partition{2}, 2) {
			t.Logf("%v · %v = %v", a, b, ProductByWord(a, b))
		}
	}
}

// TestReversal checks Theorem 7.7 on S_n for n ≤ 7, and its failure for 1 1.
func TestReversal(t *testing.T) {
	for n := 0; n <= 7; n++ {
		permutations(n, func(w []int) {
			if key(pOf(Reverse(w))) != key(pOf(w).Transpose()) {
				t.Fatalf("reversal fails for %v", w)
			}
		})
	}
	if key(pOf([]int{1, 1})) != "1 1" {
		t.Fatal("P(11)")
	}
}

// TestEvacuation checks the properties of ev for m ≤ 4 and at most 6 cells,
// Theorem 7.7 on evacuation by slides, and Q(w^*) = ev(Q(w)) on S_n.
func TestEvacuation(t *testing.T) {
	for m := 1; m <= 4; m++ {
		for n := 0; n <= 6; n++ {
			for _, T := range allTableaux(n, m) {
				e := Evacuation(T, m)
				if key(Evacuation(e, m)) != key(T) {
					t.Fatalf("ev is not an involution at %v", T)
				}
				if !e.Shape().Equal(T.Shape()) {
					t.Fatalf("ev changes the shape of %v", T)
				}
				wt, we := T.Weight(), e.Weight()
				for i := 1; i <= m; i++ {
					if part(wt, i-1) != part(we, m-i) {
						t.Fatalf("weight of ev(%v) is %v", T, we)
					}
				}
				if key(EvacuationBySlides(T, m)) != key(e) {
					t.Fatalf("ev by slides differs at %v", T)
				}
			}
			words(n, m, func(w []int) {
				if key(pOf(Star(w, m))) != key(Evacuation(pOf(w), m)) {
					t.Fatalf("P(w^*) is not ev(P(w)) at %v", w)
				}
			})
		}
	}
	for n := 0; n <= 7; n++ {
		permutations(n, func(w []int) {
			_, q := rsk.RS(w)
			_, q2 := rsk.RS(Star(w, n))
			if key(q2) != key(Evacuation(q, n)) {
				t.Fatalf("Q(w^*) is not ev(Q(w)) at %v", w)
			}
		})
	}
	T := rsk.Tableau{{1, 1, 2, 4}, {2, 3}}
	t.Logf("ev(%v) = %v", T, Evacuation(T, 4))
}

// TestTwoRows checks that ev on standard tableaux with at most two rows
// reflects the matching by i ↦ n + 1 - i.
func TestTwoRows(t *testing.T) {
	for n := 0; n <= 10; n++ {
		for _, lam := range rsk.Partitions(n) {
			if len(lam) > 2 {
				continue
			}
			standard(lam, nil, func(s Skew) {
				T, _ := s.Tableau()
				a, b := Matching(T), Matching(Evacuation(T, n))
				for i := 1; i <= n; i++ {
					want := 0
					if a[i] != 0 {
						want = n + 1 - a[i]
					}
					if b[n+1-i] != want {
						t.Fatalf("ev of %v is not the reflection", T)
					}
				}
			})
		}
	}
}

// TestPromotion checks the order of promotion on SYT(n, n) for n ≤ 7, the
// rotation of the matching, and the orbits for n = 3.
func TestPromotion(t *testing.T) {
	for n := 0; n <= 7; n++ {
		var all []rsk.Tableau
		lam := rsk.Partition{n, n}
		if n == 0 {
			lam = nil
		}
		standard(lam, nil, func(s Skew) {
			T, _ := s.Tableau()
			all = append(all, rsk.Tableau(T).Copy())
		})
		order := 1
		sizes := map[int]int{}
		for _, T := range all {
			k := 0
			U := T
			for {
				V, err := Promotion(U)
				if err != nil {
					t.Fatal(err)
				}
				a, b := Matching(U), Matching(V)
				for i := 1; i <= 2*n; i++ {
					ri := (i+2*n-2)%(2*n) + 1 // i ↦ i - 1, with 1 ↦ 2n
					if b[ri] != (a[i]+2*n-2)%(2*n)+1 {
						t.Fatalf("promotion does not rotate the matching of %v", U)
					}
				}
				U = V
				k++
				if key(U) == key(T) {
					break
				}
			}
			sizes[k]++
			order = lcm(order, k)
		}
		want := 2 * n
		if n <= 2 {
			want = max(n, 1)
		}
		if order != want {
			t.Fatalf("n = %d: order %d, want %d", n, order, want)
		}
		t.Logf("n = %d: %d tableaux, orbit sizes %v", n, len(all), sizes)
	}
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func lcm(a, b int) int { return a / gcd(a, b) * b }

// TestColumnInsert checks x → T = P(x w(T)) and that the insertions from the
// left and from the right commute.
func TestColumnInsert(t *testing.T) {
	for n := 0; n <= 6; n++ {
		for _, T := range allTableaux(n, 4) {
			for x := 1; x <= 4; x++ {
				u := ColumnInsert(x, T)
				if !FromTableau(u).IsSemistandard() {
					t.Fatalf("%d → %v = %v is not a tableau", x, T, u)
				}
				if key(u) != key(pOf(append([]int{x}, T.ReadingWord()...))) {
					t.Fatalf("%d → %v = %v", x, T, u)
				}
				for y := 1; y <= 4; y++ {
					a, _, _ := rsk.Insert(u, y)
					b, _, _ := rsk.Insert(T, y)
					if key(a) != key(ColumnInsert(x, b)) {
						t.Fatalf("insertions do not commute at %v, %d, %d", T, x, y)
					}
				}
			}
		}
	}
}

// TestSkewCount checks, for |λ| ≤ 10 and at most 6 cells, that the number of
// standard skew tableaux of shape λ/μ with Rect = T depends only on the shape
// of T, and that it is not 0 for any T of a shape that occurs.
func TestSkewCount(t *testing.T) {
	skewShapes(10, 6, func(lam, mu rsk.Partition) {
		count := map[string]int{}
		shapeOf := map[string]rsk.Partition{}
		standard(lam, mu, func(s Skew) {
			p := Rectify(s)
			count[key(p)]++
			shapeOf[key(p)] = p.Shape()
		})
		byShape := map[string]int{}
		reached := map[string]int64{}
		for k, c := range count {
			sh := fmt.Sprint(shapeOf[k])
			if old, ok := byShape[sh]; ok && old != c {
				t.Fatalf("%v/%v: counts %d and %d for shape %s", lam, mu, old, c, sh)
			}
			byShape[sh] = c
			reached[sh]++
		}
		// each standard tableau of a shape that occurs is reached
		for k := range count {
			if reached[fmt.Sprint(shapeOf[k])] != rsk.NumSYT(shapeOf[k]).Int64() {
				t.Fatalf("%v/%v: not all tableaux of shape %v are reached", lam, mu, shapeOf[k])
			}
		}
	})
}

// TestExamples prints the data of the worked examples.
func TestExamples(t *testing.T) {
	s := Skew{{0, 0, 1, 3}, {0, 2, 2}, {1, 4}}
	for _, choose := range []func([]Cell) int{
		func(c []Cell) int { return 0 },
		func(c []Cell) int { return len(c) - 1 },
	} {
		p, out := RectifyBy(s, choose)
		t.Logf("rectify %v: %v, cells %v", s, p, out)
	}
	steps, holes, _ := SlideSteps(s, Cell{1, 0})
	for k := range steps {
		t.Logf("step %d: %v hole %v word %v", k, steps[k], holes[k], steps[k].ReadingWord())
	}
}
