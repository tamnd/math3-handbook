package sl2

import (
	"math/big"
	"reflect"
	"testing"
)

func ints(rows ...[]int64) Mat {
	m := Zero(len(rows))
	for i, r := range rows {
		for j, x := range r {
			m[i][j].SetInt64(x)
		}
	}
	return m
}

func scalar(n int, a, b int64) Mat { return Scale(big.NewRat(a, b), Unit(n)) }

// Section 2.3: the formulas give a module V(m).
func TestIrreducible(t *testing.T) {
	for m := 0; m <= 10; m++ {
		if !Irreducible(m).IsModule() {
			t.Errorf("V(%d): the brackets fail", m)
		}
	}
	v := Irreducible(3)
	if !Equal(v.E, ints([]int64{0, 3, 0, 0}, []int64{0, 0, 2, 0}, []int64{0, 0, 0, 1}, []int64{0, 0, 0, 0})) ||
		!Equal(v.F, ints([]int64{0, 0, 0, 0}, []int64{1, 0, 0, 0}, []int64{0, 2, 0, 0}, []int64{0, 0, 3, 0})) {
		t.Error("V(3): wrong matrices")
	}
}

// Section 2.7: c commutes with e, h, f, and acts on V(m) by m(m+2)/2.
func TestCentral(t *testing.T) {
	for m := 0; m <= 10; m++ {
		if !Equal(Irreducible(m).Central(), scalar(m+1, int64(m*(m+2)), 2)) {
			t.Errorf("c on V(%d) is not m(m+2)/2", m)
		}
	}
	if !Equal(Irreducible(3).Central(), scalar(4, 15, 2)) || !Equal(Irreducible(7).Central(), scalar(8, 63, 2)) {
		t.Error("c on V(3) or V(7)")
	}
	w := Tensor(Irreducible(3), Irreducible(2))
	c := w.Central()
	for _, x := range []Mat{w.E, w.H, w.F} {
		if !Equal(Bracket(c, x), Zero(12)) {
			t.Error("c is not central on V(3) tensor V(2)")
		}
	}
	// (c - 35/2)(c - 15/2)(c - 3/2) = 0 on V(5) + V(3) + V(1).
	p := Unit(12)
	for _, a := range []int64{35, 15, 3} {
		p = Mul(p, Add(c, scalar(12, -a, 2)))
	}
	if !Equal(p, Zero(12)) {
		t.Error("c on V(3) tensor V(2) has the wrong eigenvalues")
	}
}

// Section 2.6: the Clebsch-Gordan formula, and the threefold products.
func TestTensor(t *testing.T) {
	for m := 0; m <= 6; m++ {
		for n := 0; n <= m; n++ {
			want := map[int]int{}
			for k := m - n; k <= m+n; k += 2 {
				want[k] = 1
			}
			v := Tensor(Irreducible(m), Irreducible(n))
			if got, ok := Summands(Weights(v)); !ok || !reflect.DeepEqual(got, want) {
				t.Errorf("V(%d) tensor V(%d): %v", m, n, got)
			}
		}
	}
	for _, c := range []struct {
		a, b, c, dim int
		want         map[int]int
	}{
		{2, 2, 1, 18, map[int]int{5: 1, 3: 2, 1: 2}},
		{4, 3, 2, 60, map[int]int{9: 1, 7: 2, 5: 3, 3: 3, 1: 2}},
	} {
		v := Tensor(Tensor(Irreducible(c.a), Irreducible(c.b)), Irreducible(c.c))
		if got, ok := Summands(Weights(v)); !ok || !reflect.DeepEqual(got, c.want) || len(v.H) != c.dim || !v.IsModule() {
			t.Errorf("V(%d) V(%d) V(%d): %v", c.a, c.b, c.c, got)
		}
	}
}

// Section 2.4: multiplicities that belong to no module.
func TestSummandsReject(t *testing.T) {
	for _, bad := range []map[int]int{{2: 1, -2: 1}, {1: 1}, {-1: 1}, {2: 2, 0: 1, -2: 2}} {
		if _, ok := Summands(bad); ok {
			t.Errorf("%v was accepted", bad)
		}
	}
	got, ok := Summands(map[int]int{4: 1, 3: 2, 2: 2, 1: 2, 0: 3, -1: 2, -2: 2, -3: 2, -4: 1})
	if !ok || !reflect.DeepEqual(got, map[int]int{4: 1, 3: 2, 2: 1, 0: 1}) {
		t.Error(got)
	}
}

// Section 2.5: the adjoint module of sl_3 under two sl2-triples.
func TestSl3(t *testing.T) {
	a := Adjoint(ints([]int64{0, 1, 0}, []int64{0, 0, 0}, []int64{0, 0, 0}),
		ints([]int64{1, 0, 0}, []int64{0, -1, 0}, []int64{0, 0, 0}),
		ints([]int64{0, 0, 0}, []int64{1, 0, 0}, []int64{0, 0, 0}))
	b := Adjoint(ints([]int64{0, 1, 0}, []int64{0, 0, 1}, []int64{0, 0, 0}),
		ints([]int64{2, 0, 0}, []int64{0, 0, 0}, []int64{0, 0, -2}),
		ints([]int64{0, 0, 0}, []int64{2, 0, 0}, []int64{0, 2, 0}))
	if !a.IsModule() || !b.IsModule() {
		t.Fatal("not a module")
	}
	if got, _ := Summands(Weights(a)); !reflect.DeepEqual(got, map[int]int{2: 1, 1: 2, 0: 1}) {
		t.Error(got)
	}
	if got, _ := Summands(Weights(b)); !reflect.DeepEqual(got, map[int]int{4: 1, 2: 1}) {
		t.Error(got)
	}
}

// Section 2.8: the cubic polynomials over F_3.
func TestCharThree(t *testing.T) {
	e, h, f := PolyMod(3, 3)
	for _, c := range []struct {
		v    []int
		want int
	}{{[]int{1, 0, 0, 0}, 1}, {[]int{0, 0, 0, 1}, 1}, {[]int{0, 1, 0, 0}, 4}, {[]int{0, 0, 1, 0}, 4}} {
		if got := Generated(c.v, 3, e, h, f); got != c.want {
			t.Errorf("%v generates dimension %d, want %d", c.v, got, c.want)
		}
	}
	e, h, f = PolyMod(3, 5)
	if Generated([]int{1, 0, 0, 0}, 5, e, h, f) != 4 {
		t.Error("over F_5 the cubics are irreducible")
	}
}

// Section 2.9: partitions in a box and the weights of a symmetric power.
func TestBoxes(t *testing.T) {
	if got := Boxes(3, 3); !reflect.DeepEqual(got, []int{1, 1, 2, 3, 3, 3, 3, 2, 1, 1}) {
		t.Error(got)
	}
	for a := 0; a <= 6; a++ {
		for b := 0; b <= 6; b++ {
			w := map[int]int{}
			for s, n := range Boxes(a, b) {
				w[a*b-2*s] = n
			}
			if _, ok := Summands(w); !ok {
				t.Errorf("box %d by %d", a, b)
			}
		}
	}
	got, _ := Summands(map[int]int{9: 1, 7: 1, 5: 2, 3: 3, 1: 3, -1: 3, -3: 3, -5: 2, -7: 1, -9: 1})
	if !reflect.DeepEqual(got, map[int]int{9: 1, 5: 1, 3: 1}) {
		t.Error(got)
	}
}
