package artinian

import (
	"reflect"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A7/rings"
)

// The numbers of A7, Chapter 3.

func TestSplitZ360(t *testing.T) {
	fs := SplitZn(360) // Section 3.6: Z/360 = Z/8 x Z/9 x Z/5
	var qs, idems []int
	for _, f := range fs {
		qs = append(qs, f.Q)
		idems = append(idems, f.Idem)
		if f.Idem*f.Idem%360 != f.Idem || f.Idem%f.Q != 1%f.Q || f.Idem%(360/f.Q) != 0 {
			t.Errorf("the idempotent %d of the factor Z/%d is wrong", f.Idem, f.Q)
		}
	}
	if !reflect.DeepEqual(qs, []int{8, 9, 5}) || !reflect.DeepEqual(idems, []int{225, 280, 216}) {
		t.Errorf("Z/360 splits as %v with idempotents %v, want [8 9 5] and [225 280 216]", qs, idems)
	}
	es := Idempotents(360)
	sort.Ints(es)
	if want := []int{0, 1, 81, 136, 145, 216, 225, 280}; !reflect.DeepEqual(es, want) {
		t.Errorf("the idempotents of Z/360 are %v, want %v", es, want)
	}
	if !reflect.DeepEqual(es, rings.Idempotents(360)) {
		t.Errorf("the idempotents of Z/360 disagree with a direct search")
	}
}

func TestSplitZ12(t *testing.T) {
	fs := SplitZn(12) // Z/12 = Z/4 x Z/3, with the idempotents 9 and 4
	if len(fs) != 2 || fs[0].Q != 4 || fs[0].E != 2 || fs[0].Idem != 9 || fs[1].Q != 3 || fs[1].Idem != 4 {
		t.Errorf("Z/12 splits as %+v", fs)
	}
}

func TestSplitPolyLocalOverF2(t *testing.T) {
	fs := SplitPoly(2, Poly{-1, 0, 0, 0, 1}) // x^4 - 1 = (x + 1)^4 over F_2, so the ring is local
	if len(fs) != 1 || !reflect.DeepEqual(fs[0].G, Poly{1, 1}) || fs[0].E != 4 || !reflect.DeepEqual(fs[0].Idem, Poly{1}) {
		t.Errorf("F_2[x]/(x^4 - 1) splits as %+v, want one factor (x + 1)^4", fs)
	}
}

func TestSplitPolyOverF5(t *testing.T) {
	f := Poly{-1, 0, 0, 0, 1} // x^4 - 1 has the four roots 1, 2, 3, 4 in F_5
	fs := SplitPoly(5, f)
	if len(fs) != 4 {
		t.Fatalf("F_5[x]/(x^4 - 1) has %d local factors, want 4", len(fs))
	}
	sum := Poly(nil)
	for _, pf := range fs {
		if len(pf.G) != 2 || pf.E != 1 || !IsIdempotent(5, f, pf.Idem) {
			t.Errorf("bad factor %+v", pf)
		}
		sum = sub(sum, pf.Idem, 5)
	}
	if !reflect.DeepEqual(sub(nil, sum, 5), Poly{1}) {
		t.Errorf("the idempotents add up to %v, want 1", sub(nil, sum, 5))
	}
	if !reflect.DeepEqual(fs[3].G, Poly{4, 1}) || !reflect.DeepEqual(fs[3].Idem, Poly{4, 4, 4, 4}) {
		t.Errorf("the factor at the root 1 is %+v, want x + 4 with idempotent 4(x^3 + x^2 + x + 1)", fs[3])
	}
}

func TestSplitPolyOverF3(t *testing.T) {
	fs := SplitPoly(3, Poly{-1, 0, 0, 0, 1}) // x^4 - 1 = (x - 1)(x + 1)(x^2 + 1) over F_3
	if len(fs) != 3 || !reflect.DeepEqual(fs[2].G, Poly{1, 0, 1}) {
		t.Errorf("F_3[x]/(x^4 - 1) splits as %+v, want a quadratic factor x^2 + 1", fs)
	}
}

func TestLength(t *testing.T) {
	cases := []struct {
		gens [][]int
		want int
		ok   bool
	}{
		{[][]int{{2, 0}, {1, 1}, {0, 3}}, 4, true}, // (x^2, xy, y^3): 1, x, y, y^2
		{[][]int{{2, 0}, {1, 1}, {0, 2}}, 3, true}, // (x, y)^2: 1, x, y
		{[][]int{{2, 0}, {0, 1}}, 2, true},         // (x^2, y): 1, x
		{[][]int{{3, 0}, {0, 4}}, 12, true},        // (x^3, y^4)
		{[][]int{{2, 0}, {1, 1}}, 0, false},        // (x^2, xy) has no power of y
	}
	for _, c := range cases {
		if got, ok := Length(2, c.gens); got != c.want || ok != c.ok {
			t.Errorf("Length(%v) = %d, %v, want %d, %v", c.gens, got, ok, c.want, c.ok)
		}
	}
}
