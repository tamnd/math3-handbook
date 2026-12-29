package posetdim

import (
	"math/bits"
	"math/rand/v2"
	"slices"
	"testing"
)

// extensions returns all linear extensions of p.
func extensions(p *Poset) [][]int {
	var out [][]int
	var cur []int
	var rec func(done uint64)
	rec = func(done uint64) {
		if len(cur) == p.N {
			out = append(out, slices.Clone(cur))
			return
		}
		for x := range p.N {
			if done>>uint(x)&1 == 0 && p.Below[x]&^done == 0 {
				cur = append(cur, x)
				rec(done | 1<<uint(x))
				cur = cur[:len(cur)-1]
			}
		}
	}
	rec(0)
	return out
}

// bruteDimension finds the least t such that some t linear extensions form a realizer, or returns limit + 1 when
// no family of at most limit extensions does.
func bruteDimension(p *Poset, limit int) int {
	if p.N == 0 {
		return 0
	}
	ext := extensions(p)
	for t := 1; t <= limit; t++ {
		idx := make([]int, t)
		var rec func(i, from int) bool
		rec = func(i, from int) bool {
			if i == t {
				ls := make([][]int, t)
				for j := range t {
					ls[j] = ext[idx[j]]
				}
				return p.IsRealizer(ls)
			}
			for k := from; k < len(ext); k++ {
				idx[i] = k
				if rec(i+1, k) {
					return true
				}
			}
			return false
		}
		if rec(0, 0) {
			return t
		}
	}
	return limit + 1
}

func mustPairs(t *testing.T, n int, pairs [][2]int) *Poset {
	t.Helper()
	p, err := FromPairs(n, pairs)
	if err != nil {
		t.Fatal(err)
	}
	return p
}

// divisors returns the poset of the divisors of m under divisibility, with the divisors in increasing order.
func divisors(m int) (*Poset, []int) {
	var ds []int
	for d := 1; d <= m; d++ {
		if m%d == 0 {
			ds = append(ds, d)
		}
	}
	p, _ := New(len(ds), func(i, j int) bool { return i != j && ds[j]%ds[i] == 0 })
	return p, ds
}

// names turns lists of numbers into lists of element indices, with ds[i] the name of element i.
func names(ds []int, ls [][]int) [][]int {
	out := make([][]int, len(ls))
	for i, l := range ls {
		for _, v := range l {
			out[i] = append(out[i], slices.Index(ds, v))
		}
	}
	return out
}

func TestStandard(t *testing.T) {
	for n := 2; n <= 5; n++ {
		p := Standard(n)
		if d := p.Dimension(); d != n {
			t.Errorf("dim S_%d = %d", n, d)
		}
		if c := len(p.CriticalPairs()); c != n {
			t.Errorf("S_%d has %d critical pairs", n, c)
		}
		// The realizer of the text: L_i lists the a_j with j != i, then b_i, then a_i, then the b_j with j != i.
		var ls [][]int
		for i := range n {
			var l []int
			for j := range n {
				if j != i {
					l = append(l, j)
				}
			}
			l = append(l, n+i, i)
			for j := range n {
				if j != i {
					l = append(l, n+j)
				}
			}
			ls = append(ls, l)
		}
		if !p.IsRealizer(ls) {
			t.Errorf("the lists of the text do not realize S_%d", n)
		}
	}
	// S_3 is irreducible: removing any element gives dimension 2.
	p := Standard(3)
	for x := range 6 {
		var keep []int
		for y := range 6 {
			if y != x {
				keep = append(keep, y)
			}
		}
		if d := p.Induced(keep).Dimension(); d != 2 {
			t.Errorf("S_3 without %d has dimension %d", x, d)
		}
	}
	// No two critical pairs of S_3 can be reversed by one linear extension.
	crit := p.CriticalPairs()
	for i := range crit {
		for j := range i {
			if p.Reversing([]Pair{crit[i], crit[j]}) != nil {
				t.Errorf("critical pairs %v and %v reversed together", crit[i], crit[j])
			}
		}
	}
}

func TestCounts(t *testing.T) {
	labeled := []int{1, 1, 2, 7, 40, 357, 4824}
	unlabeled := []int{1, 1, 2, 5, 16, 63, 318}
	for n := 0; n <= 6; n++ {
		count := 0
		classes := map[uint64]int{}
		AllPosets(n, func(p *Poset) {
			count++
			classes[p.Canonical()] = 0
		})
		if count != labeled[n] || len(classes) != unlabeled[n] {
			t.Errorf("n = %d: %d naturally labeled, %d classes", n, count, len(classes))
		}
	}
	// The posets with six elements, counted up to isomorphism by dimension.
	byDim := map[int]int{}
	seen := map[uint64]bool{}
	AllPosets(6, func(p *Poset) {
		c := p.Canonical()
		if !seen[c] {
			seen[c] = true
			byDim[p.Dimension()]++
		}
	})
	t.Logf("six elements, by dimension: %v", byDim)
	if byDim[1] != 1 || byDim[3] != dimThreeSix || byDim[1]+byDim[2]+byDim[3] != 318 {
		t.Errorf("six elements, by dimension: %v", byDim)
	}
}

