package nullstellensatz

import (
	"math/big"
	"testing"
)

// The numbers of A7, Chapter 6.

var (
	one = New(Term{1, Mono{}})
	x   = New(Term{1, Mono{1}})
	y   = New(Term{1, Mono{0, 1}})
)

// scale returns the constant c as a polynomial.
func scale(c int64) Poly { return New(Term{c, Mono{}}) }

// power returns p^e.
func power(p Poly, e int) Poly {
	r := one
	for ; e > 0; e-- {
		r = r.Times(p)
	}
	return r
}

// checkIdentity fails when h is not a f + b g, or when a or b has degree more than N.
func checkIdentity(t *testing.T, h, f, g, a, b Poly, N int) {
	t.Helper()
	if !a.Times(f).Plus(b.Times(g)).Equal(h) || a.Degree() > N || b.Degree() > N {
		t.Errorf("%v is not (%v)(%v) + (%v)(%v) in degree %d", h, a, f, b, g, N)
	}
}

func TestFirstCertificate(t *testing.T) {
	// eq:nlst-first-certificate: 1 = (-1)(xy - 1) + y x, found with N = 1 and not with N = 0.
	f := New(Term{1, Mono{1, 1}}, Term{-1, Mono{}})
	if _, _, ok := Certificate(f, x, 0); ok {
		t.Errorf("a certificate with constants should not exist")
	}
	a, b, ok := Certificate(f, x, 1)
	if !ok || !a.Equal(scale(-1)) || !b.Equal(y) {
		t.Errorf("got a = %v, b = %v, %v; want -1, y, true", a, b, ok)
	}
}

func TestCircles(t *testing.T) {
	// chk:nlst-opening: x^2 + y^2 - 1 and x^2 + y^2 - 4 have a certificate with constants.
	f := New(Term{1, Mono{2}}, Term{1, Mono{0, 2}}, Term{-1, Mono{}})
	g := New(Term{1, Mono{2}}, Term{1, Mono{0, 2}}, Term{-4, Mono{}})
	a, b, ok := Certificate(f, g, 0)
	if !ok || a.Lead(1, 0).Cmp(big.NewRat(1, 3)) != 0 || b.Lead(1, 0).Cmp(big.NewRat(-1, 3)) != 0 {
		t.Errorf("got a = %v, b = %v, %v; want 1/3, -1/3, true", a, b, ok)
	}
	// The circle x^2 + y^2 = 1 and the line x = 2 meet in the point (2, i√3) of C^2: no certificate.
	line := New(Term{1, Mono{1}}, Term{-2, Mono{}})
	for N := 0; N <= 4; N++ {
		if _, _, ok := Certificate(f, line, N); ok {
			t.Errorf("a certificate with N = %d should not exist", N)
		}
	}
}

func TestDegreeExample(t *testing.T) {
	// ex:nlst-degree: for x^d and 1 - x y^(d-1) the least N is d(d-1), and the certificate of the text is correct.
	for d := 2; d <= 3; d++ {
		f1 := New(Term{1, Mono{d}})
		f2 := New(Term{1, Mono{}}, Term{-1, Mono{1, d - 1}})
		for N := 0; N < d*(d-1); N++ {
			if _, _, ok := Certificate(f1, f2, N); ok {
				t.Errorf("d = %d: a certificate with N = %d should not exist", d, N)
			}
		}
		N := d * (d - 1)
		a, b, ok := Certificate(f1, f2, N)
		if !ok {
			t.Fatalf("d = %d: no certificate with N = %d", d, N)
		}
		checkIdentity(t, one, f1, f2, a, b, N)
		sum := New()
		for i := 0; i < d; i++ {
			sum = sum.Plus(New(Term{1, Mono{i, i * (d - 1)}}))
		}
		checkIdentity(t, one, f1, f2, New(Term{1, Mono{0, N}}), sum, N)
	}
}

func TestUnknowns(t *testing.T) {
	// chk:nlst-effective: 28 monomials of degree at most 6 in two variables, so 56 unknowns for two polynomials.
	if n := len(Monomials(2, 6)); 2*n != 56 {
		t.Errorf("got %d monomials, want 28", n)
	}
}

func TestCompute(t *testing.T) {
	// exr:nlst-compute: y^2 = 1 (x^2 + y^2 - 1) + (-x - 1)(x - 1) with N = 1, and y is not found.
	f := New(Term{1, Mono{2}}, Term{1, Mono{0, 2}}, Term{-1, Mono{}})
	g := New(Term{1, Mono{1}}, Term{-1, Mono{}})
	h := y.Times(y)
	if _, _, ok := Combination(h, f, g, 0); ok {
		t.Errorf("y^2 should need N = 1")
	}
	a, b, ok := Combination(h, f, g, 1)
	if !ok || !a.Equal(one) || !b.Equal(New(Term{-1, Mono{1}}, Term{-1, Mono{}})) {
		t.Errorf("got a = %v, b = %v, %v; want 1, -x - 1, true", a, b, ok)
	}
	for N := 0; N <= 4; N++ {
		if _, _, ok := Combination(y, f, g, N); ok {
			t.Errorf("y should not lie in (f, g), but N = %d gives an answer", N)
		}
	}
}

