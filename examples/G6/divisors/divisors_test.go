package divisors

import (
	"math"
	"math/cmplx"
	"testing"
)

var h5 = NewPoly(-1, 0, 0, 0, 0, 1) // x^5 - 1, genus 2

func inf(n int) Term                     { return Term{Point{Inf: true}, n} }
func at(x, y complex128, n int) Term     { return Term{Point{X: x, Y: y}, n} }
func equal(d Divisor, want ...Term) bool { return len(d) == len(want) && contains(d, want...) }

func contains(d Divisor, want ...Term) bool {
	for _, w := range want {
		found := false
		for _, t := range d {
			if t.N == w.N && t.P.Inf == w.P.Inf && cmplx.Abs(t.P.X-w.P.X) < 1e-9 && cmplx.Abs(t.P.Y-w.P.Y) < 1e-9 {
				found = true
			}
		}
		if !found {
			return false
		}
	}
	return true
}

func hyper(t *testing.T, a, b Poly) Divisor {
	t.Helper()
	d, err := Hyperelliptic(a, b, h5)
	if err != nil {
		t.Fatal(err)
	}
	if d.Degree() != 0 {
		t.Errorf("degree %d of %v", d.Degree(), d)
	}
	return d
}

func TestBasis(t *testing.T) {
	want := []int{1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9}
	for n, l := range want {
		if b := Basis(2, n); len(b) != l {
			t.Errorf("l(%d oo) = %d, want %d", n, len(b), l)
		}
		if n >= 3 && l != n+1-2 {
			t.Errorf("n = %d: %d is not n + 1 - g", n, l)
		}
	}
	b := Basis(2, 10)
	list := []Monomial{{0, 0}, {1, 0}, {2, 0}, {0, 1}, {3, 0}, {1, 1}, {4, 0}, {2, 1}, {5, 0}}
	for i, m := range list {
		if b[i] != m {
			t.Errorf("Basis(2, 10)[%d] = %v, want %v", i, b[i], m)
		}
	}
	for g := 1; g < 6; g++ {
		if len(Basis(g, -1)) != 0 {
			t.Error("L(-oo) is not 0")
		}
		for n := 2*g - 1; n < 30; n++ {
			b := Basis(g, n)
			if len(b) != n+1-g {
				t.Errorf("g = %d: l(%d oo) = %d", g, n, len(b))
			}
			for i, m := range b {
				if m.Pole(g) > n || i > 0 && m.Pole(g) <= b[i-1].Pole(g) {
					t.Errorf("g = %d, n = %d: bad basis %v", g, n, b)
				}
			}
		}
	}
}

// On the sphere the monomials 1, z, ..., z^n lie in L(n oo) and z^(n+1) does
// not, so l(n oo) = n + 1.
func TestSphere(t *testing.T) {
	for n := 0; n < 8; n++ {
		l := 0
		for k := 0; k <= n+3; k++ {
			c := make([]int64, k+1)
			c[k] = 1
			d, err := Rational(NewPoly(c...), NewPoly(1))
			if err != nil {
				t.Fatal(err)
			}
			if in(d, n) {
				l++
			}
		}
		if l != n+1 {
			t.Errorf("l(%d oo) = %d", n, l)
		}
	}
	d, _ := Rational(NewPoly(-1, 0, 1), NewPoly(0, 1)) // (z^2 - 1)/z
	if !equal(d, at(1, 0, 1), at(-1, 0, 1), at(0, 0, -1), inf(-1)) {
		t.Errorf("div (z^2 - 1)/z = %v", d)
	}
	d, _ = Rational(NewPoly(0, 0, 1), NewPoly(-1, 1)) // z^2/(z - 1)
	if !equal(d, at(0, 0, 2), at(1, 0, -1), inf(-1)) {
		t.Errorf("div z^2/(z - 1) = %v", d)
	}
	d, _ = Rational(NewPoly(1, -2, 1), NewPoly(0, 0, 0, 1)) // (z - 1)^2/z^3
	if !equal(d, at(1, 0, 2), at(0, 0, -3), inf(1)) {
		t.Errorf("div (z - 1)^2/z^3 = %v", d)
	}
	d, _ = Rational(NewPoly(-1, 0, 1), NewPoly(-1, 1)) // z + 1 after a common factor
	if !equal(d, at(-1, 0, 1), inf(-1)) {
		t.Errorf("div (z^2 - 1)/(z - 1) = %v", d)
	}
	if _, err := Rational(nil, NewPoly(1)); err == nil {
		t.Error("no error for the zero function")
	}
}

// in reports whether a function with the divisor d lies in L(n oo).
func in(d Divisor, n int) bool {
	for _, t := range d {
		if t.P.Inf && t.N < -n || !t.P.Inf && t.N < 0 {
			return false
		}
	}
	return true
}

func TestHyperelliptic(t *testing.T) {
	d := hyper(t, NewPoly(0, 1), nil)
	if !equal(d, at(0, 1i, 1), at(0, -1i, 1), inf(-2)) {
		t.Errorf("div x = %v", d)
	}
	d = hyper(t, nil, NewPoly(1))
	want := []Term{inf(-5)}
	for k := 0; k < 5; k++ {
		want = append(want, at(cmplx.Rect(1, 2*math.Pi*float64(k)/5), 0, 1))
	}
	if !equal(d, want...) {
		t.Errorf("div y = %v", d)
	}
	d = hyper(t, NewPoly(-1, 1), nil)
	if !equal(d, at(1, 0, 2), inf(-2)) {
		t.Errorf("div (x - 1) = %v", d)
	}
	d = hyper(t, NewPoly(0, 0, 1), nil) // x^2
	if !equal(d, at(0, 1i, 2), at(0, -1i, 2), inf(-4)) {
		t.Errorf("div x^2 = %v", d)
	}
	// x - 1 + y: Q_0, four points (r, 1 - r) and -5 oo
	d = hyper(t, NewPoly(-1, 1), NewPoly(1))
	if len(d) != 6 || !contains(d, at(1, 0, 1), inf(-5)) {
		t.Errorf("div (x - 1 + y) = %v", d)
	}
	quartic := NewPoly(2, 0, 1, 1, 1)
	for _, s := range d {
		if s.P.Inf || cmplx.Abs(s.P.X-1) < 1e-9 {
			continue
		}
		if s.N != 1 || cmplx.Abs(quartic.at(s.P.X)) > 1e-9 || cmplx.Abs(s.P.Y-1+s.P.X) > 1e-9 {
			t.Errorf("wrong zero %v", s)
		}
	}
	// (x - 1) y: Q_0 three times, the other Q_k once, and -7 oo
	d = hyper(t, nil, NewPoly(-1, 1))
	want[0], want[1] = inf(-7), at(1, 0, 3)
	if !equal(d, want...) {
		t.Errorf("div (x - 1) y = %v", d)
	}
	if _, err := Hyperelliptic(nil, nil, h5); err == nil {
		t.Error("no error for the zero function")
	}
	if _, err := Hyperelliptic(NewPoly(1), nil, NewPoly(0, 0, 1, 1)); err == nil {
		t.Error("no error for a double root of h")
	}
}

// On y^2 = x^5 + 1 the function y - 1 has the norm -x^5, so a zero of order 5.
func TestMultipleZero(t *testing.T) {
	d, err := Hyperelliptic(NewPoly(-1), NewPoly(1), NewPoly(1, 0, 0, 0, 0, 1))
	if err != nil || !equal(d, at(0, 1, 5), inf(-5)) {
		t.Errorf("div (y - 1) = %v, %v", d, err)
	}
}
