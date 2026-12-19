package algebras

import "testing"

func eq(x, y []int64) bool {
	for i := range x {
		if x[i] != y[i] {
			return false
		}
	}
	return true
}

func neg(x []int64) []int64 {
	y := make([]int64, len(x))
	for i, a := range x {
		y[i] = -a
	}
	return y
}

func add(x, y []int64) []int64 {
	z := make([]int64, len(x))
	for i := range x {
		z[i] = x[i] + y[i]
	}
	return z
}

// The examples of Section 8.6: e_2 e_1 = -e_1 e_2, and the signs of BladeMul.
func TestBladeMul(t *testing.T) {
	q := []int64{-1, -1}
	if c, u := BladeMul(q, 2, 1); c != -1 || u != 3 {
		t.Errorf("e_2 e_1 = %d e_%b, want -e_12", c, u)
	}
	if c, u := BladeMul(q, 3, 3); c != -1 || u != 0 {
		t.Errorf("e_12 e_12 = %d e_%b, want -1", c, u)
	}
	r := []int64{2, 3, 5}
	if c, u := BladeMul(r, 0b110, 0b011); c != -3 || u != 0b101 {
		t.Errorf("e_23 e_12 = %d e_%b, want -3 e_13", c, u)
	}
}

// Cl(R, -x^2) is C and Cl(R^2, -x^2 - y^2) is the quaternions, with
// i = e_1, j = e_2 and k = e_1 e_2 (prop:talg-clifford-quaternions).
func TestQuaternions(t *testing.T) {
	q := []int64{-1, -1}
	one, i, j, k := Blade(q, 1, 0), Blade(q, 1, 1), Blade(q, 1, 2), Blade(q, 1, 3)
	for _, x := range [][]int64{i, j, k} {
		if !eq(Mul(q, x, x), neg(one)) {
			t.Errorf("square %v is not -1", x)
		}
	}
	if !eq(Mul(q, i, j), k) || !eq(Mul(q, j, k), i) || !eq(Mul(q, k, i), j) {
		t.Error("ij = k, jk = i, ki = j fails")
	}
	if !eq(Mul(q, j, i), neg(k)) {
		t.Error("ji = -k fails")
	}
	c := []int64{-1}
	if !eq(Mul(c, Blade(c, 1, 1), Blade(c, 1, 1)), Blade(c, -1, 0)) {
		t.Error("in Cl(R, -x^2), e_1^2 = -1 fails")
	}
}

// Cl(R^3, -x^2 - y^2 - z^2) is H x H (exr:talg-compute): w = e_1 e_2 e_3 is
// central with w^2 = 1, and i = e_2 e_3, j = e_3 e_1, k = e_1 e_2 obey the
// rules of the quaternions. The eight elements 1, i, j, k, w, wi, wj, wk are
// the eight blades up to sign.
func TestCliffordThree(t *testing.T) {
	q := []int64{-1, -1, -1}
	one := Blade(q, 1, 0)
	w := Blade(q, 1, 7)
	if !eq(Mul(q, w, w), one) {
		t.Error("w^2 = 1 fails")
	}
	for s := uint(0); s < 8; s++ {
		e := Blade(q, 1, s)
		if !eq(Mul(q, w, e), Mul(q, e, w)) {
			t.Errorf("w does not commute with e_%b", s)
		}
	}
	i, j := Blade(q, 1, 6), Mul(q, Blade(q, 1, 4), Blade(q, 1, 1))
	k := Mul(q, i, j)
	if !eq(k, Blade(q, 1, 3)) {
		t.Errorf("ij = %v, want e_12", k)
	}
	for _, x := range [][]int64{i, j, k} {
		if !eq(Mul(q, x, x), neg(one)) {
			t.Errorf("square of %v is not -1", x)
		}
	}
	if !eq(Mul(q, Mul(q, i, j), k), neg(one)) {
		t.Error("ijk = -1 fails")
	}
	seen := map[int]bool{}
	for _, x := range [][]int64{one, i, j, k, w, Mul(q, w, i), Mul(q, w, j), Mul(q, w, k)} {
		for s, a := range x {
			if a != 0 {
				if a*a != 1 || seen[s] {
					t.Errorf("%v is not a new blade up to sign", x)
				}
				seen[s] = true
			}
		}
	}
	if len(seen) != 8 {
		t.Errorf("%d blades found, want 8", len(seen))
	}
	p := add(one, w) // 2 times the idempotent (1 + w)/2
	if !eq(Mul(q, p, p), add(p, p)) {
		t.Error("(1 + w)^2 = 2(1 + w) fails")
	}
}

// The examples of Section 8.5 and of the exercises.
func TestFitting(t *testing.T) {
	cases := []struct {
		a    [][]int64
		want []int64
	}{
		{[][]int64{{4}}, []int64{4, 1}},                     // Z/4
		{[][]int64{{2, 0}, {0, 2}}, []int64{4, 2, 1}},       // Z/2 + Z/2
		{[][]int64{{4, 0}, {0, 6}}, []int64{24, 2, 1}},      // Z/4 + Z/6
		{[][]int64{{2, 0}, {0, 12}}, []int64{24, 2, 1}},     // Z/2 + Z/12
		{[][]int64{{24}}, []int64{24, 1}},                   // Z/24
		{[][]int64{{2, 0, 6}, {0, 4, 2}}, []int64{4, 2, 1}}, // fig:talg-fitting
		{[][]int64{{2}, {0}}, []int64{0, 2, 1}},             // Z/2 + Z
		{[][]int64{{2, 1}, {0, 3}}, []int64{6, 1, 1}},       // Z/6
		{[][]int64{{6, 0, 0}, {0, 10, 0}, {0, 0, 15}}, []int64{900, 30, 1, 1}},
	}
	for _, c := range cases {
		got := Fitting(c.a)
		if len(got) != len(c.want) || !eq(got, c.want) {
			t.Errorf("Fitting(%v) = %v, want %v", c.a, got, c.want)
		}
	}
}

// Fitt_0 of a square presentation is the determinant, and Det agrees with
// the formula of A1 on a 3 by 3 case.
func TestDet(t *testing.T) {
	a := [][]int64{{2, 0, 1}, {1, 3, 2}, {1, 1, 1}}
	if d := Det(a); d != 2*(3-2)-0+1*(1-3) {
		t.Errorf("Det = %d", d)
	}
}
