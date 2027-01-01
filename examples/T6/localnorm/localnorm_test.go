package localnorm

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T5/hilbert"
)

func mustNew(t *testing.T, p int64, f ...int64) *Ext {
	t.Helper()
	e, err := New(p, f...)
	if err != nil {
		t.Fatal(err)
	}
	return e
}

// The eight square classes of Q_2^x, written as in T5: 2^v u with v in {0, 1} and u in {1, 3, 5, 7}.
var classes2 = []int64{1, 3, 5, 7, 2, 6, 10, 14}

func normClasses2(e *Ext) []int64 {
	var out []int64
	for _, b := range classes2 {
		if e.IsNorm(b) {
			out = append(out, b)
		}
	}
	slices.Sort(out)
	return out
}

// The two examples of T5, Section 7.8: the norm classes from Q_2(sqrt 3) are 1, 5, 6, 14, and those from Q_2(sqrt 2)
// are 1, 2, 7, 14. The polynomial x^2 - 2x - 2 has the root 1 + sqrt 3.
func TestT5Examples(t *testing.T) {
	if got := normClasses2(mustNew(t, 2, -2, -2, 1)); !slices.Equal(got, []int64{1, 5, 6, 14}) {
		t.Errorf("Q_2(sqrt 3): got %v", got)
	}
	if got := normClasses2(mustNew(t, 2, -2, 0, 1)); !slices.Equal(got, []int64{1, 2, 7, 14}) {
		t.Errorf("Q_2(sqrt 2): got %v", got)
	}
}

// Each of the seven quadratic extensions of Q_2 has the norm index 2, and their norm groups are different.
func TestQuadratic2(t *testing.T) {
	seen := map[string]int64{}
	for _, a := range []int64{3, 5, 7, 2, 6, 10, 14} {
		e := mustNew(t, 2, squareClassPoly(a, 2)...)
		if e.Index() != 2 {
			t.Errorf("Q_2(sqrt %d): index %d", a, e.Index())
		}
		k := ""
		for _, b := range normClasses2(e) {
			k += string(rune('a' + b))
		}
		if old, ok := seen[k]; ok {
			t.Errorf("Q_2(sqrt %d) and Q_2(sqrt %d) have the same norm group", a, old)
		}
		seen[k] = a
	}
}

// For odd p the three quadratic extensions Q_p(sqrt u), Q_p(sqrt p), Q_p(sqrt(up)) have the norm index 2.
func TestQuadraticOdd(t *testing.T) {
	for _, p := range []int64{3, 5, 7, 11} {
		u := int64(2)
		for legendre(u, p) == 1 {
			u++
		}
		for _, a := range []int64{u, p, u * p} {
			e := mustNew(t, p, squareClassPoly(a, p)...)
			if e.Index() != 2 {
				t.Errorf("Q_%d(sqrt %d): index %d", p, a, e.Index())
			}
		}
	}
}

// The unit index of the tame extension Q_3(sqrt 3) and of Q_2(i) is 2, and the unramified extensions have unit
// index 1 (T5, @prop:lunr-norm-units).
func TestUnitIndex(t *testing.T) {
	if k := mustNew(t, 3, -3, 0, 1).UnitIndex(); k != 2 {
		t.Errorf("Q_3(sqrt 3): unit index %d", k)
	}
	if k := mustNew(t, 2, 2, -2, 1).UnitIndex(); k != 2 { // 1 + i is a root of x^2 - 2x + 2
		t.Errorf("Q_2(i): unit index %d", k)
	}
	for _, c := range []struct {
		p int64
		f []int64
	}{{2, []int64{-1, -1, 1}}, {5, []int64{-2, 0, 1}}, {2, []int64{1, 1, 0, 1}}, {3, []int64{1, -1, 0, 1}}} {
		if k := mustNew(t, c.p, c.f...).UnitIndex(); k != 1 {
			t.Errorf("unramified %v over Q_%d: unit index %d", c.f, c.p, k)
		}
	}
}

// Cubic extensions. The cyclic ones have the index 3; the ones that are not Galois have the index 1, as the norm
// limitation theorem says, since they have no abelian subextension other than Q_p.
func TestCubic(t *testing.T) {
	cases := []struct {
		name  string
		p     int64
		f     []int64
		index int
	}{
		{"x^3 + 7x^2 + 14x + 7 over Q_7 (cyclic, from Q(zeta_7 + 1/zeta_7))", 7, []int64{7, 14, 7, 1}, 3},
		{"x^3 - 7 over Q_7 (cyclic, zeta_3 in Q_7)", 7, []int64{-7, 0, 0, 1}, 3},
		{"x^3 + x + 1 over Q_2 (unramified)", 2, []int64{1, 1, 0, 1}, 3},
		{"x^3 - x + 1 over Q_3 (unramified)", 3, []int64{1, -1, 0, 1}, 3},
		{"x^3 - 2 over Q_2 (not Galois)", 2, []int64{-2, 0, 0, 1}, 1},
		{"x^3 - 5 over Q_5 (not Galois)", 5, []int64{-5, 0, 0, 1}, 1},
		{"x^3 - 3 over Q_3 (not Galois)", 3, []int64{-3, 0, 0, 1}, 1},
	}
	for _, c := range cases {
		if k := mustNew(t, c.p, c.f...).Index(); k != c.index {
			t.Errorf("%s: index %d, want %d", c.name, k, c.index)
		}
	}
	// The two cyclic cubic extensions of Q_7 above have the same norm group, as they are the same field.
	a, b := mustNew(t, 7, 7, 14, 7, 1).NormGroup(), mustNew(t, 7, -7, 0, 0, 1).NormGroup()
	if len(a) != len(b) {
		t.Fatalf("different sizes %d and %d", len(a), len(b))
	}
	for c := range a {
		if !b[c] {
			t.Errorf("class %v is in one norm group only", c)
		}
	}
}

