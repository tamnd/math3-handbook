package exact

import (
	"math/big"
	"reflect"
	"testing"
)

func TestHomology(t *testing.T) {
	circle := [][][]int64{{{-1, -1, 0}, {1, 0, -1}, {0, 1, 1}}}
	cases := []struct {
		name string
		dims []int
		d    [][][]int64
		want []Homology
	}{
		// the boundary of a triangle: vertices v0, v1, v2, edges e01, e02, e12
		{"circle", []int{3, 3}, circle, []Homology{{1, nil}, {1, nil}}},
		// the filled triangle: one face with boundary e12 - e02 + e01
		{"triangle", []int{3, 3, 1}, append(circle, [][]int64{{1}, {-1}, {1}}),
			[]Homology{{1, nil}, {0, nil}, {0, nil}}},
		// the torus from a square with the diagonal c: one vertex, edges
		// a, b, c, faces U and L with boundary a + b - c each
		{"torus", []int{1, 3, 2}, [][][]int64{{{0, 0, 0}}, {{1, 1}, {1, 1}, {-1, -1}}},
			[]Homology{{1, nil}, {2, nil}, {1, nil}}},
		// the projective plane: vertices v, w, edges a = w - v, b = v - w,
		// c = 0, faces U = a + b - c and L = a + b + c
		{"projective plane", []int{2, 3, 2}, [][][]int64{{{-1, 1, 0}, {1, -1, 0}}, {{1, 1}, {1, 1}, {-1, 1}}},
			[]Homology{{1, nil}, {0, []int64{2}}, {0, nil}}},
	}
	for _, c := range cases {
		got, err := Complex(c.dims, c.d)
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		if !reflect.DeepEqual(got, c.want) {
			t.Errorf("%s: homology %v, want %v", c.name, got, c.want)
		}
	}
	// d1 d2 is not zero: the face has boundary e01 + e02 + e12
	if _, err := Complex([]int{3, 3, 1}, append(circle, [][]int64{{1}, {1}, {1}})); err != ErrComplex {
		t.Errorf("a non-complex was accepted")
	}
}

func cyc(n ...int) Group { return Group{Mod: n} }

func TestSnake(t *testing.T) {
	z2, z4, z3, z9 := cyc(2), cyc(4), cyc(3), cyc(9)
	v := cyc(2, 2)
	type diagram struct {
		name                  string
		f, g, f2, g2, a, b, c Hom
		orders                [6]int
		delta                 map[int]int
	}
	twice := Hom{z2, z4, [][]int{{2}}}
	red := Hom{z4, z2, [][]int{{1}}}
	thrice := Hom{z3, z9, [][]int{{3}}}
	red3 := Hom{z9, z3, [][]int{{1}}}
	in1 := Hom{z2, v, [][]int{{1, 0}}}
	pr2 := Hom{v, z2, [][]int{{0}, {1}}}
	cases := []diagram{
		// multiplication by 2 on 0 -> Z/2 -> Z/4 -> Z/2 -> 0
		{"2 on Z/4", twice, red, twice, red,
			Hom{z2, z2, [][]int{{0}}}, Hom{z4, z4, [][]int{{2}}}, Hom{z2, z2, [][]int{{0}}},
			[6]int{2, 2, 2, 2, 2, 2}, map[int]int{0: 0, 1: 1}},
		// multiplication by 2 on 0 -> Z/3 -> Z/9 -> Z/3 -> 0 is an isomorphism
		{"2 on Z/9", thrice, red3, thrice, red3,
			Hom{z3, z3, [][]int{{2}}}, Hom{z9, z9, [][]int{{2}}}, Hom{z3, z3, [][]int{{2}}},
			[6]int{1, 1, 1, 1, 1, 1}, map[int]int{0: 0}},
		// multiplication by 2 on the split sequence 0 -> Z/2 -> V -> Z/2 -> 0
		{"2 on V", in1, pr2, in1, pr2,
			Hom{z2, z2, [][]int{{0}}}, Hom{v, v, [][]int{{0, 0}, {0, 0}}}, Hom{z2, z2, [][]int{{0}}},
			[6]int{2, 4, 2, 2, 4, 2}, map[int]int{0: 0, 1: 0}},
	}
	for _, c := range cases {
		s, err := SnakeOf(c.f, c.g, c.f2, c.g2, c.a, c.b, c.c)
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		if s.Orders() != c.orders {
			t.Errorf("%s: orders %v, want %v", c.name, s.Orders(), c.orders)
		}
		if !reflect.DeepEqual(s.Delta, c.delta) {
			t.Errorf("%s: delta %v, want %v", c.name, s.Delta, c.delta)
		}
		if !s.Exact(c.f, c.g, c.f2, c.g2, c.a, c.b, c.c) {
			t.Errorf("%s: the snake sequence is not exact", c.name)
		}
		o := s.Orders()
		if o[0]*o[2]*o[4] != o[1]*o[3]*o[5] {
			t.Errorf("%s: the alternating product of the orders is not 1", c.name)
		}
	}
	// a square that does not commute: b = 1 but a = 0
	_, err := SnakeOf(twice, red, twice, red, Hom{z2, z2, [][]int{{0}}}, Hom{z4, z4, [][]int{{1}}}, Hom{z2, z2, [][]int{{1}}})
	if err != ErrSquare {
		t.Errorf("a diagram that does not commute was accepted")
	}
}

func TestIndex(t *testing.T) {
	z2, z4, z6 := cyc(2), cyc(4), cyc(6)
	h := Hom{z2, z4, [][]int{{2}}}
	g := Hom{z4, z2, [][]int{{1}}}
	m := Hom{z6, z6, [][]int{{2}}}
	for _, x := range []Hom{h, g, m} {
		if err := x.Check(); err != nil {
			t.Fatal(err)
		}
	}
	if err := (Hom{z2, z4, [][]int{{1}}}).Check(); err != ErrHom {
		t.Errorf("the map 1 -> 1 from Z/2 to Z/4 was accepted")
	}
	cases := []struct {
		name string
		h    Hom
		want *big.Rat
	}{
		{"2: Z/2 -> Z/4", h, big.NewRat(2, 1)},
		{"reduction Z/4 -> Z/2", g, big.NewRat(1, 2)},
		{"2 on Z/6", m, big.NewRat(1, 1)},
		{"the composite", Compose(g, h), big.NewRat(1, 1)},
	}
	for _, c := range cases {
		if got := c.h.Index(); got.Cmp(c.want) != 0 {
			t.Errorf("%s: index %v, want %v", c.name, got, c.want)
		}
	}
	// the index of a composite is the product of the indices
	p := new(big.Rat).Mul(g.Index(), h.Index())
	if Compose(g, h).Index().Cmp(p) != 0 {
		t.Errorf("i(gh) = %v, i(g) i(h) = %v", Compose(g, h).Index(), p)
	}
}
