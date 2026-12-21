package localize

import (
	"reflect"
	"testing"
)

// The numbers of A7, Chapter 2.

func TestInvertTwoInZ6(t *testing.T) {
	r := New(6, 2) // Section 2.1: S = {1, 2, 4}, and the kernel is {0, 3}
	if got := len(r.Elements()); got != 3 {
		t.Errorf("Z/6 with 2 inverted has %d elements, want 3", got)
	}
	if !r.Killed[3] || r.Killed[1] {
		t.Errorf("kernel of Z/6 -> Z/6[1/2] is wrong: %v", r.Killed)
	}
	if !r.Equal(Frac{1, 2}, Frac{2, 1}) { // 1/2 = 2 in Z/3
		t.Errorf("1/2 should equal 2")
	}
	if !r.Equal(r.Add(Frac{1, 2}, Frac{1, 2}), Frac{1, 1}) {
		t.Errorf("1/2 + 1/2 should equal 1")
	}
	if !r.Equal(r.Mul(Frac{1, 2}, Frac{2, 1}), Frac{1, 1}) {
		t.Errorf("(1/2) 2 should equal 1")
	}
}

func TestZ12AtPrimes(t *testing.T) {
	if got := len(AtPrime(12, 2).Elements()); got != 4 { // prop:lclz-z12: (Z/12)_(2) = Z/4
		t.Errorf("(Z/12)_(2) has %d elements, want 4", got)
	}
	if got := len(AtPrime(12, 3).Elements()); got != 3 { // (Z/12)_(3) = Z/3
		t.Errorf("(Z/12)_(3) has %d elements, want 3", got)
	}
}

func TestNilpotentInverted(t *testing.T) {
	if got := len(New(8, 2).Elements()); got != 1 { // inverting a nilpotent gives the zero ring
		t.Errorf("Z/8 with 2 inverted has %d elements, want 1", got)
	}
}

func TestLocals(t *testing.T) {
	want := []Local{{2, 3, 8}, {3, 2, 9}, {5, 1, 5}} // exr:lclz-compute-360: 360 = 8 9 5
	if got := Locals(360); !reflect.DeepEqual(got, want) {
		t.Errorf("Locals(360) = %v", got)
	}
	for _, l := range want { // the sizes agree with the rings of fractions
		if got := len(AtPrime(360, l.P).Elements()); got != l.Q {
			t.Errorf("(Z/360)_(%d) has %d elements, want %d", l.P, got, l.Q)
		}
	}
	seen := map[[3]int]bool{} // Z/360 embeds in its localizations
	for a := 0; a < 360; a++ {
		im := Image(360, a)
		k := [3]int{im[0], im[1], im[2]}
		if seen[k] {
			t.Fatalf("two elements of Z/360 have the image %v", k)
		}
		seen[k] = true
	}
	if got := Image(360, 100); !reflect.DeepEqual(got, []int{4, 1, 0}) {
		t.Errorf("Image(360, 100) = %v", got)
	}
}

func TestQuadraticFibres(t *testing.T) {
	cases := []struct {
		d, p int
		kind string
		n    int
	}{
		{-1, 2, "ramified", 1}, // Z[i] over 2: (x + 1)^2
		{-1, 3, "inert", 0},    // Z[i] over 3: one point, F_9
		{-1, 5, "split", 2},    // Z[i] over 5: x = 2 and x = 3
		{-1, 7, "inert", 0},
		{-1, 13, "split", 2},
		{-5, 2, "ramified", 1}, // Z[√-5] over 2: one point with a nilpotent
		{-5, 3, "split", 2},
		{-5, 5, "ramified", 1},
		{-5, 7, "split", 2},
	}
	for _, c := range cases {
		f := QuadraticFibre(c.d, c.p)
		if f.Kind != c.kind || len(f.Roots) != c.n || f.Nilpotent != (c.kind == "ramified") {
			t.Errorf("d = %d, p = %d: got %+v", c.d, c.p, f)
		}
	}
}

func TestGenerators(t *testing.T) {
	a := [][]int{{2, 4, 0}, {2, 14, 10}} // Section 2.8: M = Z/2 + Z/10, Fitt_0 = (20), Fitt_1 = (2)
	want := map[int]int{2: 2, 3: 0, 5: 1, 7: 0}
	for p, w := range want {
		if got := Generators(a, p); got != w {
			t.Errorf("M_(%d) needs %d generators, want %d", p, got, w)
		}
	}
}
