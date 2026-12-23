package cayley

import (
	"math"
	"slices"
	"testing"
)

func check(t *testing.T, name string, got, want []int) {
	t.Helper()
	if !slices.Equal(got, want) {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

// TestIntegers has ex:wmet-two-three, exr:wmet-two-five and the check questions of Sections 1.1 and 1.2.
func TestIntegers(t *testing.T) {
	d := Ball(0, []Int{2, -2, 3, -3}, AddInt, 20)
	for n := Int(-60); n <= 60; n++ {
		m := max(n, -n)
		want := int((m + 2) / 3)
		if m == 1 {
			want = 2
		}
		if d[n] != want {
			t.Errorf("|%d| = %d, want %d", n, d[n], want)
		}
	}
	_, b := Counts(d, 20)
	for n := 2; n <= 20; n++ {
		if b[n] != 6*n+1 {
			t.Errorf("b(%d) = %d", n, b[n])
		}
	}
	d = Ball(0, []Int{2, -2, 5, -5}, AddInt, 2)
	_, b = Counts(d, 2)
	check(t, "2 and 5", b, []int{1, 5, 13})
	t.Log("ball of radius 2 for 2 and 5:", d)
	if d := Ball(0, []Int{1, -1, 5, -5}, AddInt, 6); d[13] != 5 {
		t.Error("13 with the steps 1 and 5:", d[13])
	}
}

func TestBalls(t *testing.T) {
	_, b := Counts(Ball(Plane{}, PlaneGens, AddPlane, 12), 12)
	for n, x := range b {
		if x != 2*n*n+2*n+1 {
			t.Errorf("Z^2: b(%d) = %d", n, x)
		}
	}
	_, b = Counts(Ball("", FreeGens, MulFree, 7), 7)
	for n, x := range b {
		if p := int(math.Pow(3, float64(n))); x != 2*p-1 {
			t.Errorf("F_2: b(%d) = %d", n, x)
		}
	}
	s, b := Counts(Ball(Heis{}, HeisGens, MulHeis, 9), 9)
	check(t, "H", b[:7], []int{1, 5, 17, 53, 135, 299, 593})
	// exr:wmet-heisenberg-spheres, for x, y and for x, y, z
	check(t, "spheres of H", s, []int{1, 4, 12, 36, 82, 164, 294, 476, 724, 1052})
	s, b = Counts(Ball(Heis{}, HeisGensZ, MulHeis, 9), 9)
	check(t, "spheres of H with z", s, []int{1, 6, 22, 54, 106, 190, 318, 502, 754, 1086})
	t.Log("H, x, y and z: balls", b)
	s, b = Counts(Ball(Lamp{}, LampGens, MulLamp, 12), 12)
	check(t, "L", b[:7], []int{1, 4, 10, 22, 44, 84, 155})
	check(t, "spheres of L", s[:9], []int{1, 3, 6, 12, 22, 40, 71, 123, 212})
	t.Log("L: balls", b)
	s, b = Counts(Ball(BS{}, BSGens, MulBS, 10), 10)
	check(t, "BS(1,2)", b[:7], []int{1, 5, 17, 43, 93, 191, 375})
	t.Log("BS(1,2): spheres", s, "balls", b)
}

// TestCentre has prop:wmet-heisenberg-centre: 2 sqrt k <= |z^k| <= 4 sqrt k + 4.
func TestCentre(t *testing.T) {
	d := Ball(Heis{}, HeisGens, MulHeis, 14)
	var row []int
	for k := 1; k <= 12; k++ {
		n, ok := d[Heis{0, 0, k}]
		row = append(row, n)
		if r := math.Sqrt(float64(k)); !ok || float64(n) < 2*r || float64(n) > 4*r+4 {
			t.Errorf("|z^%d| = %d", k, n)
		}
	}
	check(t, "|z^k|", row, []int{4, 6, 8, 8, 10, 10, 12, 12, 12, 14, 14, 14})
	for n := range 12 {
		x, y, X, Y := Heis{1, 0, 0}, Heis{0, 1, 0}, Heis{-1, 0, 0}, Heis{0, -1, 0}
		g := MulHeis(MulHeis(PowHeis(x, n), PowHeis(y, n)), MulHeis(PowHeis(X, n), PowHeis(Y, n)))
		if g != (Heis{0, 0, n * n}) {
			t.Errorf("[x^%d, y^%d] = %v", n, n, g)
		}
	}
}

func TestBS(t *testing.T) {
	d := Ball(BS{}, BSGens, MulBS, 12)
	var row []int
	for k := 1; k <= 32; k++ {
		if n, ok := d[BS{0, k, 0}]; ok {
			row = append(row, n)
		} else {
			row = append(row, -1)
		}
	}
	t.Log("|a^k| for k = 1, 2, ...:", row)
	if d[BS{0, 16, 0}] > 9 {
		t.Error("|a^16| =", d[BS{0, 16, 0}])
	}
	g := BS{}
	for _, s := range []int{2, 2, 0, 3, 3, 1, 1} { // t t a t^-1 t^-1 a^-1 a^-1
		g = MulBS(g, BSGens[s])
	}
	if g != (BS{0, 2, 0}) {
		t.Error("t^2 a t^-2 a^-2 =", g)
	}
}

func TestLamplighter(t *testing.T) {
	if n := Lit(1, -2, 3).Length(); n != 11 {
		t.Error("lamps -2 and 3, man at 1:", n)
	}
	d := Ball(Lamp{}, LampGens, MulLamp, 11)
	if d[Lit(1, -2, 3)] != 11 {
		t.Error("the search gives", d[Lit(1, -2, 3)])
	}
	for g, n := range d {
		if g.Length() != n {
			t.Errorf("%v: formula %d, search %d", g, g.Length(), n)
		}
	}
}
