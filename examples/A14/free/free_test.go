package free

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A14/algebra"
)

func max2(x, y int) int { return max(x, y) }
func min2(x, y int) int { return min(x, y) }

// two is the lattice 2 with the operations join and meet.
func two() *algebra.Algebra {
	return &algebra.Algebra{N: 2, Ops: []algebra.Op{algebra.Binary(2, max2), algebra.Binary(2, min2)}}
}

// zn is the group Z/n with the operations +, - and 0.
func zn(n int) *algebra.Algebra {
	return &algebra.Algebra{N: n, Ops: []algebra.Op{
		algebra.Binary(n, func(x, y int) int { return (x + y) % n }),
		algebra.Unary(n, func(x int) int { return (n - x) % n }),
		{Arity: 0, Table: []int{0}},
	}}
}

func sizes(t *testing.T, name string, a *algebra.Algebra, want []int) {
	t.Helper()
	for i, w := range want {
		if got := len(Free(a, i+1)); got != w {
			t.Errorf("%s: free algebra on %d generators has %d elements, want %d", name, i+1, got, w)
		}
	}
}

func TestLattice(t *testing.T) { sizes(t, "lattice 2", two(), []int{1, 4, 18, 166}) }

func TestSemilattice(t *testing.T) {
	a := &algebra.Algebra{N: 2, Ops: []algebra.Op{algebra.Binary(2, min2)}}
	sizes(t, "semilattice", a, []int{1, 3, 7})
}

func TestZ3(t *testing.T) { sizes(t, "Z/3", zn(3), []int{3, 9, 27}) }

func TestBoolean(t *testing.T) {
	a := two()
	a.Ops = append(a.Ops, algebra.Unary(2, func(x int) int { return 1 - x }),
		algebra.Op{Arity: 0, Table: []int{0}}, algebra.Op{Arity: 0, Table: []int{1}})
	sizes(t, "Boolean 2", a, []int{4, 16, 256})
}

func TestTerms(t *testing.T) {
	// The term x (y^{-1} z) of the figure, in Z/5 at x = 1, y = 2, z = 4.
	g := F(0, X(0), F(0, F(1, X(1)), X(2)))
	if v := Eval(zn(5), g, []int{1, 2, 4}); v != 3 {
		t.Errorf("x(y^-1 z) = %d, want 3", v)
	}
	// The median term lies in the free distributive lattice on three generators.
	m := F(0, F(0, F(1, X(0), X(1)), F(1, X(1), X(2))), F(1, X(2), X(0)))
	fd := Free(two(), 3)
	if !slices.ContainsFunc(fd, func(f []int) bool { return slices.Equal(f, TermOp(two(), m, 3)) }) {
		t.Error("the median is not in the free distributive lattice on three generators")
	}
}
