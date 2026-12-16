package fpoly

import (
	"math/rand/v2"
	"testing"
)

func random(r *rand.Rand, p, deg int) Poly {
	c := make([]int, deg+1)
	for i := range c {
		c[i] = r.IntN(p)
	}
	return New(p, c...)
}

func TestNewTrims(t *testing.T) {
	f := New(5, 7, -1, 0, 5)
	if f.Deg() != 1 || f.Coeff(0) != 2 || f.Coeff(1) != 4 || f.String() != "4x + 2" {
		t.Fatalf("New(5, 7, -1, 0, 5) = %v", f)
	}
	if !Zero(3).IsZero() || Zero(3).Deg() != -1 || Zero(3).String() != "0" {
		t.Fatal("the zero polynomial")
	}
	if s := New(2, 1, 1, 1).String(); s != "x^2 + x + 1" {
		t.Fatalf("String = %q", s)
	}
}

// Division with remainder: f = q g + r with deg r < deg g, on random
// polynomials over F_2, F_3, F_5 and F_7.
func TestDivMod(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for _, p := range []int{2, 3, 5, 7} {
		for range 300 {
			f := random(r, p, r.IntN(9))
			g := random(r, p, r.IntN(5))
			if g.IsZero() {
				continue
			}
			q, rem := f.DivMod(g)
			if rem.Deg() >= g.Deg() || !q.Mul(g).Add(rem).Equal(f) {
				t.Fatalf("p=%d: %v = (%v)(%v) + %v", p, f, q, g, rem)
			}
		}
	}
	// the example of the text: x^4 + 1 = (x^2 + 2)(x^2 + 1) + 2 over F_3
	q, rem := New(3, 1, 0, 0, 0, 1).DivMod(New(3, 1, 0, 1))
	if !q.Equal(New(3, 2, 0, 1)) || !rem.Equal(New(3, 2)) {
		t.Fatalf("x^4 + 1 = (%v)(x^2 + 1) + %v over F_3", q, rem)
	}
}

func TestExtGCD(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for _, p := range []int{2, 3, 5, 7} {
		for range 300 {
			f, g := random(r, p, r.IntN(7)), random(r, p, r.IntN(7))
			d, s, u := ExtGCD(f, g)
			if !s.Mul(f).Add(u.Mul(g)).Equal(d) {
				t.Fatalf("p=%d: (%v)(%v) + (%v)(%v) != %v", p, s, f, u, g, d)
			}
			if !d.Equal(GCD(f, g)) {
				t.Fatalf("p=%d: ExtGCD %v, GCD %v", p, d, GCD(f, g))
			}
			if !d.IsZero() && (d.Lead() != 1 || !f.Mod(d).IsZero() || !g.Mod(d).IsZero()) {
				t.Fatalf("p=%d: %v does not divide %v and %v", p, d, f, g)
			}
		}
	}
	// over F_2, gcd(x^2 + 1, x^3 + 1) = x + 1, since both have the root 1
	if d := GCD(New(2, 1, 0, 1), New(2, 1, 0, 0, 1)); !d.Equal(New(2, 1, 1)) {
		t.Fatalf("gcd = %v", d)
	}
}

// IsIrreducible agrees with a search for a factor of degree at most n/2.
func TestIsIrreducible(t *testing.T) {
	brute := func(f Poly) bool {
		for k := 1; 2*k <= f.Deg(); k++ {
			q := NewQuotient(Monomial(f.P, 1, k+1)) // the polynomials of degree <= k
			for _, g := range q.Elements() {
				if g.Deg() == k && f.Mod(g).IsZero() {
					return false
				}
			}
		}
		return true
	}
	counts := map[[2]int]int{}
	for _, p := range []int{2, 3} {
		for n := 1; n <= 4; n++ {
			q := NewQuotient(Monomial(p, 1, n))
			for _, g := range q.Elements() { // the monic f = x^n + g of degree n
				f := Monomial(p, 1, n).Add(g)
				if IsIrreducible(f) != brute(f) {
					t.Fatalf("IsIrreducible(%v) over F_%d", f, p)
				}
				if IsIrreducible(f) {
					counts[[2]int{p, n}]++
				}
			}
		}
	}
	// the numbers of monic irreducible polynomials of degree 1 to 4
	want := map[[2]int]int{{2, 1}: 2, {2, 2}: 1, {2, 3}: 2, {2, 4}: 3, {3, 1}: 3, {3, 2}: 3, {3, 3}: 8, {3, 4}: 18}
	for k, v := range want {
		if counts[k] != v {
			t.Fatalf("F_%d, degree %d: %d irreducible, want %d", k[0], k[1], counts[k], v)
		}
	}
}

