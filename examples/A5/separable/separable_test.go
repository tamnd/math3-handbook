package separable

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/poly"
	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
)

func pow(f poly.Poly, k int) poly.Poly {
	r := poly.New(1)
	for range k {
		r = poly.Mul(r, f)
	}
	return r
}

func TestDerivative(t *testing.T) {
	f := poly.New(2, -3, 0, 1) // x^3 - 3x + 2
	if got := Derivative(f); !poly.Equal(got, poly.New(-3, 0, 3)) {
		t.Errorf("(x^3 - 3x + 2)' = %v", got)
	}
	// x^3 - 3x + 2 = (x - 1)^2 (x + 2): the gcd with f' is x - 1
	if g := poly.GCD(f, Derivative(f)); !poly.Equal(g, poly.New(-1, 1)) {
		t.Errorf("gcd(f, f') = %v, want x - 1", g)
	}
	// over F_5 the derivative of x^5 + x + 1 is 1
	h := fpoly.New(5, 1, 1, 0, 0, 0, 1)
	if d := DerivativeFp(h); !d.Equal(fpoly.New(5, 1)) {
		t.Errorf("(x^5 + x + 1)' = %v over F_5", d)
	}
	if d := DerivativeFp(fpoly.New(3, 1, 0, 0, 1, 0, 0, 2)); !d.IsZero() {
		t.Errorf("(2x^6 + x^3 + 1)' = %v over F_3, want 0", d)
	}
}

func TestSquareFree(t *testing.T) {
	// x^4 - 2x^3 + 2x - 1 = (x - 1)^3 (x + 1)
	f := poly.New(-1, 2, 0, -2, 1)
	a := SquareFree(f)
	if len(a) != 3 || !poly.Equal(a[0], poly.New(1, 1)) || a[1].Degree() != 0 ||
		!poly.Equal(a[2], poly.New(-1, 1)) {
		t.Fatalf("SquareFree(%v) = %v", f, a)
	}
	if Separable(f) {
		t.Errorf("%v is separable", f)
	}
	// (x - 1)^3 (x + 1)^2 and its gcd with f' of degree 3
	g := poly.Mul(pow(poly.New(-1, 1), 3), pow(poly.New(1, 1), 2))
	if !poly.Equal(g, poly.New(-1, 1, 2, -2, -1, 1)) {
		t.Errorf("(x - 1)^3 (x + 1)^2 = %v", g)
	}
	if d := poly.GCD(g, Derivative(g)); !poly.Equal(d, poly.New(1, -1, -1, 1)) {
		t.Errorf("gcd = %v, want x^3 - x^2 - x + 1", d)
	}
	if r := poly.Remainders(g, Derivative(g)); len(r) != 4 || r[2] != 3 || r[3] >= 0 {
		t.Errorf("remainder degrees %v, want 5 4 3 and then 0", r)
	}
	if r := poly.Remainders(poly.New(-2, 0, 0, 1), poly.New(0, 0, 3)); len(r) != 4 || r[2] != 0 {
		t.Errorf("remainder degrees for x^3 - 2: %v", r)
	}
	// a random product: 3 (x^2 + 1) (x - 2)^2 (x^2 - 3)^4
	h := poly.Mul(poly.New(3), poly.Mul(poly.New(1, 0, 1), poly.Mul(pow(poly.New(-2, 1), 2), pow(poly.New(-3, 0, 1), 4))))
	a = SquareFree(h)
	want := []poly.Poly{poly.New(1, 0, 1), poly.New(-2, 1), poly.New(1), poly.New(-3, 0, 1)}
	if len(a) != len(want) {
		t.Fatalf("SquareFree = %v", a)
	}
	for i := range want {
		if !poly.Equal(a[i], want[i]) {
			t.Errorf("a[%d] = %v, want %v", i, a[i], want[i])
		}
	}
	if !Separable(poly.New(-2, 0, 0, 1)) {
		t.Errorf("x^3 - 2 is not separable")
	}
}

