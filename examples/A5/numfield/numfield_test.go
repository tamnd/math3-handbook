package numfield

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/poly"
)

func must(a *Algebra, err error) *Algebra {
	if err != nil {
		panic(err)
	}
	return a
}

func rat(p, q int64) *big.Rat { return big.NewRat(p, q) }

// Q(cbrt 2) with the basis 1, a, a^2.
func cbrt2() *Algebra { return must(Simple("a", poly.New(-2, 0, 0, 1))) }

// Q(sqrt 2, sqrt 3) with the basis 1, r, s, r s.
func sqrt23() *Algebra {
	return must(New([]string{"r", "s"}, poly.New(-2, 0, 1), poly.New(-3, 0, 1)))
}

func TestCubeRootOfTwo(t *testing.T) {
	k := cbrt2()
	a := k.Gen(0)
	if !k.Equal(k.Pow(a, 3), k.Rat(2, 1)) {
		t.Fatal("a^3 != 2")
	}
	one := k.Rat(1, 1)
	u := k.Add(one, a)
	if n := k.Norm(u); n.Cmp(rat(3, 1)) != 0 {
		t.Fatalf("N(1 + a) = %v, want 3", n)
	}
	if tr := k.Trace(a); tr.Sign() != 0 {
		t.Fatalf("Tr(a) = %v, want 0", tr)
	}
	if tr := k.Trace(k.Pow(a, 3)); tr.Cmp(rat(6, 1)) != 0 {
		t.Fatalf("Tr(2) = %v, want 6", tr)
	}
	// 1/(1 + a + a^2) = a - 1, by both methods
	w := k.Add(u, k.Mul(a, a))
	want := k.Sub(a, one)
	for name, inv := range map[string]func(Elem) (Elem, error){"InvEuclid": k.InvEuclid, "Inv": k.Inv} {
		got, err := inv(w)
		if err != nil || !k.Equal(got, want) {
			t.Fatalf("%s(1 + a + a^2) = %s, %v", name, k.String(got), err)
		}
	}
	// the norm form a^3 + 2 b^3 + 4 c^3 - 6 a b c
	for _, c := range [][3]int64{{1, 1, 0}, {2, -1, 3}, {0, 0, 1}, {5, 2, -7}} {
		e := k.Add(k.Add(k.Rat(c[0], 1), k.Scale(rat(c[1], 1), a)), k.Scale(rat(c[2], 1), k.Mul(a, a)))
		want := c[0]*c[0]*c[0] + 2*c[1]*c[1]*c[1] + 4*c[2]*c[2]*c[2] - 6*c[0]*c[1]*c[2]
		if n := k.Norm(e); n.Cmp(rat(want, 1)) != 0 {
			t.Fatalf("N%v = %v, want %d", c, n, want)
		}
	}
	if s := k.String(w); s != "1 + a + a^2" {
		t.Fatalf("String = %q", s)
	}
}

func TestSqrt2Sqrt3(t *testing.T) {
	k := sqrt23()
	r, s := k.Gen(0), k.Gen(1)
	th := k.Add(r, s)
	if p := k.MinPoly(th); !poly.Equal(p, poly.New(1, 0, -10, 0, 1)) {
		t.Fatalf("minpoly(r + s) = %v", p)
	}
	// r = (th^3 - 9 th)/2 and s = (11 th - th^3)/2
	th3 := k.Pow(th, 3)
	if !k.Equal(k.Scale(rat(1, 2), k.Sub(th3, k.Scale(rat(9, 1), th))), r) {
		t.Fatal("sqrt 2 from sqrt 2 + sqrt 3")
	}
	if !k.Equal(k.Scale(rat(1, 2), k.Sub(k.Scale(rat(11, 1), th), th3)), s) {
		t.Fatal("sqrt 3 from sqrt 2 + sqrt 3")
	}
	// 1/(1 + r + s) = (2 + r - r s)/4
	u := k.Add(k.Rat(1, 1), th)
	inv, err := k.Inv(u)
	want := k.Scale(rat(1, 4), k.Sub(k.Add(k.Rat(2, 1), r), k.Mul(r, s)))
	if err != nil || !k.Equal(inv, want) {
		t.Fatalf("1/(1 + r + s) = %s", k.String(inv))
	}
	if n := k.Norm(u); n.Cmp(rat(-8, 1)) != 0 {
		t.Fatalf("N(1 + r + s) = %v, want -8", n)
	}
	// the minimal polynomials of the elements of the five intermediate fields
	cases := map[string]struct {
		e Elem
		p poly.Poly
	}{
		"r":   {r, poly.New(-2, 0, 1)},
		"s":   {s, poly.New(-3, 0, 1)},
		"r s": {k.Mul(r, s), poly.New(-6, 0, 1)},
		"3":   {k.Rat(3, 1), poly.New(-3, 1)},
	}
	for name, c := range cases {
		if p := k.MinPoly(c.e); !poly.Equal(p, c.p) {
			t.Fatalf("minpoly(%s) = %v", name, p)
		}
	}
	if tr := k.Trace(th); tr.Sign() != 0 {
		t.Fatalf("Tr(r + s) = %v", tr)
	}
	if n := k.Norm(th); n.Cmp(rat(1, 1)) != 0 {
		t.Fatalf("N(r + s) = %v, want 1", n)
	}
}