// dimThreeSix is the number of posets with six elements and dimension 3, up to isomorphism (Exercise 10).
const dimThreeSix = 3

func TestDimensionAgainstBrute(t *testing.T) {
	for n := 0; n <= 5; n++ {
		AllPosets(n, func(p *Poset) {
			d := p.Dimension()
			if b := bruteDimension(p, 3); b != d {
				t.Errorf("n = %d: search %d, brute %d", n, d, b)
			}
			if !p.IsRealizer(p.Realizer()) {
				t.Errorf("n = %d: the realizer found is not a realizer", n)
			}
		})
	}
	// For six elements, compare only the question dim <= 2.
	AllPosets(6, func(p *Poset) {
		if (p.Dimension() <= 2) != (bruteDimension(p, 2) <= 2) {
			t.Errorf("n = 6: dim <= 2 disagrees")
		}
	})
}

func incPairs(p *Poset) []Pair {
	var s []Pair
	for a := range p.N {
		for b := range p.N {
			if p.Incomparable(a, b) {
				s = append(s, Pair{a, b})
			}
		}
	}
	return s
}

func checkCycle(t *testing.T, p *Poset, s []Pair) {
	t.Helper()
	ext := p.Reversing(s)
	cyc := p.AlternatingCycle(s)
	if (ext == nil) == (cyc == nil) {
		t.Fatalf("reversible %v but alternating cycle %v for %v", ext != nil, cyc, s)
	}
	if ext != nil {
		if !p.IsExtension(ext) {
			t.Fatal("Reversing gave no linear extension")
		}
		pos := make([]int, p.N)
		for r, x := range ext {
			pos[x] = r
		}
		for _, e := range s {
			if pos[e.B] > pos[e.A] {
				t.Fatal("Reversing did not reverse a pair")
			}
		}
	}
	for i, e := range cyc {
		f := cyc[(i+1)%len(cyc)]
		if e.A != f.B && !p.Less(e.A, f.B) {
			t.Fatal("not an alternating cycle")
		}
	}
}

func TestAlternating(t *testing.T) {
	for n := 0; n <= 4; n++ {
		AllPosets(n, func(p *Poset) {
			inc := incPairs(p)
			for m := 0; m < 1<<uint(len(inc)); m++ {
				var s []Pair
				for i, e := range inc {
					if m>>uint(i)&1 == 1 {
						s = append(s, e)
					}
				}
				checkCycle(t, p, s)
			}
		})
	}
	r := rand.New(rand.NewPCG(1, 2))
	AllPosets(6, func(p *Poset) {
		inc := incPairs(p)
		for range 20 {
			var s []Pair
			for _, e := range inc {
				if r.IntN(3) == 0 {
					s = append(s, e)
				}
			}
			checkCycle(t, p, s)
		}
	})
}

func TestCriticalPairsSuffice(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for n := 1; n <= 5; n++ {
		AllPosets(n, func(p *Poset) {
			ext := extensions(p)
			crit := p.CriticalPairs()
			for range 10 {
				t0 := 1 + r.IntN(3)
				ls := make([][]int, t0)
				for i := range ls {
					ls[i] = ext[r.IntN(len(ext))]
				}
				all := true
				for _, e := range crit {
					rev := false
					for _, l := range ls {
						if slices.Index(l, e.B) < slices.Index(l, e.A) {
							rev = true
						}
					}
					all = all && rev
				}
				if all != p.IsRealizer(ls) {
					t.Fatalf("critical pairs do not decide the realizer")
				}
			}
		})
	}
}

func remove(p *Poset, x int) (*Poset, []int) {
	var keep []int
	for y := range p.N {
		if y != x {
			keep = append(keep, y)
		}
	}
	return p.Induced(keep), keep
}

