package brackets

import (
	"math/big"
	"testing"
)

func table(t *testing.T, basis []Mat) Table {
	t.Helper()
	c, err := StructureConstants(basis)
	if err != nil {
		t.Fatal(err)
	}
	return c
}

func vec(xs ...int64) []*big.Rat {
	v := make([]*big.Rat, len(xs))
	for i, x := range xs {
		v[i] = big.NewRat(x, 1)
	}
	return v
}

func equal(a, b []*big.Rat) bool {
	for i := range a {
		if a[i].Cmp(b[i]) != 0 {
			return false
		}
	}
	return true
}

func TestSL2(t *testing.T) {
	c := table(t, SL2()) // basis e, h, f
	cases := []struct {
		i, j int
		want []*big.Rat
	}{
		{1, 0, vec(2, 0, 0)},  // [h, e] = 2e
		{1, 2, vec(0, 0, -2)}, // [h, f] = -2f
		{0, 2, vec(0, 1, 0)},  // [e, f] = h
	}
	for _, tc := range cases {
		if !equal(c[tc.i][tc.j], tc.want) {
			t.Errorf("[x_%d, x_%d] = %v, want %v", tc.i, tc.j, c[tc.i][tc.j], tc.want)
		}
	}
	if n, f := Jacobi(c); n != 27 || f != 0 {
		t.Errorf("Jacobi on sl_2: %d checked, %d failed", n, f)
	}
	if d := len(Derivations(c)); d != 3 {
		t.Errorf("dim Der sl_2 = %d, want 3", d)
	}
	if z, d := CenterDim(c), DerivedDim(c); z != 0 || d != 3 {
		t.Errorf("sl_2: center %d, derived %d", z, d)
	}
}

func TestAdjointSL2(t *testing.T) {
	c := table(t, SL2())
	want := [][][]int64{
		{{0, -2, 0}, {0, 0, 1}, {0, 0, 0}}, // ad e
		{{2, 0, 0}, {0, 0, 0}, {0, 0, -2}}, // ad h
		{{0, 0, 0}, {-1, 0, 0}, {0, 2, 0}}, // ad f
	}
	for i := range 3 {
		a := Ad(c, i)
		for r := range 3 {
			if !equal(a[r], vec(want[i][r]...)) {
				t.Errorf("ad x_%d row %d = %v", i, r, a[r])
			}
		}
	}
}

func TestSL3Jacobi(t *testing.T) {
	c := table(t, SL3())
	if n, f := Jacobi(c); n != 512 || f != 0 {
		t.Fatalf("Jacobi on sl_3: %d checked, %d failed", n, f)
	}
	pairs, consts := 0, 0
	for i := range c {
		for j := range c[i] {
			n := 0
			for k := range c[i][j] {
				if c[i][j][k].Sign() != 0 {
					n++
				}
			}
			consts += n
			if n > 0 {
				pairs++
			}
		}
	}
	if pairs != 42 || consts != 44 {
		t.Errorf("sl_3: %d nonzero brackets and %d nonzero constants, want 42 and 44", pairs, consts)
	}
	// [E_12, E_21] = E_11 - E_22 is entry (0, 2, 6). Change it to 2, keeping [x, y] = -[y, x].
	c[0][2][6].SetInt64(2)
	c[2][0][6].SetInt64(-2)
	if _, f := Jacobi(c); f != 36 {
		t.Errorf("changed table: %d triples fail, want 36", f)
	}
}

func TestDerivations(t *testing.T) {
	cases := []struct {
		name          string
		basis         []Mat
		der, center   int
		derived, size int
	}{
		{"Heisenberg", Heisenberg(), 6, 1, 1, 3},
		{"two-dimensional", TwoDim(), 2, 0, 1, 2},
		{"b_2", B2(), 4, 1, 1, 3},
		{"sl_3", SL3(), 8, 0, 8, 8},
		{"gl_2", GL(2), 4, 1, 3, 4},
	}
	for _, tc := range cases {
		c := table(t, tc.basis)
		if d := len(Derivations(c)); d != tc.der {
			t.Errorf("%s: dim Der = %d, want %d", tc.name, d, tc.der)
		}
		if z := CenterDim(c); z != tc.center {
			t.Errorf("%s: dim center = %d, want %d", tc.name, z, tc.center)
		}
		if d := DerivedDim(c); d != tc.derived {
			t.Errorf("%s: dim derived = %d, want %d", tc.name, d, tc.derived)
		}
		// the inner derivations ad x form a space of dimension dim L - dim Z(L)
		var rows [][]*big.Rat
		for i := range tc.size {
			rows = append(rows, flatten(Ad(c, i)))
		}
		if _, piv := rref(rows); len(piv) != tc.size-tc.center {
			t.Errorf("%s: dim inner = %d, want %d", tc.name, len(piv), tc.size-tc.center)
		}
	}
}

func TestHeisenbergBracket(t *testing.T) {
	c := table(t, Heisenberg())
	if !equal(c[0][1], vec(0, 0, 1)) { // [x, y] = z
		t.Errorf("[x, y] = %v", c[0][1])
	}
}

func TestNotClosed(t *testing.T) {
	// E_12 and E_21 alone do not span a Lie algebra: their bracket E_11 - E_22 is outside the span.
	if _, err := StructureConstants([]Mat{Unit(2, 0, 1), Unit(2, 1, 0)}); err != ErrNotInSpan {
		t.Errorf("err = %v, want ErrNotInSpan", err)
	}
}
