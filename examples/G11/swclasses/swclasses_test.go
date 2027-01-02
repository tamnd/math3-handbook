package swclasses

import (
	"reflect"
	"testing"
)

func TestSmall(t *testing.T) {
	cases := map[int]string{
		2: "1 + a + a^2",
		4: "1 + a + a^4",
		5: "1 + a^2 + a^4",
		9: "1 + a^2 + a^8",
	}
	for n, want := range cases {
		if got := Format(Tangent(n)); got != want {
			t.Errorf("w(T RP^%d) = %s, want %s", n, got, want)
		}
	}
	if got := Format(Inverse(Tangent(9))); got != "1 + a^2 + a^4 + a^6" {
		t.Errorf("inverse for RP^9 is %s", got)
	}
}

func TestParallelizable(t *testing.T) {
	var ones []int
	for n := 1; n <= 16; n++ {
		if Top(Tangent(n)) == 0 {
			ones = append(ones, n)
		}
	}
	if !reflect.DeepEqual(ones, []int{1, 3, 7, 15}) {
		t.Errorf("w = 1 for n = %v", ones)
	}
}

func TestInverse(t *testing.T) {
	for n := 1; n <= 40; n++ {
		w := Tangent(n)
		if p := Mul(w, Inverse(w)); Top(p) != 0 {
			t.Errorf("n = %d: w times its inverse is %s", n, Format(p))
		}
	}
}

func TestImmersion(t *testing.T) {
	for n := 1; n <= 200; n++ {
		s := 1
		for s <= n {
			s *= 2
		}
		if got := NoImmersion(n); got != s-2 {
			t.Errorf("n = %d: bound %d, want %d", n, got, s-2)
		}
	}
	for r := 1; r <= 6; r++ {
		n := 1 << r
		if NoImmersion(n) != 2*n-2 {
			t.Errorf("n = %d: bound %d", n, NoImmersion(n))
		}
	}
}

func TestDualClasses(t *testing.T) {
	v := DualClasses(4)
	want := []Hom{{true}, {true}, {true, true}, {true, false}, {true, true, true}}
	if !reflect.DeepEqual(v, want) {
		t.Errorf("dual classes %v", v)
	}
}

func TestGrassmann(t *testing.T) {
	if got := QuotientDims(4)[:6]; !reflect.DeepEqual(got, []int{1, 1, 2, 1, 1, 0}) {
		t.Errorf("Gr_2(R^4): %v", got)
	}
	for N := 2; N <= 14; N++ {
		q, c := QuotientDims(N), CellDims(N)
		if !reflect.DeepEqual(q, c) {
			t.Errorf("N = %d: quotient %v, cells %v", N, q, c)
		}
		sum := 0
		for _, x := range q {
			sum += x
		}
		if sum != N*(N-1)/2 {
			t.Errorf("N = %d: total %d", N, sum)
		}
	}
}
