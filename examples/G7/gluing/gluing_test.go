package gluing

import (
	"slices"
	"testing"
)

func same(a, b [][]int) bool { return slices.EqualFunc(a, b, slices.Equal[[]int]) }

func sorted(a [][]int) [][]int { return slices.SortedFunc(slices.Values(a), slices.Compare[[]int]) }

// The action (wx, w^-1 y) has the invariants xy, x^n and y^n.
func TestOppositeWeights(t *testing.T) {
	for n := 1; n <= 8; n++ {
		want := [][]int{{0, n}, {1, 1}, {n, 0}}
		if n == 1 {
			want = [][]int{{0, 1}, {1, 0}}
		}
		if got := sorted(Invariants([]int{n}, [][]int{{1, -1}})); !same(got, want) {
			t.Errorf("n = %d: %v", n, got)
		}
	}
}

// The action (wx, wy) has all monomials of degree n as generators.
func TestEqualWeights(t *testing.T) {
	for n := 1; n <= 8; n++ {
		got := Invariants([]int{n}, [][]int{{1, 1}})
		if !same(got, monomials(2, n)) || len(got) != n+1 {
			t.Errorf("n = %d: %v", n, got)
		}
	}
}

// Even sign changes on A^3 have the invariants x^2, y^2, z^2 and xyz, all sign changes only the squares.
func TestSignChanges(t *testing.T) {
	even := [][]int{{0, 0, 2}, {0, 2, 0}, {1, 1, 1}, {2, 0, 0}}
	if got := sorted(Invariants([]int{2, 2}, [][]int{{1, 1, 0}, {0, 1, 1}})); !same(got, even) {
		t.Errorf("even: %v", got)
	}
	all := [][]int{{0, 0, 2}, {0, 2, 0}, {2, 0, 0}}
	if got := sorted(Invariants([]int{2, 2, 2}, [][]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}})); !same(got, all) {
		t.Errorf("all: %v", got)
	}
}

// Each invariant monomial of degree at most twice the order is a product of kept ones.
func TestProducts(t *testing.T) {
	n, w := []int{2, 3}, [][]int{{1, 0, 1}, {1, 2, 0}}
	gens := Invariants(n, w)
	var product func(a []int) bool
	product = func(a []int) bool {
		if slices.Max(a) == 0 {
			return true
		}
		for _, g := range gens {
			if divides(g, a) {
				b := slices.Clone(a)
				for j := range b {
					b[j] -= g[j]
				}
				return product(b)
			}
		}
		return false
	}
	for d := 1; d <= 12; d++ {
		for _, a := range monomials(3, d) {
			if invariant(a, n, w) != product(a) {
				t.Errorf("%v", a)
			}
		}
	}
}

func TestSections(t *testing.T) {
	for _, p := range []int{2, 7} {
		for d := -6; d <= 6; d++ {
			if got := Sections(d, 10, p); got != max(d+1, 0) {
				t.Errorf("d = %d, p = %d: %d", d, p, got)
			}
		}
	}
}

func TestRank(t *testing.T) {
	if r := rank([][]int{{0, 1, 2}, {3, 1, 0}, {3, 2, 2}}, 7); r != 2 {
		t.Errorf("rank %d", r)
	}
}
