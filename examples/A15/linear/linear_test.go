package linear

import (
	"fmt"
	"maps"
	"math/big"
	"math/rand/v2"
	"slices"
	"strconv"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// field returns the field with q elements.
func field(q int) *Field {
	p := 2
	for q%p > 0 {
		p++
	}
	e := 0
	for m := q; m > 1; m /= p {
		if m%p > 0 {
			return nil
		}
		e++
	}
	return NewField(p, e)
}

// matrices lists the group that gens generate.
func (f *Field) matrices(gens ...Mat) []Mat {
	list, seen := []Mat{One(len(gens[0]))}, map[string]bool{One(len(gens[0])).Key(): true}
	for k := 0; k < len(list); k++ {
		for _, s := range gens {
			if m := f.Times(s, list[k]); !seen[m.Key()] {
				seen[m.Key()] = true
				list = append(list, m)
			}
		}
	}
	return list
}

func same[V comparable](t *testing.T, name string, got, want map[int]V) {
	t.Helper()
	if !maps.Equal(got, want) {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

// cycles returns the permutation of 0, 1, ..., n-1 with the given cycles.
func cycles(n int, s string) perm.Perm {
	p := perm.Identity(n)
	for _, c := range strings.Split(s, ", ") {
		var xs []int
		for _, w := range strings.Fields(c) {
			x, _ := strconv.Atoi(w)
			xs = append(xs, x)
		}
		for i, x := range xs {
			p[x] = xs[(i+1)%len(xs)]
		}
	}
	return p
}

func count(list []perm.Perm, f func(perm.Perm) int) map[int]int {
	c := map[int]int{}
	for _, x := range list {
		c[f(x)]++
	}
	return c
}

func TestField(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9, 16, 25, 27} {
		f := field(q)
		for a := range q {
			if a > 0 && f.Mul[a][f.Inv(a)] != 1 || f.Add[a][f.Neg(a)] != 0 || f.Pow(a, q) != a {
				t.Fatal(q, a)
			}
			for b := range q {
				if f.Frobenius(f.Add[a][b]) != f.Add[f.Frobenius(a)][f.Frobenius(b)] {
					t.Fatal(q, a, b)
				}
				for c := range q {
					if f.Mul[a][f.Add[b][c]] != f.Add[f.Mul[a][b]][f.Mul[a][c]] {
						t.Fatal(q, a, b, c)
					}
				}
			}
		}
	}
	// F_9: i = 3, 1 + i = 4. The powers of 1 + i are 1+i, 2i, 1+2i, 2, ...
	f := field(9)
	var powers []int
	for k := 1; k <= 8; k++ {
		powers = append(powers, f.Pow(4, k))
	}
	if f.Mul[3][3] != 2 || !slices.Equal(powers, []int{4, 6, 7, 2, 8, 3, 5, 1}) {
		t.Error(powers)
	}
}

// TestOrders compares the formulas with the orders of the permutation groups
// for all groups PSL_n(q) with at most 10^6 elements.
func TestOrders(t *testing.T) {
	limit, groups := big.NewInt(1_000_000), 0
	for n := 2; n <= 5; n++ {
		for q := 2; q <= 125; q++ {
			f := field(q)
			if OrderPSL(n, q).Cmp(limit) > 0 || f == nil {
				continue
			}
			groups++
			points := f.OnPoints(f.SL(n)...)
			image := permgroup.New(len(points[0]), points).Order()
			if image.Cmp(OrderPSL(n, q)) != 0 {
				t.Error(n, q, image)
			}
			if pow(q, n) <= 625 { // the vectors too
				if order, image := f.Orders(f.SL(n)...); order.Cmp(OrderSL(n, q)) != 0 || image.Cmp(OrderPSL(n, q)) != 0 {
					t.Error(n, q, order, image)
				}
			}
		}
	}
	if groups != 47 {
		t.Error("groups:", groups)
	}
}

func TestTransvections(t *testing.T) {
	f := field(5)
	m := Mat{{3, 1, 2}, {1, 0, 4}, {0, 1, 4}}
	want := []Step{{0, 1, 2}, {1, 0, 1}, {1, 2, 3}, {2, 1, 1}, {0, 2, 4}, {1, 2, 3}, {0, 1, 1}}
	if got := f.Transvections(m); !slices.Equal(got, want) { // Example ex:pslq-product
		t.Error(got)
	}
	r := rand.New(rand.NewPCG(8, 3))
	for _, q := range []int{2, 3, 4, 5, 9} {
		f := field(q)
		for n := 2; n <= 5; n++ {
			for range 50 {
				m := One(n)
				for range 40 {
					if i, j := r.IntN(n), r.IntN(n); i != j {
						m = f.Times(m, Elementary(n, i, j, r.IntN(q)))
					}
				}
				p := One(n)
				for _, s := range f.Transvections(m) {
					p = f.Times(p, Elementary(n, s.I, s.J, s.C))
				}
				if f.Det(m) != 1 || p.Key() != m.Key() {
					t.Fatal(q, m)
				}
			}
		}
	}
}

// TestCells: the cell of w has |B|q^l(w) elements.
func TestCells(t *testing.T) {
	for _, c := range []struct{ n, q, b int }{{2, 5, 80}, {3, 2, 8}, {3, 3, 216}, {4, 2, 64}} {
		f := field(c.q)
		size, sum := map[string]int{}, 0
		for _, m := range f.matrices(f.GL(c.n)...) {
			w := f.Cell(m)
			size[fmt.Sprint(w)]++
			sum++
			if size[fmt.Sprint(w)] > c.b*pow(c.q, Inversions(w)) {
				t.Fatal("cell too large", w)
			}
		}
		total, all := 0, permutations(c.n)
		for _, w := range all {
			total += c.b * pow(c.q, Inversions(w))
		}
		if total != sum || len(size) != len(all) {
			t.Error(c, size, sum, total)
		}
	}
}

func pow(a, k int) int {
	x := 1
	for range k {
		x *= a
	}
	return x
}

func permutations(n int) (ws [][]int) {
	if n == 0 {
		return [][]int{{}}
	}
	for _, w := range permutations(n - 1) {
		for i := 0; i < n; i++ {
			ws = append(ws, slices.Insert(slices.Clone(w), i, n-1))
		}
	}
	return ws
}

// TestSeven checks Example ex:pslq-gl3 and the isomorphism of GL_3(2) with
// PSL_2(7) by three matrices.
func TestSeven(t *testing.T) {
	two, seven := field(2), field(7)
	all := two.OnPoints(two.matrices(two.SL(3)...)...)
	same(t, "orders in GL_3(2)", count(all, perm.Perm.Order), map[int]int{1: 1, 2: 21, 3: 56, 4: 42, 7: 48})
	same(t, "orders in PSL_2(7)", count(seven.PSL2().Elems, perm.Perm.Order), map[int]int{1: 1, 2: 21, 3: 56, 4: 42, 7: 48})
	a := Mat{{0, 0, 1}, {1, 0, 1}, {0, 1, 0}}
	b := Mat{{1, 0, 0}, {0, 0, 1}, {0, 1, 1}}
	found := 0
	for _, c := range two.matrices(two.SL(3)...) {
		var both []perm.Perm
		left := []Mat{{{1, 1}, {0, 1}}, Diag(3, 5), {{0, 6}, {1, 0}}} // x+1, 2x, -1/x
		for i, m := range []Mat{a, b, c} {
			g, h := seven.OnPoints(left[i])[0], two.OnPoints(m)[0]
			for _, y := range h {
				g = append(g, 8+y)
			}
			both = append(both, g)
		}
		if permgroup.New(15, both).Order().Int64() == 168 {
			if c.Key() != (Mat{{1, 0, 0}, {0, 0, 1}, {0, 1, 0}}).Key() {
				t.Error(c)
			}
			found++
		}
	}
	if found != 1 {
		t.Error("matrices for -1/x:", found)
	}
}

// TestPartition sorts the elements of PSL_2(q) by their fixed points.
func TestPartition(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9, 11} {
		g, d := field(q).PSL2(), gcd(2, q-1)
		same(t, fmt.Sprint("fixed points, q = ", q), count(g.Elems[1:], Fixed), nonzero(map[int]int{
			1: q*q - 1,
			2: q * (q + 1) / 2 * ((q-1)/d - 1),
			0: q * (q - 1) / 2 * ((q+1)/d - 1),
		}))
		for _, x := range g.Elems[1:] {
			switch n := x.Order(); Fixed(x) {
			case 1:
				if n != field(q).P {
					t.Error(q, x)
				}
			case 2:
				if (q-1)/d%n > 0 {
					t.Error(q, x)
				}
			default: // no power other than 1 has a fixed point, and all cycles have length n
				if (q+1)/d%n > 0 || slices.ContainsFunc(x.Cycles(), func(c []int) bool { return len(c) != n }) {
					t.Error(q, x)
				}
			}
		}
	}
}

func nonzero(m map[int]int) map[int]int {
	maps.DeleteFunc(m, func(_, v int) bool { return v == 0 })
	return m
}

// TestEleven checks the subgroup A_5 of PSL_2(11) in ex:pslq-eleven.
func TestEleven(t *testing.T) {
	f := field(11)
	gens := f.OnPoints(Diag(5, 9), Mat{{1, 9}, {1, 10}})
	r, s := gens[0], gens[1]
	if r[1] != 3 || !perm.Equal(s, cycles(12, "0 2, 1 11, 3 6, 4 8, 5 9, 7 10")) || perm.Mul(perm.Mul(r, r), s).Order() != 3 {
		t.Error(r, s)
	}
	h := f.Generate(gens...)
	same(t, "orders in H", count(h.Elems, perm.Perm.Order), map[int]int{1: 1, 2: 15, 3: 20, 5: 24})
	edges := map[[2]int]bool{}
	for _, x := range h.Elems {
		a, b := x[11], x[1]
		edges[[2]int{min(a, b), max(a, b)}] = true
	}
	next := func(x int) (n []int) {
		for y := range 12 {
			if edges[[2]int{min(x, y), max(x, y)}] {
				n = append(n, y)
			}
		}
		return n
	}
	for x := range 11 { // the rule of the example
		var want []int
		switch {
		case x == 0:
			want = []int{2, 6, 7, 8, 10}
		case f.IsSquare(x):
			want = []int{11, 5 * x % 11, 9 * x % 11, 6 * x % 11, 8 * x % 11}
		default:
			want = []int{0, 5 * x % 11, 9 * x % 11, 2 * x % 11, 7 * x % 11}
		}
		if slices.Sort(want); !slices.Equal(next(x), want) {
			t.Error(x, next(x), want)
		}
	}
	// Opposite vertices have no common neighbour: the pairs in the letter of Galois.
	for _, p := range [][2]int{{11, 0}, {1, 2}, {3, 6}, {4, 8}, {5, 10}, {9, 7}} {
		a, b := next(p[0]), next(p[1])
		if len(a) != 5 || len(b) != 5 || slices.ContainsFunc(a, func(y int) bool { return y == p[1] || slices.Contains(b, y) }) {
			t.Error(p, a, b)
		}
	}
}

// TestBisections checks that the action of A_6 on the ten bisections of six
// points is PSL_2(9), and that S_6, PGL_2(9) and M_10 are different.
func TestBisections(t *testing.T) {
	f := field(9)
	// The points a_0, a_1, a_2, b_0, b_1, b_2 are 0, ..., 5. The bisection
	// that exchanges a_r and b_s is r + si, and {a | b} is infinity.
	index := func(half []int) int {
		in := make([]bool, 6)
		for _, x := range half {
			in[x] = true
		}
		k, r, s := 0, 0, 0
		for x := range 3 {
			if in[x] {
				k++
			}
		}
		if k == 0 || k == 3 {
			return 9
		}
		for x := range 3 {
			if in[x] == (k == 1) {
				r = x
			}
			if in[3+x] == (k == 2) {
				s = x
			}
		}
		return r + 3*s
	}
	halves := make([][]int, 10)
	halves[9] = []int{0, 1, 2}
	for r := range 3 {
		for s := range 3 {
			halves[r+3*s] = []int{3 + s, (r + 1) % 3, (r + 2) % 3}
		}
	}
	act := func(g perm.Perm) perm.Perm {
		h := make(perm.Perm, 10)
		for x, half := range halves {
			h[x] = index([]int{g[half[0]], g[half[1]], g[half[2]]})
		}
		return h
	}
	for _, c := range []struct {
		cycles string
		want   perm.Perm
	}{
		{"0 1 2", f.Semilinear(1, 1, 0, 1, 0)},
		{"3 4 5", f.Semilinear(1, 3, 0, 1, 0)},
		{"0 3, 1 2", f.Semilinear(0, 2, 1, 0, 0)},
		{"1 2", f.Semilinear(2, 0, 0, 1, 1)},
	} {
		if got := act(cycles(6, c.cycles)); !perm.Equal(got, c.want) {
			t.Error(c.cycles, got, c.want)
		}
	}
	z := f.Generator()
	psl := f.PSL2()
	add := func(x perm.Perm) *Group { return f.Generate(append(f.OnPoints(f.SL(2)...), x)...) }
	pgl, sym, m10 := add(f.Semilinear(z, 0, 0, 1, 0)), add(f.Semilinear(1, 0, 0, 1, 1)), add(f.Semilinear(z, 0, 0, 1, 1))
	outside := func(g *Group) map[int]int {
		c := count(g.Elems, perm.Perm.Order)
		for n, k := range count(psl.Elems, perm.Perm.Order) {
			c[n] -= k
		}
		return nonzero(c)
	}
	same(t, "PGL_2(9)", outside(pgl), map[int]int{2: 36, 8: 180, 10: 144})
	same(t, "S_6", outside(sym), map[int]int{2: 30, 4: 90, 6: 240})
	same(t, "M_10", outside(m10), map[int]int{4: 180, 8: 180})
	if all := f.Generate(append(f.OnPoints(f.GL(2)...), f.Semilinear(1, 0, 0, 1, 1))...); len(all.Elems) != 1440 {
		t.Error(len(all.Elems))
	}
}

// TestAutomorphisms counts the permutations that fix infinity, 0 and 1 and
// normalize PSL_2(q): they are the f automorphisms of the field.
func TestAutomorphisms(t *testing.T) {
	for q, e := range map[int]int{3: 1, 4: 2, 5: 1, 7: 1, 8: 3, 9: 2} {
		f := field(q)
		g, gens, n := f.PSL2(), f.OnPoints(f.SL(2)...), 0
		for _, w := range permutations(q - 2) {
			s := perm.Identity(q + 1)
			for i, x := range w {
				s[2+i] = 2 + x
			}
			if !slices.ContainsFunc(gens, func(x perm.Perm) bool {
				_, in := g.at[perm.Mul(perm.Mul(s, x), s.Inv()).Key()]
				return !in
			}) {
				n++
			}
		}
		if n != e {
			t.Error(q, n)
		}
	}
}

// Test20160 finds the involutions of PSL_3(4) and A_8 and the orders of the
// elements.
func Test20160(t *testing.T) {
	f := field(4)
	var a8 []perm.Perm
	for _, w := range permutations(8) {
		if x := perm.Perm(w); x.Sign() == 1 {
			a8 = append(a8, x)
		}
	}
	same(t, "A_8", count(a8, perm.Perm.Order), map[int]int{1: 1, 2: 315, 3: 1232, 4: 3780, 5: 1344, 6: 5040, 7: 5760, 15: 2688})
	same(t, "involutions of A_8", count(a8, func(x perm.Perm) int {
		if x.Order() == 2 {
			return Fixed(x)
		}
		return -1
	}), map[int]int{-1: 19845, 0: 105, 4: 210})
	id := perm.Identity(21)
	l3 := &Group{F: f, Elems: []perm.Perm{id}, at: map[string]int{id.Key(): 0}}
	gens := f.OnPoints(f.SL(3)...)
	for k := 0; k < len(l3.Elems); k++ {
		for _, s := range gens {
			x := perm.Mul(s, l3.Elems[k])
			if _, ok := l3.at[x.Key()]; !ok {
				l3.at[x.Key()] = len(l3.Elems)
				l3.Elems = append(l3.Elems, x)
			}
		}
	}
	same(t, "PSL_3(4)", count(l3.Elems, perm.Perm.Order), map[int]int{1: 1, 2: 315, 3: 2240, 4: 3780, 5: 8064, 7: 5760})
	for _, x := range l3.Elems {
		if x.Order() == 2 {
			class := map[string]bool{}
			for _, s := range l3.Elems {
				class[perm.Mul(perm.Mul(s, x), s.Inv()).Key()] = true
			}
			if len(class) != 315 {
				t.Error("class of involutions:", len(class))
			}
			break
		}
	}
}

// TestInvolutions: one class in each PSL_2(q), of size q(q±1)/2 for odd q.
func TestInvolutions(t *testing.T) {
	want := map[int]int{4: 15, 5: 15, 7: 21, 8: 63, 9: 45, 11: 55, 13: 91}
	for q, size := range want {
		g, n := field(q).PSL2(), 0
		for _, c := range g.Classes() {
			if g.Elems[c[0]].Order() == 2 {
				n++
				if len(c) != size {
					t.Error(q, len(c))
				}
			}
		}
		if n != 1 {
			t.Error(q, n)
		}
	}
}

// TestSubgroups counts the subgroups of PSL_2(7) up to conjugacy. All of them
// are generated by two elements.
func TestSubgroups(t *testing.T) {
	g := field(7).PSL2()
	n := len(g.Elems)
	mul := make([][]int, n)
	for i, x := range g.Elems {
		for _, y := range g.Elems {
			mul[i] = append(mul[i], g.at[perm.Mul(x, y).Key()])
		}
	}
	closure := func(a, b int) []int {
		in, list := make([]bool, n), []int{0}
		in[0] = true
		for k := 0; k < len(list); k++ {
			for _, s := range []int{a, b} {
				if x := mul[s][list[k]]; !in[x] {
					in[x] = true
					list = append(list, x)
				}
			}
		}
		slices.Sort(list)
		return list
	}
	subgroups := map[string][]int{}
	for a := range n {
		for b := a; b < n; b++ {
			h := closure(a, b)
			subgroups[fmt.Sprint(h)] = h
		}
	}
	classes, seen := map[int]int{}, map[string]bool{}
	for key, h := range subgroups {
		if seen[key] {
			continue
		}
		classes[len(h)]++
		for s, x := range g.Elems {
			inv, c := g.at[x.Inv().Key()], []int(nil)
			for _, y := range h {
				c = append(c, mul[mul[s][y]][inv])
			}
			slices.Sort(c)
			seen[fmt.Sprint(c)] = true
		}
	}
	same(t, "classes of subgroups", classes, map[int]int{1: 1, 2: 1, 3: 1, 4: 3, 6: 1, 7: 1, 8: 1, 12: 2, 21: 1, 24: 2, 168: 1})
	if len(subgroups) != 179 || len(seen) != 179 {
		t.Error("subgroups:", len(subgroups))
	}
}

// TestExercises checks the numbers in the exercises and their solutions.
func TestExercises(t *testing.T) {
	if OrderPSL(3, 3).Int64() != 5616 || OrderSL(4, 5).Int64() != 4*OrderPSL(4, 5).Int64() {
		t.Error("orders")
	}
	// SL_2(3) and its derived subgroup.
	f := field(3)
	var comm []Mat
	sl := f.matrices(f.SL(2)...)
	inverse := func(f *Field, m Mat) Mat { return Mat{{m[1][1], f.Neg(m[0][1])}, {f.Neg(m[1][0]), m[0][0]}} }
	for _, x := range sl {
		for _, y := range sl {
			comm = append(comm, f.Times(x, y, inverse(f, x), inverse(f, y)))
		}
	}
	derived := f.matrices(comm...)
	same(t, "SL_2(3)'", count(f.OnVectors(derived...), perm.Perm.Order), map[int]int{1: 1, 2: 1, 4: 6})
	// Classes of transvections in SL_2(q).
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9} {
		f := field(q)
		sl, seen := f.matrices(f.SL(2)...), map[string]bool{}
		sizes := map[int]int{}
		for _, m := range sl {
			if f.Add[m[0][0]][m[1][1]] != f.Add[1][1] || m.Key() == One(2).Key() || seen[m.Key()] {
				continue
			}
			size := 0
			for _, s := range sl {
				if k := f.Times(s, m, inverse(f, s)).Key(); !seen[k] {
					seen[k] = true
					size++
				}
			}
			sizes[size]++
		}
		d := gcd(2, q-1)
		same(t, fmt.Sprint("transvections, q = ", q), sizes, map[int]int{(q*q - 1) / d: d})
	}
	// Orbits of PSL_2(q) and of PGL_3(q) on triples of different points.
	triples := func(gens []perm.Perm) (orbits int) {
		n, seen := len(gens[0]), map[[3]int]bool{}
		for a := range n {
			for b := range n {
				for c := range n {
					if a == b || a == c || b == c || seen[[3]int{a, b, c}] {
						continue
					}
					orbits++
					list := [][3]int{{a, b, c}}
					seen[list[0]] = true
					for k := 0; k < len(list); k++ {
						for _, g := range gens {
							y := [3]int{g[list[k][0]], g[list[k][1]], g[list[k][2]]}
							if !seen[y] {
								seen[y] = true
								list = append(list, y)
							}
						}
					}
				}
			}
		}
		return orbits
	}
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9} {
		f := field(q)
		if triples(f.OnPoints(f.SL(2)...)) != gcd(2, q-1) {
			t.Error("triples on the line", q)
		}
	}
	for _, q := range []int{2, 3} {
		f := field(q)
		if triples(f.OnPoints(f.GL(3)...)) != 2 {
			t.Error("triples in the plane", q)
		}
	}
	// Unipotent matrices of GL_3(2): elements of order 1, 2, 4.
	two := field(2)
	c := count(two.OnPoints(two.matrices(two.SL(3)...)...), perm.Perm.Order)
	if c[1]+c[2]+c[4] != 64 {
		t.Error("unipotent", c)
	}
}

// TestGenerate gives the exact share of the pairs that generate PSL_2(p).
func TestGenerate(t *testing.T) {
	want := map[int]int{2: 18, 3: 96, 5: 2280, 7: 19152, 11: 335280, 13: 1081080, 17: 5542272, 19: 10738800, 23: 34986864, 29: 141897000, 31: 212337600}
	for _, p := range slices.Sorted(maps.Keys(want)) {
		if testing.Short() && p > 13 {
			break
		}
		g := field(p).PSL2()
		pairs, n := g.Generating(), float64(len(g.Elems))
		if pairs != want[p] {
			t.Error(p, pairs)
		}
		t.Logf("%d %.4f", p, float64(pairs)/n/n)
	}
}
