package spec

import (
	"reflect"
	"testing"
)

// The numbers of A7, Chapter 1.

func TestPrimesZn(t *testing.T) {
	cases := []struct {
		n       int
		primes  []int
		nil     int
		reduced bool
	}{
		{12, []int{2, 3}, 6, false},   // Section 1.2: nil(Z/12) = (6), and Z/12 has the primes (2) and (3)
		{30, []int{2, 3, 5}, 0, true}, // exr:prsp-primes-zn
		{72, []int{2, 3}, 6, false},   // exr:prsp-nilradical-examples: 72 = 2^3 3^2
		{360, []int{2, 3, 5}, 30, false},
		{7, []int{7}, 0, true},
	}
	for _, c := range cases {
		got := PrimesZn(c.n)
		if !reflect.DeepEqual(got.Primes, c.primes) || got.Nil != c.nil || got.Reduced != c.reduced {
			t.Errorf("Z/%d: got %+v", c.n, got)
		}
	}
}

func TestFibreXSquaredPlusOne(t *testing.T) {
	f := []int{1, 0, 1} // x^2 + 1
	want := map[int][]Factor{
		2:  {{Poly{1, 1}, 2}},                  // (x + 1)^2: one point (2, x + 1), where the curve is tangent
		3:  {{Poly{1, 0, 1}, 1}},               // irreducible: one point (3, x^2 + 1)
		5:  {{Poly{2, 1}, 1}, {Poly{3, 1}, 1}}, // (x + 2)(x + 3) = (x - 3)(x - 2)
		7:  {{Poly{1, 0, 1}, 1}},
		13: {{Poly{5, 1}, 1}, {Poly{8, 1}, 1}}, // (x + 5)(x + 8) = (x - 8)(x - 5)
	}
	for p, w := range want {
		got, ok := FibreZx(f, p)
		if !ok || !reflect.DeepEqual(got, w) {
			t.Errorf("x^2 + 1 mod %d: got %v", p, got)
		}
	}
}

func TestFibreOther(t *testing.T) {
	if _, ok := FibreZx([]int{5, 10}, 5); ok {
		t.Errorf("10x + 5 is 0 mod 5, so V(5, 10x + 5) is the whole fibre")
	}
	got, _ := FibreZx([]int{0, -1, 0, 1}, 3) // x^3 - x = x(x + 1)(x + 2) mod 3
	want := []Factor{{Poly{0, 1}, 1}, {Poly{1, 1}, 1}, {Poly{2, 1}, 1}}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("x^3 - x mod 3: got %v", got)
	}
	got, _ = FibreZx([]int{1, 1, 0, 0, 1}, 2) // x^4 + x + 1 is irreducible over F_2
	if !reflect.DeepEqual(got, []Factor{{Poly{1, 1, 0, 0, 1}, 1}}) {
		t.Errorf("x^4 + x + 1 mod 2: got %v", got)
	}
	got, _ = FibreZx([]int{1, 0, 1, 0, 1}, 2) // x^4 + x^2 + 1 = (x^2 + x + 1)^2 over F_2
	if !reflect.DeepEqual(got, []Factor{{Poly{1, 1, 1}, 2}}) {
		t.Errorf("x^4 + x^2 + 1 mod 2: got %v", got)
	}
}

// exr:prsp-compute-65: the primes of Z[x] that contain 65 and x^2 + 1.
func TestCompute65(t *testing.T) {
	type point struct {
		p int
		g string
	}
	var pts []point
	for _, p := range PrimesZn(65).Primes {
		fs, _ := FibreZx([]int{1, 0, 1}, p)
		for _, f := range fs {
			pts = append(pts, point{p, f.G.String()})
		}
	}
	want := []point{{5, "x + 2"}, {5, "x + 3"}, {13, "x + 5"}, {13, "x + 8"}}
	if !reflect.DeepEqual(pts, want) {
		t.Errorf("primes over 65 on x^2 + 1: got %v", pts)
	}
}

func TestMinimalPrimes(t *testing.T) {
	cases := []struct {
		gens [][]int
		n    int
		want [][]int
	}{
		{[][]int{{1, 1, 0}, {1, 0, 1}}, 3, [][]int{{0}, {1, 2}}}, // (xy, xz) = (x) ∩ (y, z)
		{[][]int{{1, 1}}, 2, [][]int{{0}, {1}}},                  // the axes xy = 0
		{[][]int{{2, 0}, {1, 1}}, 2, [][]int{{0}}},               // (x^2, xy): the only minimal prime is (x)
		{[][]int{{1, 1, 0}, {0, 1, 1}, {1, 0, 1}}, 3, [][]int{{0, 1}, {0, 2}, {1, 2}}},
		{[][]int{{0, 0}}, 2, nil},
	}
	for _, c := range cases {
		if got := MinimalPrimes(c.gens, c.n); !reflect.DeepEqual(got, c.want) {
			t.Errorf("minimal primes of %v: got %v", c.gens, got)
		}
	}
}