func TestBoundsOnSmallPosets(t *testing.T) {
	for n := 0; n <= 6; n++ {
		AllPosets(n, func(p *Poset) {
			d := p.Dimension()
			if d > p.Width() {
				t.Errorf("dim %d > width %d", d, p.Width())
			}
			if n >= 4 && d > n/2 {
				t.Errorf("n = %d: dim %d > n/2", n, d)
			}
			if p.Dual().Dimension() != d {
				t.Errorf("dual has another dimension")
			}
			if (d == 1) != (n >= 1 && p.IsChain()) {
				t.Errorf("dim 1 is not the chains")
			}
			// Removing one element (the lemma of Section 3.6 and its construction).
			for x := range n {
				q, keep := remove(p, x)
				sub := q.Realizer()
				for _, l := range sub {
					for i := range l {
						l[i] = keep[l[i]]
					}
				}
				ls := p.AddPoint(x, sub)
				if !p.IsRealizer(ls) || len(ls) > len(sub)+1 {
					t.Errorf("AddPoint fails")
				}
				if q.Dimension() > d || d > q.Dimension()+1 {
					t.Errorf("removal changes the dimension by more than 1")
				}
			}
			// Antichains: dim P <= max(2, |P - A|), and the construction for |P - A| = 2.
			for s := uint64(0); s < 1<<uint(n); s++ {
				if !p.IsAntichain(s) {
					continue
				}
				m := n - bits.OnesCount64(s)
				if d > max(2, m) {
					t.Errorf("dim %d > max(2, %d)", d, m)
				}
				if m == 2 {
					out := []int{}
					for x := range n {
						if s>>uint(x)&1 == 0 {
							out = append(out, x)
						}
					}
					ls := p.TwoOutside(out[0], out[1])
					if len(ls) != 2 || !p.IsRealizer(ls) {
						t.Errorf("TwoOutside fails for %v with outside %v", p, out)
					}
				}
			}
			// Each chain can be pushed up (Lemma 3.5).
			for s := uint64(1); s < 1<<uint(n); s++ {
				var c []int
				for x := range n {
					if s>>uint(x)&1 == 1 {
						c = append(c, x)
					}
				}
				isChain := true
				for _, x := range c {
					for _, y := range c {
						if p.Incomparable(x, y) {
							isChain = false
						}
					}
				}
				if isChain && p.ChainUp(c) == nil {
					t.Errorf("no extension pushes the chain %v up", c)
				}
			}
		})
	}
}

// extendTo returns a linear extension of p whose restriction to the elements of l is the list l (Exercise 13 of
// Chapter 3). It sorts the relation p together with the order of l by Kahn's method, and returns nil on a cycle.
func extendTo(p *Poset, l []int) []int {
	n := p.N
	succ := make([][]int, n)
	in := make([]int, n)
	add := func(x, y int) { succ[x] = append(succ[x], y); in[y]++ }
	for x := range n {
		for y := range n {
			if p.Less(x, y) {
				add(x, y)
			}
		}
	}
	for i := 0; i+1 < len(l); i++ {
		add(l[i], l[i+1])
	}
	var out, ready []int
	for x := range n {
		if in[x] == 0 {
			ready = append(ready, x)
		}
	}
	for len(ready) > 0 {
		x := ready[len(ready)-1]
		ready = ready[:len(ready)-1]
		out = append(out, x)
		for _, y := range succ[x] {
			if in[y]--; in[y] == 0 {
				ready = append(ready, y)
			}
		}
	}
	if len(out) < n {
		return nil
	}
	return out
}

// Exercise 13 of Chapter 3: for a chain C with P - C nonempty, the chain pushed up, the chain pushed down, and
// extensions of a realizer of P - C form a realizer of P, so dim P <= 2 + dim(P - C).
func TestChainRemoval(t *testing.T) {
	for n := 1; n <= 6; n++ {
		AllPosets(n, func(p *Poset) {
			for s := uint64(1); s < 1<<uint(n)-1; s++ {
				var c, keep []int
				for x := range n {
					if s>>uint(x)&1 == 1 {
						c = append(c, x)
					} else {
						keep = append(keep, x)
					}
				}
				q := p.Induced(keep)
				if !p.Induced(c).IsChain() {
					continue
				}
				down := p.Dual().ChainUp(c) // pushes C up in the dual, so the reversed list pushes C down in p
				slices.Reverse(down)
				ls := [][]int{p.ChainUp(c), down}
				for _, l := range q.Realizer() {
					named := make([]int, len(l))
					for i, v := range l {
						named[i] = keep[v]
					}
					m := extendTo(p, named)
					if m == nil {
						t.Fatalf("no extension of %v", named)
					}
					ls = append(ls, m)
				}
				if !p.IsRealizer(ls) {
					t.Errorf("chain removal fails for %v with chain %v", p, c)
				}
			}
		})
	}
}

