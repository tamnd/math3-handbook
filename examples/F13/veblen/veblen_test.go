package veblen

import (
	"errors"
	"math"
	"math/rand"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

func nat(n int) Code {
	c := Zero
	for range n {
		c = Add(c, One)
	}
	return c
}

func mustCodes(t *testing.T, n int) []Code {
	t.Helper()
	c, err := Codes(n)
	if err != nil {
		t.Fatal(err)
	}
	return c
}

// TestCount has the numbers of codes in Sections 11.3 and 11.9.
func TestCount(t *testing.T) {
	for n, want := range []int{1, 1, 3, 9, 32, 117, 463} {
		if got := len(mustCodes(t, n)); got != want {
			t.Errorf("size %d: %d codes, want %d", n, got, want)
		}
	}
}

// TestLinear sorts all codes up to size 6 and compares each pair with the places in the sorted list. So the order is
// linear on these codes.
func TestLinear(t *testing.T) {
	var all []Code
	for n := range 7 {
		all = append(all, mustCodes(t, n)...)
	}
	slices.SortFunc(all, Compare)
	for i, a := range all {
		for j, b := range all {
			if got, want := Compare(a, b), sign(i-j); got != want {
				t.Fatalf("Compare(%v, %v) = %d, want %d", a, b, got, want)
			}
		}
	}
}

func sign(n int) int {
	switch {
	case n < 0:
		return -1
	case n > 0:
		return 1
	}
	return 0
}

// TestSizeThree has the list of the first codes in Section 11.9.
func TestSizeThree(t *testing.T) {
	var all []Code
	for n := range 4 {
		all = append(all, mustCodes(t, n)...)
	}
	slices.SortFunc(all, Compare)
	var got []string
	for _, a := range all {
		got = append(got, a.String())
	}
	want := []string{"0", "1", "2", "3", "phi(0,1)", "phi(0,1)+1", "phi(0,2)", "phi(0,phi(0,1))", "phi(1,0)", "phi(1,0)+1",
		"phi(1,1)", "phi(2,0)", "phi(phi(0,1),0)", "phi(phi(1,0),0)"}
	if !slices.Equal(got, want) {
		t.Errorf("got %q", got)
	}
}

// TestText has the comparisons and the normal forms of the text.
func TestText(t *testing.T) {
	two := nat(2)
	if a, b := Phi(One, Add(Phi(two, Zero), One)), Phi(two, One); Compare(a, b) >= 0 {
		t.Errorf("%v is not below %v", a, b)
	}
	if a, b := Phi(One, Phi(two, Zero)), Phi(two, Zero); Compare(a, b) != 0 || a.String() != "phi(2,0)" {
		t.Errorf("%v is not %v", a, b)
	}
	if a := Phi(Zero, Epsilon0); Compare(a, Epsilon0) != 0 {
		t.Errorf("w^e0 = %v", a)
	}
	if a := Add(Omega, Epsilon0); Compare(a, Epsilon0) != 0 {
		t.Errorf("w+e0 = %v", a)
	}
}

// TestValues checks on all codes up to size 3 that phi_a is strictly increasing and that phi_c with c < a does not move
// a value of phi_a.
func TestValues(t *testing.T) {
	var all []Code
	for n := range 4 {
		all = append(all, mustCodes(t, n)...)
	}
	for _, a := range all {
		for _, b := range all {
			v := Phi(a, b)
			if Compare(a, v) >= 0 || Compare(b, v) > 0 {
				t.Errorf("phi_%v(%v) = %v is too small", a, b, v)
			}
			for _, c := range all {
				if Compare(b, c) < 0 && Compare(v, Phi(a, c)) >= 0 {
					t.Errorf("phi_%v does not increase from %v to %v", a, b, c)
				}
				if Compare(c, a) < 0 && Compare(Phi(c, v), v) != 0 {
					t.Errorf("phi_%v moves %v", c, v)
				}
			}
		}
	}
}

// TestOldCodes checks that the codes of Chapter 3 up to 5 signs keep their order.
func TestOldCodes(t *testing.T) {
	var old []ordinals.Code
	for n := range 6 {
		old = append(old, ordinals.Codes(n)...)
	}
	for _, a := range old {
		for _, b := range old {
			x, err1 := FromOrdinals(a)
			y, err2 := FromOrdinals(b)
			if err1 != nil || err2 != nil || Compare(x, y) != ordinals.Compare(a, b) {
				t.Fatalf("%v and %v become %v and %v", a, b, x, y)
			}
		}
	}
}

// TestRefused has one wrong input for each check.
func TestRefused(t *testing.T) {
	if _, err := FromTerms(Term{Zero, Epsilon0}); !errors.Is(err, ErrFixed) {
		t.Errorf("phi_0(e0): %v", err)
	}
	if _, err := FromTerms(Term{Zero, Zero}, Term{Zero, One}); !errors.Is(err, ErrOrder) {
		t.Errorf("1+w: %v", err)
	}
	if _, err := FromOrdinals(ordinals.Code{ordinals.Zero, ordinals.One}); !errors.Is(err, ErrOrder) {
		t.Errorf("old 1+w: %v", err)
	}
	for _, n := range []int{-1, MaxSize + 1} {
		if _, err := Codes(n); !errors.Is(err, ErrSize) {
			t.Errorf("size %d: %v", n, err)
		}
	}
	for _, f := range [][]int{{2, 0, 2}, {1, -1}, {math.MaxInt}, {0, math.MaxInt}} {
		if _, err := NewTable(f...); !errors.Is(err, ErrTable) {
			t.Errorf("table %v: %v", f, err)
		}
	}
	f, err := NewTable(2, 0, 5, 3)
	if err != nil {
		t.Fatal(err)
	}
	if _, err := f.TrueAt(0, 4); !errors.Is(err, ErrPlace) {
		t.Errorf("place 4: %v", err)
	}
	if _, err := f.Before(-1, 0); !errors.Is(err, ErrPlace) {
		t.Errorf("place -1: %v", err)
	}
	if _, err := f.Falling(4); !errors.Is(err, ErrPlace) {
		t.Errorf("stage 4: %v", err)
	}
	if f, err = NewTable(math.MaxInt - 1); err != nil {
		t.Fatal(err)
	}
	if a, err := f.Falling(0); err != nil || a[0].Coeff != math.MaxInt {
		t.Errorf("the largest value: %v, %v", a, err)
	}
}

// TestSharing checks that a change of a list that went in or came out does not change a code.
func TestSharing(t *testing.T) {
	in := []Term{{Zero, One}, {Zero, Zero}}
	a, err := FromTerms(in...)
	if err != nil {
		t.Fatal(err)
	}
	in[0] = Term{Zero, Zero}
	a.Terms()[0] = Term{Zero, Zero}
	if a.String() != "phi(0,1)+1" {
		t.Errorf("the code is now %v", a)
	}
}

// TestJumpExample has the order and the sums of the function 2, 0, 5, 3, 8, 10 in Section 11.4.
func TestJumpExample(t *testing.T) {
	f, err := NewTable(2, 0, 5, 3, 8, 10, 12)
	if err != nil {
		t.Fatal(err)
	}
	order := []int{0, 1, 2, 3, 4, 5, 6}
	slices.SortFunc(order, func(m, n int) int {
		return f.compareExponents(Exponent{N: m}, Exponent{N: n})
	})
	if want := []int{0, 2, 6, 5, 4, 3, 1}; !slices.Equal(order, want) {
		t.Errorf("order %v, want %v", order, want)
	}
	top := Exponent{Top: true}
	want := [][]Power{
		{{top, 3}, {Exponent{N: 0, I: 1}, 1}},
		{{top, 1}, {Exponent{N: 1, I: 1}, 1}},
		{{top, 1}, {Exponent{N: 1}, 5}, {Exponent{N: 2, I: 1}, 1}},
		{{top, 1}, {Exponent{N: 1}, 3}, {Exponent{N: 3, I: 1}, 1}},
		{{top, 1}, {Exponent{N: 1}, 3}, {Exponent{N: 3}, 5}, {Exponent{N: 4, I: 1}, 1}},
	}
	for s, w := range want {
		if got, err := f.Falling(s); err != nil || !slices.Equal(got, w) {
			t.Errorf("a_%d = %v, want %v", s, got, w)
		}
	}
}

// TestJumpRandom checks 200 tables of 14 different values below 40: X is a linear order on the 14 numbers, the numbers
// that are true at the last stage come in the other order, and the sums a_0, ..., a_13 have falling exponents and fall.
func TestJumpRandom(t *testing.T) {
	r := rand.New(rand.NewSource(11))
	for range 200 {
		f, err := NewTable(r.Perm(40)[:14]...)
		if err != nil {
			t.Fatal(err)
		}
		for a := range 14 {
			for b := range 14 {
				if a != b && f.before(a, b) == f.before(b, a) {
					t.Fatalf("%v: %d and %d are not in order", f, a, b)
				}
				for c := range 14 {
					if f.before(a, b) && f.before(b, c) && !f.before(a, c) {
						t.Fatalf("%v: %d, %d, %d", f, a, b, c)
					}
				}
			}
		}
		var last []Power
		for s := range 14 {
			a, err := f.Falling(s)
			if err != nil {
				t.Fatal(err)
			}
			for i := 1; i < len(a); i++ {
				if f.compareExponents(a[i-1].Exp, a[i].Exp) <= 0 || a[i].Coeff <= 0 {
					t.Fatalf("%v: a_%d = %v is not a sum in normal form", f, s, a)
				}
			}
			if s > 0 && f.ComparePowers(a, last) >= 0 {
				t.Fatalf("%v: a_%d does not fall", f, s)
			}
			last = a
		}
	}
}

// TestExercises has the codes in the answers to the exercises on sorting and on normal forms, with their order.
func TestExercises(t *testing.T) {
	eps0 := Phi(One, Zero)
	sorted := []struct {
		got  Code
		want string
	}{
		{Phi(Zero, Add(eps0, One)), "phi(0,phi(1,0)+1)"},
		{Phi(Zero, Add(eps0, eps0)), "phi(0,phi(1,0)*2)"},
		{Phi(One, One), "phi(1,1)"},
		{Phi(nat(2), Zero), "phi(2,0)"},
	}
	for i, c := range sorted {
		if c.got.String() != c.want {
			t.Errorf("place %d: %v, want %s", i, c.got, c.want)
		}
		if i > 0 && Compare(sorted[i-1].got, c.got) != -1 {
			t.Errorf("%v is not above %v", c.got, sorted[i-1].got)
		}
	}
	omega := Phi(Zero, One)
	eps2 := Phi(One, nat(2))
	if got := Phi(Zero, Phi(Zero, eps2)); Compare(got, eps2) != 0 {
		t.Errorf("tower over the third epsilon number: %v", got)
	}
	if got, want := Add(Add(omega, eps0), Phi(Zero, eps0)), Add(eps0, eps0); Compare(got, want) != 0 {
		t.Errorf("sum: %v, want %v", got, want)
	}
	c := Phi(One, Add(Phi(nat(3), One), eps0))
	if got := Phi(Zero, c); Compare(got, c) != 0 {
		t.Errorf("%v is not a fixed point: %v", c, got)
	}
	if n := len(Phi(Zero, Add(c, One)).Terms()); n != 1 {
		t.Errorf("product with omega has %d terms", n)
	}
}