func TestRabinowitschIdentities(t *testing.T) {
	// chk:nlst-strong and exr:nlst-strong, with t as the third variable.
	u := New(Term{1, Mono{0, 0, 1}})
	check := func(f, square Poly) { // square = f^2, and 1 = t^2 f^2 + (1 + tf)(1 - tf)
		tf := u.Times(f)
		minus := one.Plus(scale(-1).Times(tf))
		sum := u.Times(u).Times(square).Plus(one.Plus(tf).Times(minus))
		if !sum.Equal(one) {
			t.Errorf("the identity for f = %v gives %v", f, sum)
		}
	}
	check(x, New(Term{1, Mono{2}}))
	check(x.Plus(y), New(Term{1, Mono{2}}, Term{1, Mono{0, 2}}, Term{2, Mono{1, 1}}))
}

func TestNormalize(t *testing.T) {
	// alg:nlst-normalize: xy - 1 becomes y^2 + xy - 1 with c_1 = 1.
	c, g := Normalize(New(Term{1, Mono{1, 1}}, Term{-1, Mono{}}), 2)
	if c[0] != 1 || !g.Equal(New(Term{1, Mono{0, 2}}, Term{1, Mono{1, 1}}, Term{-1, Mono{}})) {
		t.Errorf("xy - 1: got c = %v, g = %v", c, g)
	}
	// chk:nlst-normalization: x^2 y + x y^2 + 1 becomes 2y^3 + 3xy^2 + x^2 y + 1.
	c, g = Normalize(New(Term{1, Mono{2, 1}}, Term{1, Mono{1, 2}}, Term{1, Mono{}}), 2)
	want := New(Term{2, Mono{0, 3}}, Term{3, Mono{1, 2}}, Term{1, Mono{2, 1}}, Term{1, Mono{}})
	if c[0] != 1 || !g.Equal(want) {
		t.Errorf("x^2 y + x y^2 + 1: got c = %v, g = %v", c, g)
	}
	// exr:nlst-normalization: xyz - 1 becomes z^3 + (x + y) z^2 + xyz - 1.
	c, g = Normalize(New(Term{1, Mono{1, 1, 1}}, Term{-1, Mono{}}), 3)
	want = New(Term{1, Mono{0, 0, 3}}, Term{1, Mono{1, 0, 2}}, Term{1, Mono{0, 1, 2}}, Term{1, Mono{1, 1, 1}},
		Term{-1, Mono{}})
	if c[0] != 1 || c[1] != 1 || !g.Equal(want) {
		t.Errorf("xyz - 1: got c = %v, g = %v", c, g)
	}
	// x y (x - y)(x - 2y) vanishes at c = 0, 1, 2, so the third nonzero value 3 is needed.
	f := x.Times(y).Times(x.Plus(New(Term{-1, Mono{0, 1}}))).Times(x.Plus(New(Term{-2, Mono{0, 1}})))
	if c, _ := Normalize(f, 2); c[0] != 3 {
		t.Errorf("xy(x - y)(x - 2y): got c = %v, want 3", c)
	}
}

func TestResidue(t *testing.T) {
	cases := []struct {
		g     []int
		p     int
		size  int
		field bool
	}{
		{[]int{1, 1, 1}, 2, 4, true},         // fig:nlst-z-residue
		{[]int{1, 0, 1}, 2, 4, false},        // x^2 + 1 = (x + 1)^2
		{[]int{1, 0, 1}, 3, 9, true},         // chk:nlst-jacobson
		{[]int{1, 0, 1}, 5, 25, false},       // x^2 + 1 = (x - 2)(x - 3)
		{[]int{1, 0, 1}, 7, 49, true},        // a hollow point of fig:nlst-jacobson
		{[]int{1, 1, 0, 1}, 2, 8, true},      // chk:nlst-jacobson
		{[]int{1, 0, 1, 0, 1}, 2, 16, false}, // (x^2 + x + 1)^2, which has no root
	}
	for _, c := range cases {
		if size, field := Residue(c.g, c.p); size != c.size || field != c.field {
			t.Errorf("g = %v, p = %d: got %d, %v; want %d, %v", c.g, c.p, size, field, c.size, c.field)
		}
	}
}

func TestDegreeThree(t *testing.T) {
	// exr:nlst-degree-three: on the curve (t^(d^2-1), t^(d-1), 1/t) f_2 and f_3 vanish and f_1 is t^(d^3-d).
	for d := 2; d <= 6; d++ {
		a, b, c := d*d-1, d-1, -1
		if a+(d-1)*c != d*b || b+(d-1)*c != 0 || d*a != d*d*d-d {
			t.Errorf("d = %d: the exponents do not fit", d)
		}
	}
}