func TestSqrt2PlusCbrt3(t *testing.T) {
	k := must(New([]string{"r", "c"}, poly.New(-2, 0, 1), poly.New(-3, 0, 0, 1)))
	th := k.Add(k.Gen(0), k.Gen(1))
	want := poly.New(1, -36, 12, -6, -6, 0, 1)
	if p := k.MinPoly(th); !poly.Equal(p, want) {
		t.Fatalf("minpoly(sqrt 2 + cbrt 3) = %v, want %v", p, want)
	}
}

func TestOmega(t *testing.T) {
	// Q(cbrt 2, omega) as Q[a, w]/(a^3 - 2, w^2 + w + 1), of degree 6.
	k := must(New([]string{"a", "w"}, poly.New(-2, 0, 0, 1), poly.New(1, 1, 1)))
	a, w := k.Gen(0), k.Gen(1)
	if k.Dim() != 6 {
		t.Fatal("dimension")
	}
	for _, x := range []Elem{a, k.Mul(w, a), k.Mul(k.Mul(w, w), a)} {
		if p := k.MinPoly(x); !poly.Equal(p, poly.New(-2, 0, 0, 1)) {
			t.Fatalf("minpoly = %v", p)
		}
	}
	// a + w generates: its minimal polynomial has degree 6
	if p := k.MinPoly(k.Add(a, w)); p.Degree() != 6 {
		t.Fatalf("minpoly(a + w) = %v", p)
	}
	if p := k.MinPoly(w); !poly.Equal(p, poly.New(1, 1, 1)) {
		t.Fatalf("minpoly(w) = %v", p)
	}
}

func TestNormMultiplicative(t *testing.T) {
	k := sqrt23()
	r, s := k.Gen(0), k.Gen(1)
	u := k.Add(k.Rat(3, 1), k.Sub(r, k.Scale(rat(2, 1), s)))
	v := k.Add(k.Mul(r, s), k.Rat(-1, 2))
	nu, nv, nuv := k.Norm(u), k.Norm(v), k.Norm(k.Mul(u, v))
	if new(big.Rat).Mul(nu, nv).Cmp(nuv) != 0 {
		t.Fatalf("N(u v) = %v, N(u) N(v) = %v", nuv, new(big.Rat).Mul(nu, nv))
	}
	tu, tv, tuv := k.Trace(u), k.Trace(v), k.Trace(k.Add(u, v))
	if new(big.Rat).Add(tu, tv).Cmp(tuv) != 0 {
		t.Fatal("the trace is not additive")
	}
}

func TestQuadraticNorm(t *testing.T) {
	// In Q(sqrt d) the norm of a + b sqrt d is a^2 - d b^2, the norm of A4.
	for _, d := range []int64{2, 3, -1, -5, 7} {
		k := must(Simple("t", poly.New(-d, 0, 1)))
		for _, ab := range [][2]int64{{1, 1}, {3, 2}, {-4, 5}} {
			e := k.Add(k.Rat(ab[0], 1), k.Scale(rat(ab[1], 1), k.Gen(0)))
			want := ab[0]*ab[0] - d*ab[1]*ab[1]
			if n := k.Norm(e); n.Cmp(rat(want, 1)) != 0 {
				t.Fatalf("d = %d: N(%d + %d t) = %v", d, ab[0], ab[1], n)
			}
		}
	}
}

func TestErrors(t *testing.T) {
	if _, err := Simple("x", poly.New(1, 2)); err == nil {
		t.Fatal("a polynomial that is not monic")
	}
	// Q[x]/(x^2 - 1) is not a field: x - 1 has no inverse.
	k := must(Simple("x", poly.New(-1, 0, 1)))
	if _, err := k.InvEuclid(k.Sub(k.Gen(0), k.Rat(1, 1))); err != ErrNotInvertible {
		t.Fatal("x - 1 modulo x^2 - 1")
	}
	if _, err := k.Inv(k.Sub(k.Gen(0), k.Rat(1, 1))); err != ErrNotInvertible {
		t.Fatal("x - 1 modulo x^2 - 1, by the minimal polynomial")
	}
}