func TestSquareFreeFp(t *testing.T) {
	// x^3 + x + 1 over F_3 has f' = 1, so it is separable; it is (x - 1)(x^2 + x + 2)
	f := fpoly.New(3, 1, 1, 0, 1)
	if !SeparableFp(f) {
		t.Errorf("%v is not separable over F_3", f)
	}
	if !fpoly.New(3, -1, 1).Mul(fpoly.New(3, 2, 1, 1)).Equal(f) {
		t.Errorf("x^3 + x + 1 != (x - 1)(x^2 + x + 2) over F_3")
	}
	// (x + 1) (x + 2)^2 (x^2 + 1)^3 x^4 (x^2 + x + 2)^6 over F_3, with a factor
	// of multiplicity p + 1 = 4 and one of multiplicity 2p = 6
	pw := func(g fpoly.Poly, k int) fpoly.Poly {
		r := fpoly.New(g.P, 1)
		for range k {
			r = r.Mul(g)
		}
		return r
	}
	x := fpoly.X(3)
	g := fpoly.New(3, 1, 1).Mul(pw(fpoly.New(3, 2, 1), 2)).Mul(pw(fpoly.New(3, 1, 0, 1), 3)).Mul(pw(x, 4)).Mul(pw(fpoly.New(3, 2, 1, 1), 6))
	got := SquareFreeFp(g.Scale(2))
	want := map[int]fpoly.Poly{1: fpoly.New(3, 1, 1), 2: fpoly.New(3, 2, 1), 3: fpoly.New(3, 1, 0, 1), 4: x, 6: fpoly.New(3, 2, 1, 1)}
	if len(got) != len(want) {
		t.Fatalf("SquareFreeFp = %v", got)
	}
	for k, w := range want {
		if !got[k].Equal(w) {
			t.Errorf("multiplicity %d: %v, want %v", k, got[k], w)
		}
	}
	// x^5 - 2 over F_5 is (x - 2)^5, with derivative 0
	h := fpoly.New(5, -2, 0, 0, 0, 0, 1)
	if !DerivativeFp(h).IsZero() || SeparableFp(h) {
		t.Errorf("x^5 - 2 over F_5")
	}
	if r := SquareFreeFp(h); len(r) != 1 || !r[5].Equal(fpoly.New(5, -2, 1)) {
		t.Errorf("SquareFreeFp(x^5 - 2) = %v", r)
	}
	// x^p - x - 1 is separable over F_p, since its derivative is -1
	for _, p := range []int{2, 3, 5, 7} {
		c := make([]int, p+1)
		c[0], c[1], c[p] = -1, -1, 1
		if !SeparableFp(fpoly.New(p, c...)) {
			t.Errorf("x^%d - x - 1 is not separable", p)
		}
	}
}

func TestPrimitive(t *testing.T) {
	// sqrt 2 and sqrt 3: c = 1, gamma = sqrt 2 + sqrt 3 with x^4 - 10x^2 + 1
	c, m, err := PrimitiveSearch(poly.New(-2, 0, 1), poly.New(-3, 0, 1), 10)
	if err != nil || c != 1 || !poly.Equal(m, poly.New(1, 0, -10, 0, 1)) {
		t.Errorf("sqrt 2, sqrt 3: c = %d, m = %v, %v", c, m, err)
	}
	// c = 0 gives sqrt 2, of degree 2
	if m0, n, _ := SumMinPoly(poly.New(-2, 0, 1), poly.New(-3, 0, 1), 0); m0.Degree() != 2 || n != 4 {
		t.Errorf("c = 0: %v in degree %d", m0, n)
	}
	// cbrt 2 and omega: c = 1, gamma = cbrt 2 + omega of degree 6
	c, m, err = PrimitiveSearch(poly.New(-2, 0, 0, 1), poly.New(1, 1, 1), 10)
	if err != nil || c != 1 || !poly.Equal(m, poly.New(9, 9, 0, 3, 6, 3, 1)) {
		t.Errorf("cbrt 2, omega: c = %d, m = %v, %v", c, m, err)
	}
	// i and fourth root of 2: c = 1, degree 8
	c, m, err = PrimitiveSearch(poly.New(-2, 0, 0, 0, 1), poly.New(1, 0, 1), 10)
	if err != nil || c != 1 || m.Degree() != 8 {
		t.Errorf("fourth root of 2, i: c = %d, m = %v, %v", c, m, err)
	}
	t.Logf("minimal polynomial of 2^(1/4) + i: %v", m)
}

func TestExerciseSquareFree(t *testing.T) {
	// x^6 - 3x^5 + 6x^3 - 3x^2 - 3x + 2 = (x - 2)(x + 1)^2 (x - 1)^3
	a := SquareFree(poly.New(2, -3, -3, 6, 0, -3, 1))
	want := []poly.Poly{poly.New(-2, 1), poly.New(1, 1), poly.New(-1, 1)}
	if len(a) != 3 {
		t.Fatalf("SquareFree = %v", a)
	}
	for i := range want {
		if !poly.Equal(a[i], want[i]) {
			t.Errorf("a[%d] = %v, want %v", i, a[i], want[i])
		}
	}
	// x^9 + x^6 + 2x^3 + 2 = (x + 1)^6 (x + 2)^3 over F_3
	r := SquareFreeFp(fpoly.New(3, 2, 0, 0, 2, 0, 0, 1, 0, 0, 1))
	if len(r) != 2 || !r[3].Equal(fpoly.New(3, 2, 1)) || !r[6].Equal(fpoly.New(3, 1, 1)) {
		t.Errorf("SquareFreeFp = %v", r)
	}
}
