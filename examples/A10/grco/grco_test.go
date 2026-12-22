package grco

import (
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

// cyclicKernel is Z/n, on which the element g acts as multiplication by the
// integer unit(g).
func cyclicKernel(g Table, n int, unit func(g int) int) Kernel {
	k := Kernel{Add: Cyclic(n), Act: make([][]int, len(g))}
	for s := range g {
		k.Act[s] = make([]int, n)
		for a := range n {
			k.Act[s][a] = ((unit(s)*a)%n + n) % n
		}
	}
	return k
}

func one(int) int { return 1 }

func sign(g int) int { return 1 - 2*(g%2) }

func build(t *testing.T, g Table, k Kernel, f func(g, h int) int) Table {
	t.Helper()
	e := Extension(g, k, f)
	if err := e.Check(); err != nil {
		t.Fatal(err)
	}
	return e
}

// carry is the cocycle c_a on the cyclic group of order n.
func carry(n, a int) func(g, h int) int {
	return func(g, h int) int {
		if g+h >= n {
			return a
		}
		return 0
	}
}

var (
	four = Product(Cyclic(2), Cyclic(2))
	c8   = map[int]int{1: 1, 2: 1, 4: 2, 8: 4}
	c4c2 = map[int]int{1: 1, 2: 3, 4: 4}
	c222 = map[int]int{1: 1, 2: 7}
	d4   = map[int]int{1: 1, 2: 5, 4: 2}
	q8   = map[int]int{1: 1, 2: 1, 4: 6}
)

func TestOpening(t *testing.T) {
	g := Cyclic(2)
	for _, c := range []struct {
		unit func(int) int
		a    int
		want map[int]int
	}{{one, 0, c4c2}, {one, 1, c8}, {sign, 0, d4}, {sign, 2, q8}} {
		e := build(t, g, cyclicKernel(g, 4, c.unit), carry(2, c.a))
		if p := e.Profile(); !reflect.DeepEqual(p, c.want) {
			t.Errorf("a = %d: %v, want %v", c.a, p, c.want)
		}
	}
	// The class of 1 for the inversion is not a cocycle: 1 is not fixed.
	if Extension(g, cyclicKernel(g, 4, sign), carry(2, 1)).Check() == nil {
		t.Error("a is not fixed, but the table is a group")
	}
}

func TestFourGroup(t *testing.T) {
	if d := Dimensions(four, Trivial(four), 2, 2); !reflect.DeepEqual(d, []int{1, 2, 3}) {
		t.Fatal(d)
	}
	count := make(map[string]int)
	name := map[int]string{8: "C2^3", 6: "D4", 4: "C4xC2", 2: "Q8"}
	want := map[int]map[int]int{8: c222, 6: d4, 4: c4c2, 2: q8}
	for m := range 8 {
		f := func(v, w int) int {
			x, y, a, b := v%2, v/2, w%2, w/2
			return (m&1*x*a + m>>1&1*y*b + m>>2&1*y*a) % 2
		}
		e := build(t, four, cyclicKernel(four, 2, one), f)
		p := e.Profile()
		n := p[1] + p[2]
		if !reflect.DeepEqual(p, want[n]) {
			t.Errorf("form %d: %v", m, p)
		}
		count[name[n]]++
	}
	if !reflect.DeepEqual(count, map[string]int{"C2^3": 1, "D4": 3, "C4xC2": 3, "Q8": 1}) {
		t.Error(count)
	}
}

func TestCyclic(t *testing.T) {
	for n := 2; n <= 6; n++ {
		top := 2
		if n <= 3 {
			top = 4
		}
		h, err := Cohomology(Cyclic(n), Trivial(Cyclic(n)), top)
		if err != nil {
			t.Fatal(err)
		}
		for i, x := range h {
			want := chcx.Group{}
			switch {
			case i == 0:
				want.Rank = 1
			case i%2 == 0:
				want.Torsion = []int64{int64(n)}
			}
			if x.Rank != want.Rank || len(x.Torsion) != len(want.Torsion) ||
				len(x.Torsion) == 1 && x.Torsion[0] != want.Torsion[0] {
				t.Errorf("H^%d(C_%d, Z) = %v", i, n, x)
			}
		}
	}
}

func TestSignModule(t *testing.T) {
	g := Cyclic(2)
	m := Module{Rank: 1, Act: []chcx.Matrix{{{1}}, {{-1}}}}
	h, err := Cohomology(g, m, 5)
	if err != nil {
		t.Fatal(err)
	}
	for i, x := range h {
		if x.Rank != 0 || (len(x.Torsion) == 1) != (i%2 == 1) {
			t.Errorf("H^%d = %v", i, x)
		}
	}
	// The permutation module of rank 2 is coinduced.
	m = Module{Rank: 2, Act: []chcx.Matrix{chcx.Identity(2), {{0, 1}, {1, 0}}}}
	h, err = Cohomology(g, m, 5)
	if err != nil {
		t.Fatal(err)
	}
	for i, x := range h {
		if (x.Rank == 1) != (i == 0) || len(x.Torsion) != 0 {
			t.Errorf("permutation module: H^%d = %v", i, x)
		}
	}
}

// eight returns the groups of order 8 in the order of the exercise.
func eight(t *testing.T) []Table {
	g := Cyclic(2)
	k := cyclicKernel(g, 4, sign)
	return []Table{
		Cyclic(8), Product(Cyclic(4), g), Product(four, g),
		build(t, g, k, carry(2, 0)), build(t, g, k, carry(2, 2)),
	}
}

func TestOrderEight(t *testing.T) {
	want := [][]int{{1, 1, 1, 1}, {1, 2, 3, 4}, {1, 3, 6, 10}, {1, 2, 3, 4}, {1, 2, 2, 1}}
	for i, g := range eight(t) {
		d := Dimensions(g, Trivial(g), 3, 2)
		t.Log(d)
		if !reflect.DeepEqual(d, want[i]) {
			t.Errorf("group %d: %v, want %v", i, d, want[i])
		}
	}
}

// Two groups of order 16 with the same order profile and the same size of
// the center: C_4 x| C_4, which has a cyclic normal subgroup with a cyclic
// quotient of order 4, and Q_8 x C_2.
func TestOrderSixteen(t *testing.T) {
	g := Cyclic(4)
	a := build(t, g, cyclicKernel(g, 4, sign), carry(4, 0))
	b := Product(eight(t)[4], Cyclic(2))
	if !reflect.DeepEqual(a.Profile(), b.Profile()) || a.Center() != b.Center() {
		t.Error(a.Profile(), b.Profile(), a.Center(), b.Center())
	}
	if n, m := squares(a), squares(b); n == m {
		t.Errorf("both groups have %d squares", n)
	}
}

func squares(t Table) int {
	s := make(map[int]bool)
	for x := range t {
		s[t[x][x]] = true
	}
	return len(s)
}

func TestSymmetricThree(t *testing.T) {
	g := Cyclic(2)
	e := build(t, g, cyclicKernel(g, 3, sign), carry(2, 0))
	if !reflect.DeepEqual(e.Profile(), map[int]int{1: 1, 2: 3, 3: 2}) {
		t.Error(e.Profile())
	}
	h, err := Cohomology(e, Trivial(e), 2)
	if err != nil {
		t.Fatal(err)
	}
	// H^2(S_3, Z) = Hom(S_3, Q/Z) = Z/2.
	if h[1].Rank+len(h[1].Torsion) != 0 || h[2].Rank != 0 || !reflect.DeepEqual(h[2].Torsion, []int64{2}) {
		t.Error(h)
	}
	// Over F_3 the first class after degree 0 is in degree 3.
	if d := Dimensions(e, Trivial(e), 3, 3); !reflect.DeepEqual(d, []int{1, 0, 0, 1}) {
		t.Error(d)
	}
}