// The level N is large enough: every unit u = 1 mod p^N is an n-th power modulo p^(N+4). For p = 2 and n = 2 the
// level N - 1 is too small, since 5 is not a square modulo 8.
func TestLevel(t *testing.T) {
	for _, c := range []struct{ p, n int64 }{{2, 2}, {3, 2}, {2, 3}, {3, 3}, {5, 3}, {7, 3}} {
		N := 2*vp(c.n, c.p) + 1
		m := pow(c.p, N+4)
		powers := map[int64]bool{}
		for x := int64(1); x < m; x++ {
			if x%c.p != 0 {
				y := int64(1)
				for range c.n {
					y = y * x % m
				}
				powers[y] = true
			}
		}
		for u := int64(1); u < m; u += pow(c.p, N) {
			if !powers[u] {
				t.Errorf("p = %d, n = %d: %d is not an n-th power modulo %d", c.p, c.n, u, m)
			}
		}
	}
	m := int64(8)
	if (1*1)%m == 5 || (3*3)%m == 5 || (5*5)%m == 5 || (7*7)%m == 5 {
		t.Error("5 should not be a square modulo 8")
	}
}

// The invariant of (K_m/Q_p, Frob, a) is v_p(a)/m.
func TestCyclicInvariant(t *testing.T) {
	cases := []struct {
		m    int
		a, p int64
		want Frac
	}{
		{3, 7, 7, Frac{1, 3}}, {3, 49, 7, Frac{2, 3}}, {3, 343, 7, Frac{0, 1}}, {3, 2, 7, Frac{0, 1}},
		{4, 18, 3, Frac{1, 2}}, {6, 8, 2, Frac{1, 2}}, {2, 5, 5, Frac{1, 2}},
	}
	for _, c := range cases {
		if got := CyclicInvariant(c.m, c.a, c.p); got != c.want {
			t.Errorf("inv(K_%d/Q_%d, Frob, %d) = %v, want %v", c.m, c.p, c.a, got, c.want)
		}
	}
}

// The quaternion algebra (a, b) has the invariant 1/2 exactly when the Hilbert symbol (a, b) of T5 is -1. The
// invariant comes from the norm group of Q_p(sqrt a); the symbol comes from the formula of T5.
func TestQuaternionInvariant(t *testing.T) {
	for _, p := range []int64{2, 3, 5, 7} {
		var reps []int64
		if p == 2 {
			reps = []int64{1, 3, 5, 7, 2, 6, 10, 14, -1, -2}
		} else {
			u := int64(2)
			for legendre(u, p) == 1 {
				u++
			}
			reps = []int64{1, u, p, u * p, -1, -p}
		}
		for _, a := range reps {
			for _, b := range reps {
				inv := QuaternionInvariant(a, b, p)
				want := Frac{0, 1}
				if hilbert.Symbol(a, b, p) == -1 {
					want = Frac{1, 2}
				}
				if inv != want {
					t.Errorf("p = %d: inv(%d, %d) = %v, symbol gives %v", p, a, b, inv, want)
				}
			}
		}
	}
	if got := QuaternionInvariant(-1, -1, 2); got != (Frac{1, 2}) {
		t.Errorf("(-1, -1) over Q_2: %v", got)
	}
	if got := QuaternionInvariant(2, 5, 5); got != (Frac{1, 2}) {
		t.Errorf("(2, 5) over Q_5: %v", got)
	}
}

// The norm computed by determinants agrees with the norm x^2 - d y^2 in Q_p(sqrt d).
func TestNormFormula(t *testing.T) {
	e := mustNew(t, 3, -3, 0, 1)
	for x := int64(-5); x <= 5; x++ {
		for y := int64(-5); y <= 5; y++ {
			if got, want := e.Norm([]int64{x, y}), mod(x*x-3*y*y, e.Mod); got != want {
				t.Errorf("N(%d + %d sqrt 3) = %d, want %d", x, y, got, want)
			}
		}
	}
}

func TestRefuse(t *testing.T) {
	if _, err := New(2, -3, 0, 1); err == nil {
		t.Error("x^2 - 3 over Q_2 is neither Eisenstein nor irreducible modulo 2")
	}
}