func TestFishburn(t *testing.T) {
	for n := 0; n <= 6; n++ {
		AllPosets(n, func(p *Poset) {
			l, r, ok := p.Intervals()
			if ok == p.HasTwoPlusTwo() {
				t.Errorf("down-sets nested %v, 2 + 2 %v", ok, p.HasTwoPlusTwo())
			}
			if !ok {
				return
			}
			for x := range n {
				if l[x] > r[x] {
					t.Errorf("empty interval")
				}
				for y := range n {
					if p.Less(x, y) != (r[x] < l[y]) {
						t.Errorf("intervals do not give the order")
					}
				}
			}
		})
	}
}

// isForest reports whether each element is covered by at most one element.
func isForest(p *Poset) bool {
	for x := range p.N {
		covers := 0
		for y := range p.N {
			if p.Less(x, y) && p.Above[x]&p.Below[y] == 0 {
				covers++
			}
		}
		if covers > 1 {
			return false
		}
	}
	return true
}

// disjoint returns P + Q, and ordinal returns P ⊕ Q (Q above P).
func disjoint(p, q *Poset, ordinal bool) *Poset {
	n := p.N + q.N
	s, _ := New(n, func(x, y int) bool {
		switch {
		case x < p.N && y < p.N:
			return p.Less(x, y)
		case x >= p.N && y >= p.N:
			return q.Less(x-p.N, y-p.N)
		default:
			return ordinal && x < p.N
		}
	})
	return s
}

// The example of Section 3.6 (case 2c): a1, a2, a3 = 0, 1, 2, x = 3, y = 4, with a1 < x and y < a3.
// And the check question: the chain x < y with A empty (case 1c) gives x y twice.
func TestTwoOutsideExample(t *testing.T) {
	p := mustPairs(t, 5, [][2]int{{0, 3}, {4, 2}})
	ls := p.TwoOutside(3, 4)
	if !slices.Equal(ls[0], []int{0, 3, 1, 4, 2}) || !slices.Equal(ls[1], []int{4, 2, 1, 0, 3}) || !p.IsRealizer(ls) {
		t.Errorf("example of Section 3.6: got %v", ls)
	}
	c := mustPairs(t, 2, [][2]int{{0, 1}})
	ls = c.TwoOutside(0, 1)
	if !slices.Equal(ls[0], []int{0, 1}) || !slices.Equal(ls[1], []int{0, 1}) {
		t.Errorf("chain x < y: got %v", ls)
	}
}

func TestExercises(t *testing.T) {
	// Divisors of 12 and 30, and 1 to 6 under divisibility.
	p12, ds12 := divisors(12)
	if p12.Dimension() != 2 || !p12.IsRealizer(names(ds12, [][]int{{1, 3, 2, 6, 4, 12}, {1, 2, 4, 3, 6, 12}})) {
		t.Errorf("divisors of 12")
	}
	if p30, _ := divisors(30); p30.Dimension() != 3 {
		t.Errorf("divisors of 30")
	}
	ds6 := []int{1, 2, 3, 4, 5, 6}
	p6, _ := New(6, func(i, j int) bool { return i != j && ds6[j]%ds6[i] == 0 })
	if p6.Dimension() != 2 || !p6.IsRealizer(names(ds6, [][]int{{1, 5, 3, 2, 6, 4}, {1, 2, 4, 3, 6, 5}})) {
		t.Errorf("1 to 6 under divisibility")
	}
	// 2 + 1 (a < b, and c) and 2 + 2 (a < b, c < d).
	p21 := mustPairs(t, 3, [][2]int{{0, 1}})
	if p21.Dimension() != 2 || !p21.IsRealizer([][]int{{0, 1, 2}, {2, 0, 1}}) {
		t.Errorf("2 + 1")
	}
	p22 := mustPairs(t, 4, [][2]int{{0, 1}, {2, 3}})
	if p22.Dimension() != 2 || !p22.IsRealizer([][]int{{0, 1, 2, 3}, {2, 3, 0, 1}}) {
		t.Errorf("2 + 2")
	}
	// Forests have dimension at most 2.
	for n := 0; n <= 6; n++ {
		AllPosets(n, func(p *Poset) {
			if isForest(p) && p.Dimension() > 2 {
				t.Errorf("a forest of dimension 3")
			}
		})
	}
	// Disjoint union and ordinal sum, on all pairs of nonempty posets with at most 3 elements each.
	var small []*Poset
	for n := 1; n <= 3; n++ {
		AllPosets(n, func(p *Poset) { small = append(small, p) })
	}
	small = append(small, Standard(3))
	for _, p := range small {
		for _, q := range small {
			if d := disjoint(p, q, false).Dimension(); d != max(2, p.Dimension(), q.Dimension()) {
				t.Errorf("disjoint union: %d", d)
			}
			if d := disjoint(p, q, true).Dimension(); d != max(p.Dimension(), q.Dimension()) {
				t.Errorf("ordinal sum: %d", d)
			}
		}
	}
}
