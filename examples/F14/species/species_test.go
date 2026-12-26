package species

import (
	"math/bits"
	"reflect"
	"slices"
	"strings"
	"testing"
)

func labels(n int) []int {
	u := make([]int, n)
	for i := range u {
		u[i] = i + 1
	}
	return u
}

func TestPermutationsByFixedPoints(t *testing.T) {
	derangements := []int{1, 0, 1, 2, 9, 44}
	for n, want := range derangements {
		if got := len(Derangements(labels(n))); got != want {
			t.Errorf("derangements of %d points: %d, want %d", n, got, want)
		}
		all, product := Permutations(labels(n)), Product(Sets, Derangements)(labels(n))
		if len(all) != len(product) {
			t.Errorf("n = %d: %d permutations, %d elements of the product", n, len(all), len(product))
		}
	}
	rows := make([]int, 5)
	for _, x := range Product(Sets, Derangements)(labels(4)) {
		fixed, _, _ := strings.Cut(x, " * ")
		rows[len(strings.Fields(strings.Trim(fixed, "[]")))]++
	}
	if want := []int{9, 8, 6, 0, 1}; !reflect.DeepEqual(rows, want) {
		t.Errorf("rows by fixed points: %v, want %v", rows, want)
	}
}

func TestSubsets(t *testing.T) {
	for n := range 6 {
		if got := len(Product(Sets, Sets)(labels(n))); got != 1<<n {
			t.Errorf("E * E on %d points: %d", n, got)
		}
	}
}

func TestRootedTrees(t *testing.T) {
	trees, forests := []int{0, 1, 2, 9, 64}, []int{1, 1, 3, 16}
	for n, want := range trees {
		got := RootedTrees(labels(n))
		slices.Sort(got)
		if len(slices.Compact(got)) != want {
			t.Errorf("rooted trees on %d points: %d, want %d", n, len(got), want)
		}
	}
	for n, want := range forests {
		if got := len(Forests(RootedTrees)(labels(n))); got != want {
			t.Errorf("forests on %d points: %d, want %d", n, got, want)
		}
	}
}

// The group with two elements exchanges 1 and 2 in X and a and b in Y.
func TestGluing(t *testing.T) {
	g := Arrow{Left: []int{1, 0}, Right: []int{1, 0, 2}}
	class, n := Coend([]int{3}, []int{2}, []Arrow{g})
	if want := [][]int{{0, 1}, {1, 0}, {2, 2}}; n != 3 || !reflect.DeepEqual(class[0], want) {
		t.Errorf("classes %v", class)
	}
	g.Left = []int{0, 1}
	if _, n := Coend([]int{3}, []int{2}, []Arrow{g}); n != 4 {
		t.Errorf("trivial action: %d classes, want 4", n)
	}
}

// The category 0 → 1 with F = {p, q, r} → {s, t} and the presheaves C(-, 1)
// and C(-, 0).
func TestCoYoneda(t *testing.T) {
	f := Arrow{From: 0, To: 1, Left: []int{0, 0, 1}, Right: []int{0}}
	class, n := Coend([]int{1, 1}, []int{3, 2}, []Arrow{f})
	if want := [][][]int{{{0, 0, 1}}, {{0, 1}}}; n != 2 || !reflect.DeepEqual(class, want) {
		t.Errorf("classes %v", class)
	}
	f.Right = nil
	if _, n := Coend([]int{1, 0}, []int{3, 2}, []Arrow{f}); n != 3 {
		t.Errorf("coend of C(-, 0): %d classes, want 3", n)
	}
}

// The two profunctors between {1, 2}, {u, v, w} and {x, y}, with and without
// a morphism from u to v.
func TestProfunctors(t *testing.T) {
	p := [][]int{{1, 0}, {1, 1}, {0, 1}}
	q := [][]int{{1, 1, 0}, {0, 0, 1}}
	want := [][]int{{2, 1}, {0, 1}}
	for c := range q {
		for a := range p[0] {
			column := []int{p[0][a], p[1][a], p[2][a]}
			if _, n := Coend(column, q[c], nil); n != want[c][a] {
				t.Errorf("entry (%d, %d): %d, want %d", c, a, n, want[c][a])
			}
		}
	}
	g := Arrow{From: 0, To: 1, Left: []int{0}, Right: []int{0}}
	if _, n := Coend([]int{1, 1, 0}, []int{1, 1, 0}, []Arrow{g}); n != 1 {
		t.Errorf("with the morphism u → v: %d, want 1", n)
	}
}

// S_4 acts on the subsets with two elements of a set with four elements.
func TestOrbitsOfPairs(t *testing.T) {
	var subsets []int
	for s := range 16 {
		if bits.OnesCount(uint(s)) == 2 {
			subsets = append(subsets, s)
		}
	}
	act := func(swap int) []int { // the exchange of the points swap and swap+1
		row := make([]int, len(subsets))
		for i, s := range subsets {
			a, b := s>>swap&1, s>>(swap+1)&1
			row[i] = slices.Index(subsets, s&^(3<<swap)|b<<swap|a<<(swap+1))
		}
		return row
	}
	var arrows []Arrow
	for k := range 3 {
		arrows = append(arrows, Arrow{Left: act(k), Right: act(k)})
	}
	if _, n := Coend([]int{6}, []int{6}, arrows); len(subsets) != 6 || n != 3 {
		t.Errorf("%d subsets, %d classes", len(subsets), n)
	}
}

func TestCauchy(t *testing.T) {
	tests := []struct{ a, b, want []int }{
		{[]int{1, 2, 1}, []int{1, 1, 0, 3}, []int{1, 3, 3, 4, 6, 3}},
		{[]int{1, 0, 2}, []int{0, 3, 1}, []int{0, 3, 1, 6, 2}},
	}
	for _, c := range tests {
		if got := Cauchy(c.a, c.b); !reflect.DeepEqual(got, c.want) {
			t.Errorf("%v * %v = %v, want %v", c.a, c.b, got, c.want)
		}
	}
}

// The trace of the composite K² → K³ → K² in both orders.
func TestTrace(t *testing.T) {
	f := [][]int{{1, 2}, {0, 1}, {3, 0}}
	g := [][]int{{1, 0, 2}, {1, 1, 0}}
	gf, fg := multiply(g, f), multiply(f, g)
	if !reflect.DeepEqual(gf, [][]int{{7, 2}, {1, 3}}) ||
		!reflect.DeepEqual(fg, [][]int{{3, 2, 2}, {1, 1, 0}, {3, 0, 6}}) {
		t.Errorf("gf = %v, fg = %v", gf, fg)
	}
}

func multiply(a, b [][]int) [][]int {
	out := make([][]int, len(a))
	for i := range a {
		out[i] = make([]int, len(b[0]))
		for j := range b[0] {
			for k := range b {
				out[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return out
}
