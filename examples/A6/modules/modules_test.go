package modules

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/field"
)

func ratMat(a [][]int64) [][]*big.Rat {
	m := make([][]*big.Rat, len(a))
	for i := range a {
		m[i] = make([]*big.Rat, len(a[i]))
		for j, x := range a[i] {
			m[i][j] = big.NewRat(x, 1)
		}
	}
	return m
}

func TestCommutantDimensions(t *testing.T) {
	q := field.Q{}
	cases := []struct {
		name string
		n    int
		mats [][][]int64
		dim  int
	}{
		{"identity", 2, [][][]int64{{{1, 0}, {0, 1}}}, 4},
		{"nilpotent block", 2, [][][]int64{{{0, 1}, {0, 0}}}, 2},
		{"diag(1,2)", 2, [][][]int64{{{1, 0}, {0, 2}}}, 2},
		{"diag(1,1,2)", 3, [][][]int64{{{1, 0, 0}, {0, 1, 0}, {0, 0, 2}}}, 5},
		{"E12 and E21", 2, [][][]int64{{{0, 1}, {0, 0}}, {{0, 0}, {1, 0}}}, 1},
		{"rotation", 2, [][][]int64{{{0, -1}, {1, 0}}}, 2},
		{"J3(0)", 3, [][][]int64{{{0, 1, 0}, {0, 0, 1}, {0, 0, 0}}}, 3},
		{"no matrices", 2, nil, 4},
	}
	for _, c := range cases {
		var mats [][][]*big.Rat
		for _, a := range c.mats {
			mats = append(mats, ratMat(a))
		}
		b, err := Commutant[*big.Rat](q, c.n, mats)
		if err != nil {
			t.Fatal(err)
		}
		if len(b) != c.dim {
			t.Errorf("%s: commutant has dimension %d, want %d", c.name, len(b), c.dim)
		}
		// Each basis matrix commutes with each matrix.
		for _, x := range b {
			for _, a := range mats {
				if !equal(mul(q, x, a), mul(q, a, x)) {
					t.Errorf("%s: a basis matrix does not commute", c.name)
				}
			}
		}
	}
}

func TestCommutantOverF2(t *testing.T) {
	f, _ := field.NewFp(2)
	// x^2 + x + 1 is irreducible over F_2, so the commutant of its
	// companion matrix is the field F_4, of dimension 2.
	b, err := Commutant[int64](f, 2, [][][]int64{{{0, 1}, {1, 1}}})
	if err != nil {
		t.Fatal(err)
	}
	if len(b) != 2 {
		t.Errorf("dimension %d, want 2", len(b))
	}
	if _, err := Commutant[int64](f, 2, [][][]int64{{{0, 1}}}); err != ErrShape {
		t.Errorf("want ErrShape, got %v", err)
	}
}

func mul(q field.Q, a, b [][]*big.Rat) [][]*big.Rat {
	n := len(a)
	c := make([][]*big.Rat, n)
	for i := range c {
		c[i] = make([]*big.Rat, n)
		for j := range c[i] {
			s := q.Zero()
			for k := 0; k < n; k++ {
				s = q.Add(s, q.Mul(a[i][k], b[k][j]))
			}
			c[i][j] = s
		}
	}
	return c
}

func equal(a, b [][]*big.Rat) bool {
	for i := range a {
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

func TestSubmoduleCounts(t *testing.T) {
	e := func(i, j int) [][]int { // matrix unit of M_2
		m := [][]int{{0, 0}, {0, 0}}
		m[i][j] = 1
		return m
	}
	cases := []struct {
		name  string
		mods  []int
		acts  [][][]int
		count int
	}{
		{"Z/12 over Z", []int{12}, nil, 6},
		{"Z/4 + Z/2 over Z", []int{4, 2}, nil, 8},
		{"F_2^2 over F_2", []int{2, 2}, nil, 5},
		{"F_3^2 over F_3", []int{3, 3}, nil, 6},
		{"F_2^2 over F_2[x], x nilpotent", []int{2, 2}, [][][]int{{{0, 0}, {1, 0}}}, 3},
		{"F_2^2 over F_2[x], x^2+x+1", []int{2, 2}, [][][]int{{{0, 1}, {1, 1}}}, 2},
		{"F_2^2 over F_2[x], x = 1", []int{2, 2}, [][][]int{{{1, 0}, {0, 1}}}, 5},
		{"F_2^2 over M_2(F_2)", []int{2, 2}, [][][]int{e(0, 0), e(0, 1), e(1, 0), e(1, 1)}, 2},
		{"F_2^2 over T_2(F_2)", []int{2, 2}, [][][]int{e(0, 0), e(0, 1), e(1, 1)}, 3},
		{"F_2[C_2] over itself", []int{2, 2}, [][][]int{{{0, 1}, {1, 0}}}, 3},
		{"F_3[C_2] over itself", []int{3, 3}, [][][]int{{{0, 1}, {1, 0}}}, 4},
	}
	for _, c := range cases {
		m, err := New(c.mods, c.acts)
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		subs := m.Submodules()
		if len(subs) != c.count {
			t.Errorf("%s: %d submodules, want %d", c.name, len(subs), c.count)
		}
		if len(subs[0]) != 1 || len(subs[len(subs)-1]) != m.Size() {
			t.Errorf("%s: the list must start at 0 and end at the module", c.name)
		}
	}
}

func TestSpanAndErrors(t *testing.T) {
	m, _ := New([]int{12}, nil)
	if s := m.Span([]int{8}); len(s) != 3 { // <8> = <4> = {0, 4, 8}
		t.Errorf("span of 8 in Z/12 has %d elements, want 3", len(s))
	}
	if s := m.Span([]int{8, 3}); len(s) != 12 {
		t.Errorf("span of 8 and 3 has %d elements, want 12", len(s))
	}
	// Multiplication by 1 from Z/2 to Z/4 is not well defined.
	if _, err := New([]int{4, 2}, [][][]int{{{0, 1}, {0, 0}}}); err != ErrAction {
		t.Errorf("want ErrAction, got %v", err)
	}
	// The map Z/2 -> Z/4 that sends 1 to 2 is well defined.
	if _, err := New([]int{4, 2}, [][][]int{{{0, 2}, {0, 0}}}); err != nil {
		t.Errorf("want no error, got %v", err)
	}
}

func TestCommutingPairs(t *testing.T) {
	cases := []struct{ p, pairs, classes int }{{2, 88, 28}, {3, 945, 117}}
	for _, c := range cases {
		pairs, classes := CommutingPairClasses(c.p)
		if pairs != c.pairs || classes != c.classes {
			t.Errorf("p = %d: %d pairs and %d classes, want %d and %d",
				c.p, pairs, classes, c.pairs, c.classes)
		}
	}
}
