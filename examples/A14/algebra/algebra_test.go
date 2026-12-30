package algebra

import (
	"fmt"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A14/lattices"
)

// fromCovers builds the lattice whose order the covers generate; up[x] lists the elements that cover x.
func fromCovers(t *testing.T, n int, up map[int][]int) *Algebra {
	t.Helper()
	le := make([][]bool, n)
	for i := range n {
		le[i] = make([]bool, n)
		le[i][i] = true
	}
	for changed := true; changed; {
		changed = false
		for x := range n {
			for _, y := range up[x] {
				for z := range n {
					if le[y][z] && !le[x][z] {
						le[x][z], changed = true, true
					}
				}
			}
		}
	}
	p, err := lattices.New(n, func(i, j int) bool { return le[i][j] })
	if err != nil {
		t.Fatal(err)
	}
	tb, ok := p.Tables()
	if !ok {
		t.Fatal("not a lattice")
	}
	return Lattice(tb)
}

// N5 with 0, a, b, c, 1 as 0, 1, 2, 3, 4: 0 < a < b < 1 and 0 < c < 1.
func n5(t *testing.T) *Algebra {
	return fromCovers(t, 5, map[int][]int{0: {1, 3}, 1: {2}, 2: {4}, 3: {4}})
}

// M3 with 0, p, q, r, 1 as 0, 1, 2, 3, 4.
func m3(t *testing.T) *Algebra {
	return fromCovers(t, 5, map[int][]int{0: {1, 2, 3}, 1: {4}, 2: {4}, 3: {4}})
}

func chain(t *testing.T, n int) *Algebra {
	up := map[int][]int{}
	for i := range n - 1 {
		up[i] = []int{i + 1}
	}
	return fromCovers(t, n, up)
}

// The worked example ex:alc-n5-congruences and the exercise exr:alc-m3: N5 has 5 congruences, with the monolith
// that collapses a and b; M3 has 2.
func TestN5M3(t *testing.T) {
	a := n5(t)
	if got := len(a.Con()); got != 5 {
		t.Errorf("N5: %d congruences, want 5", got)
	}
	if m, ok := a.Monolith(); !ok || !slices.Equal(m, Partition{0, 1, 1, 2, 3}) {
		t.Errorf("N5: monolith %v", m)
	}
	if !m3(t).IsSimple() {
		t.Error("M3 is not simple")
	}
}

// The exercise exr:alc-2x2 and the figure fig:alc-con-lattices: 2 x 2 has 4 congruences, the kernels of the two
// projections are a factor pair, and the chain 3 has 4 congruences and no monolith.
func TestSquareAndChain(t *testing.T) {
	sq := fromCovers(t, 4, map[int][]int{0: {1, 2}, 1: {3}, 2: {3}})
	con := sq.Con()
	if len(con) != 4 {
		t.Fatalf("2 x 2: %d congruences", len(con))
	}
	if !IsFactorPair(sq.Cg([][2]int{{0, 1}}), sq.Cg([][2]int{{0, 2}})) {
		t.Error("2 x 2: the kernels of the projections are not a factor pair")
	}
	c3 := chain(t, 3)
	if len(c3.Con()) != 4 {
		t.Error("the chain 3 does not have 4 congruences")
	}
	if _, ok := c3.Monolith(); ok {
		t.Error("the chain 3 has a monolith")
	}
}

// The example ex:alc-cg-chain: in the chain 5, Cg(1, 3) has the classes {0}, {1, 2, 3}, {4}, and Cg(0, 4) is all.
func TestPrincipalInChain(t *testing.T) {
	c5 := chain(t, 5)
	if got := c5.Cg([][2]int{{1, 3}}); !slices.Equal(got, Partition{0, 1, 1, 1, 2}) {
		t.Errorf("Cg(1, 3) = %v", got)
	}
	if got := c5.Cg([][2]int{{0, 4}}); got.Classes() != 1 {
		t.Errorf("Cg(0, 4) = %v", got)
	}
}

// The subuniverse of N5 that a and c generate is {0, a, c, 1}.
func TestSg(t *testing.T) {
	if got := n5(t).Sg([]int{1, 3}); !slices.Equal(got, []int{0, 1, 3, 4}) {
		t.Errorf("Sg(a, c) = %v", got)
	}
}

// The exercise exr:alc-z6: the group Z/6 has 4 congruences, and the cosets of {0, 3} and {0, 2, 4} give a factor
// pair. In Z/4 the 3 congruences form a chain, and no pair other than the least and the largest is a factor pair.
func TestCyclic(t *testing.T) {
	zn := func(n int) *Algebra {
		return &Algebra{N: n, Ops: []Op{
			Binary(n, func(x, y int) int { return (x + y) % n }),
			Unary(n, func(x int) int { return (n - x) % n }),
			{Arity: 0, Table: []int{0}},
		}}
	}
	z6 := zn(6)
	if len(z6.Con()) != 4 {
		t.Error("Z/6 does not have 4 congruences")
	}
	if !IsFactorPair(z6.Cg([][2]int{{0, 3}}), z6.Cg([][2]int{{0, 2}})) {
		t.Error("Z/6: no factor pair")
	}
	con := zn(4).Con()
	if len(con) != 3 {
		t.Fatal("Z/4 does not have 3 congruences")
	}
	for _, p := range con {
		for _, q := range con {
			if IsFactorPair(p, q) && p.Classes() != 1 && q.Classes() != 1 {
				t.Errorf("Z/4: factor pair %v, %v", p, q)
			}
		}
	}
}

// The exercise exr:alc-compute: the number of congruences of each lattice with at most 6 elements, and the simple
// ones. The simple lattices with at most 6 elements are the chain 2, M3 and the lattice M4 with four atoms.
func TestSmallLattices(t *testing.T) {
	counts := []int{1, 1, 1, 2, 5, 15}
	// want holds the sorted numbers of congruences that the table in the solution of exr:alc-compute reports.
	want := [][]int{
		{1},
		{2},
		{4},
		{4, 8},
		{2, 5, 8, 8, 16},
		{2, 3, 3, 3, 4, 4, 7, 7, 8, 10, 10, 16, 16, 16, 32},
	}
	simple := 0
	for n := 1; n <= 6; n++ {
		ls := Lattices(n)
		if len(ls) != counts[n-1] {
			t.Fatalf("n = %d: %d lattices", n, len(ls))
		}
		var sizes []int
		for _, l := range ls {
			a := Lattice(l)
			sizes = append(sizes, len(a.Con()))
			if a.IsSimple() {
				simple++
				atoms := 0
				for x := 1; x < n; x++ {
					if isAtom(l, x) {
						atoms++
					}
				}
				if atoms != max(n-2, 1) {
					t.Errorf("n = %d: a simple lattice with %d atoms", n, atoms)
				}
			}
		}
		slices.Sort(sizes)
		t.Log(fmt.Sprintf("n = %d: numbers of congruences %v", n, sizes))
		if !slices.Equal(sizes, want[n-1]) {
			t.Errorf("n = %d: numbers of congruences %v, want %v", n, sizes, want[n-1])
		}
	}
	if simple != 3 {
		t.Errorf("%d simple lattices, want 3", simple)
	}
}

// isAtom reports whether x covers the bottom 0.
func isAtom(l *lattices.Table, x int) bool {
	if x == 0 {
		return false
	}
	for y := 1; y < l.N; y++ {
		if y != x && l.Join[y][x] == x {
			return false
		}
	}
	return true
}