// The fields of the chapter: F_4, F_8, F_9 and F_25 as F_p[x]/(f) for an
// irreducible f. Inv finds an inverse for each nonzero class, and the
// multiplication table has no zero divisor.
func TestFields(t *testing.T) {
	for _, f := range []Poly{
		New(2, 1, 1, 1),    // F_4 = F_2[x]/(x^2 + x + 1)
		New(2, 1, 1, 0, 1), // F_8 = F_2[x]/(x^3 + x + 1)
		New(3, 1, 0, 1),    // F_9 = F_3[x]/(x^2 + 1)
		New(5, 2, 0, 1),    // F_25 = F_5[x]/(x^2 + 2)
	} {
		q := NewQuotient(f)
		if !IsIrreducible(f) || !q.IsField() {
			t.Fatalf("%v is not a field", q)
		}
		if _, _, ok := q.ZeroDivisor(); ok {
			t.Fatalf("%v has a zero divisor", q)
		}
		one := New(f.P, 1)
		for _, a := range q.Elements()[1:] {
			b, _ := q.Inv(a)
			if !q.Mul(a, b).Equal(one) {
				t.Fatalf("%v: (%v)(%v) != 1", q, a, b)
			}
		}
	}
	if s := NewQuotient(New(5, 2, 0, 1)).Size(); s != 25 {
		t.Fatalf("|F_25| = %d", s)
	}
}

// F_2[x]/(x^2 + 1) is not a field: (x + 1)^2 = x^2 + 1 = 0, and x + 1 has
// no inverse.
func TestNotField(t *testing.T) {
	q := NewQuotient(New(2, 1, 0, 1))
	a, b, ok := q.ZeroDivisor()
	if !ok || !a.Equal(New(2, 1, 1)) || !b.Equal(New(2, 1, 1)) {
		t.Fatalf("zero divisor %v, %v, %v", a, b, ok)
	}
	if _, ok := q.Inv(New(2, 1, 1)); ok || q.IsField() {
		t.Fatal("x + 1 has an inverse")
	}
	// over F_3, x^2 + 1 is irreducible but x^2 + 2 = (x + 1)(x + 2) is not
	if NewQuotient(New(3, 2, 0, 1)).IsField() || !NewQuotient(New(3, 1, 0, 1)).IsField() {
		t.Fatal("F_3[x]/(x^2 + 2) and F_3[x]/(x^2 + 1)")
	}
}

// For all monic f of degree 1 to 3 over F_2, F_3 and F_5, the quotient is a
// field exactly when f is irreducible, and exactly when it has no zero
// divisor.
func TestFieldIffIrreducible(t *testing.T) {
	for _, p := range []int{2, 3, 5} {
		for n := 1; n <= 3; n++ {
			for _, g := range NewQuotient(Monomial(p, 1, n)).Elements() {
				f := Monomial(p, 1, n).Add(g)
				q := NewQuotient(f)
				_, _, zd := q.ZeroDivisor()
				if q.IsField() != IsIrreducible(f) || q.IsField() == zd {
					t.Fatalf("%v: field %v, irreducible %v, zero divisor %v", q, q.IsField(), IsIrreducible(f), zd)
				}
			}
		}
	}
}

// The tables of F_4 in Section 2.6, with the elements 0, 1, x, x + 1 as
// the numbers 0, 1, 2, 3.
func TestF4Tables(t *testing.T) {
	add, mul := NewQuotient(New(2, 1, 1, 1)).Tables()
	wantAdd := [][]int{{0, 1, 2, 3}, {1, 0, 3, 2}, {2, 3, 0, 1}, {3, 2, 1, 0}}
	wantMul := [][]int{{0, 0, 0, 0}, {0, 1, 2, 3}, {0, 2, 3, 1}, {0, 3, 1, 2}}
	for i := range 4 {
		for j := range 4 {
			if add[i][j] != wantAdd[i][j] || mul[i][j] != wantMul[i][j] {
				t.Fatalf("F_4 tables %v %v", add, mul)
			}
		}
	}
}

// The nonzero elements of F_8 and F_9 are the powers of one element: x has
// order 7 in F_8, and x + 1 has order 8 in F_9 = F_3[x]/(x^2 + 1), where x
// has order 4.
func TestCyclic(t *testing.T) {
	f8 := NewQuotient(New(2, 1, 1, 0, 1))
	if f8.Order(X(2)) != 7 {
		t.Fatalf("order of x in F_8 = %d", f8.Order(X(2)))
	}
	f9 := NewQuotient(New(3, 1, 0, 1))
	if f9.Order(X(3)) != 4 || f9.Order(New(3, 1, 1)) != 8 {
		t.Fatalf("orders in F_9: x %d, x + 1 %d", f9.Order(X(3)), f9.Order(New(3, 1, 1)))
	}
	for i, a := range f9.Elements() {
		if f9.Index(a) != i {
			t.Fatalf("Index(Elem(%d)) = %d", i, f9.Index(a))
		}
	}
}
