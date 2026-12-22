package padic

import (
	"math/big"
	"slices"
	"testing"
)

// TestDigits checks the digits that the chapter and its solutions print.
func TestDigits(t *testing.T) {
	for _, c := range []struct {
		a, b, p int64
		v       int
		want    []int64
	}{
		{-1, 1, 5, 0, []int64{4, 4, 4, 4, 4}},
		{1, 3, 5, 0, []int64{2, 3, 1, 3, 1, 3}},
		{7, 2, 5, 0, []int64{1, 3, 2, 2, 2, 2}},
		{-1, 6, 7, 0, []int64{1, 1, 1, 1}},
		{-1, 2, 3, 0, []int64{1, 1, 1, 1}},
		{1, 2, 3, 0, []int64{2, 1, 1, 1}},
		{23, 6, 5, 0, []int64{3, 1, 4, 0, 4, 0}},
		{7, 6, 5, 0, []int64{2, 4, 0, 4, 0, 4}},
	} {
		x := New(c.a, c.b, c.p, len(c.want))
		if d := x.Digits(); x.V != c.v || !slices.Equal(d, c.want) {
			t.Errorf("%d/%d in Q_%d: %v at %d", c.a, c.b, c.p, d, x.V)
		}
	}
}

func equal(x, y Num) bool {
	return x.P == y.P && x.V == y.V && x.N == y.N && x.U.Cmp(y.U) == 0
}

// TestArithmetic compares sums and products with those of rational numbers.
func TestArithmetic(t *testing.T) {
	for _, p := range []int64{2, 3, 5, 7} {
		for a := int64(-12); a <= 12; a++ {
			for b := int64(1); b <= 10; b++ {
				for c := int64(-7); c <= 7; c++ {
					if a == 0 || c == 0 {
						continue
					}
					x, y := New(a, b, p, 8), New(c, 9, p, 6)
					if z := New(a*c, 9*b, p, 6); !equal(x.Mul(y), z) {
						t.Fatalf("%d/%d * %d/9 in Q_%d: %v", a, b, c, p, x.Mul(y))
					}
					s := x.Add(y)
					if n := 9*a + b*c; n == 0 && s.N != 0 || n != 0 && !equal(s, New(n, 9*b, p, s.N)) {
						t.Fatalf("%d/%d + %d/9 in Q_%d: %v", a, b, c, p, s)
					}
				}
			}
		}
	}
	// Cancellation: six digits each, the first four are opposite.
	x, y := New(1, 1, 5, 6), New(5*5*5*5-1, 1, 5, 6)
	if s := x.Add(y); s.V != 4 || s.N != 2 {
		t.Error(s)
	}
	if s := New(1, 3, 5, 6).Add(New(7, 2, 5, 6)); !slices.Equal(s.Digits(), []int64{3, 1, 4, 0, 4, 0}) {
		t.Error(s.Digits())
	}
	if s := New(1, 3, 5, 6).Mul(New(7, 2, 5, 6)); !slices.Equal(s.Digits(), []int64{2, 4, 0, 4, 0, 4}) {
		t.Error(s.Digits())
	}
}

func root(t *testing.T, f []int64, a, p int64, n int) *big.Int {
	r, ok := Root(f, a, p, n)
	if !ok {
		t.Fatalf("no root of %v at %d", f, a)
	}
	if val(eval(f, r), p) < n && len(f) > 0 {
		t.Errorf("%v is not a root of %v modulo %d^%d", r, f, p, n)
	}
	return r
}

func digits(r *big.Int, p int64, n int) []int64 { return Num{p, 0, n, r}.Digits() }

// TestRoots checks the roots that the chapter prints.
func TestRoots(t *testing.T) {
	sqrt2 := []int64{-2, 0, 1}
	for n, want := range map[int]int64{1: 3, 2: 10, 3: 108, 4: 2166, 5: 4567} {
		if r := root(t, sqrt2, 3, 7, n); r.Int64() != want {
			t.Errorf("root of 2 modulo 7^%d: %v", n, r)
		}
	}
	for n, want := range map[int]int64{2: 39, 3: 235} {
		if r := root(t, sqrt2, 4, 7, n); r.Int64() != want {
			t.Errorf("root of 2 modulo 7^%d: %v", n, r)
		}
	}
	if d := digits(root(t, []int64{1, 0, 1}, 2, 5, 4), 5, 4); !slices.Equal(d, []int64{2, 1, 2, 1}) {
		t.Error("root of -1:", d)
	}
	if d := digits(root(t, []int64{-2, 0, 0, 1}, 3, 5, 6), 5, 6); !slices.Equal(d, []int64{3, 0, 2, 2, 3, 1}) {
		t.Error("cube root of 2:", d)
	}
	for _, a := range []int64{4, 7, 20} {
		if r := root(t, []int64{-2, 0, 0, 1}, a, 31, 10); val(r.Sub(r, big.NewInt(a)), 31) < 1 {
			t.Error("cube root of 2 at", a)
		}
	}
	if _, ok := Root([]int64{-3, 0, 1}, 1, 2, 5); ok {
		t.Error("3 is not a square in Q_2")
	}
	r := root(t, []int64{-17, 0, 1}, 1, 2, 20)
	if val(r.Sub(r, big.NewInt(1)), 2) != 3 {
		t.Error("the root of 17 is not at distance 1/8 from 1")
	}
	// The three roots of x^3 - x^2 - 2x - 8 in Z_2.
	f := []int64{-8, -2, -1, 1}
	for a, want := range map[int64]int64{4: 20, 6: 22, 7: 23} {
		if r := root(t, f, a, 2, 5); r.Int64() != want {
			t.Errorf("root at %d: %v", a, r)
		}
	}
	// 5-adic roots of the factor of degree 2 of x^3 - 2 do not exist.
	for a := int64(0); a < 5; a++ {
		if _, ok := Root([]int64{-2, 0, 0, 1}, a, 5, 3); ok != (a == 3) {
			t.Error("cube root of 2 at", a)
		}
	}
}

// TestHundred checks the digits of the exercise on the root of 2.
func TestHundred(t *testing.T) {
	r := root(t, []int64{-2, 0, 1}, 3, 7, 100)
	d := digits(r, 7, 100)
	want := "31261212466211021146132663556345016304624464244261" +
		"34131426603551120661124442366361442213056636114520"
	count := make([]int, 7)
	for i, c := range want {
		if d[i] != int64(c-'0') {
			t.Fatal("digit", i, d[i])
		}
		count[d[i]]++
	}
	if !slices.Equal(count, []int{7, 20, 16, 12, 17, 7, 21}) {
		t.Error(count)
	}
}

// TestNagell checks the numbers in the proof on x^2 + 7 = 2^n.
func TestNagell(t *testing.T) {
	want := []int64{0, 1, 1, -1, -3, -1, 5, 7, -3, -17, -11, 23, 45, -1, -91}
	u, v := big.NewInt(0), big.NewInt(1)
	for m := 0; m < 400; m++ {
		if m < len(want) && u.Int64() != want[m] {
			t.Error("u", m, u)
		}
		if one := u.CmpAbs(big.NewInt(1)) == 0; one != slices.Contains([]int{1, 2, 3, 5, 13}, m) {
			t.Error("unit at", m)
		}
		w := new(big.Int).Lsh(u, 1)
		u, v = v, w.Sub(v, w)
	}
	for n := uint(3); n < 200; n++ {
		x := new(big.Int).Lsh(big.NewInt(1), n)
		x.Sub(x, big.NewInt(7))
		r := new(big.Int).Sqrt(x)
		square := new(big.Int).Mul(r, r).Cmp(x) == 0
		if i := slices.Index([]uint{3, 4, 5, 7, 15}, n); square != (i >= 0) {
			t.Error("exponent", n)
		} else if square && r.Int64() != []int64{1, 3, 5, 11, 181}[i] {
			t.Error("root", r)
		}
	}
	f := []int64{2, -1, 1}
	al, be := root(t, f, 7, 11, 2).Int64(), root(t, f, 5, 11, 2).Int64()
	power := func(x int64, n int) int64 {
		y := int64(1)
		for range n {
			y = y * x % 121
		}
		return y
	}
	a, b := power(al, 10), power(be, 10)
	if al != 106 || be != 16 || a != 78 || b != 100 {
		t.Fatal(al, be, a, b)
	}
	a, b = (a-1)/11, (b-1)/11
	for r, c := range map[int]int64{1: 4, 2: 8, 3: 0, 5: 6} {
		if d := (power(al, r)*a - power(be, r)*b) % 11; (d+11)%11 != c {
			t.Error(r, d)
		}
	}
	if d := (power(al, 3)*a*a - power(be, 3)*b*b) % 11; (d+11)%11 != 5 {
		t.Error(d)
	}
}

// exists searches for a nonzero solution with |x|, |y|, |z| <= n.
func exists(a, b, c, n int64) bool {
	sq := make(map[int64]bool)
	for z := int64(0); z <= n; z++ {
		sq[c*z*z] = true
	}
	for x := int64(0); x <= n; x++ {
		for y := int64(0); y <= n; y++ {
			if (x != 0 || y != 0) && sq[-a*x*x-b*y*y] {
				return true
			}
		}
	}
	return false
}

// TestConics compares the local test with a search for all |a|, |b|, |c| <= 20.
func TestConics(t *testing.T) {
	solvable, total := 0, 0
	for a := int64(1); a <= 20; a++ {
		for b := int64(-20); b <= 20; b++ {
			for c := int64(-20); c <= 20; c++ {
				if b == 0 || c == 0 {
					continue
				}
				total++
				ok := len(Fails(Normalize(a, b, c))) == 0
				if ok != exists(a, b, c, 20) {
					t.Fatalf("%d %d %d: test says %v", a, b, c, ok)
				}
				if ok {
					solvable++
				}
			}
		}
	}
	t.Log(solvable, "of", total)
	if a, b, c := Normalize(6, 10, -15); a != 5 || b != 3 || c != -2 {
		t.Error(a, b, c)
	}
	for _, c := range []struct {
		a, b, c int64
		want    []int64
	}{{1, 1, -3, []int64{3}}, {5, 7, -3, nil}, {1, 1, 1, []int64{0}}, {3, 5, -7, []int64{3, 7}}, {2, 3, -5, nil}, {1, -2, -5, []int64{5}}, {5, 3, -2, nil}} {
		if got := Fails(c.a, c.b, c.c); !slices.Equal(got, c.want) {
			t.Errorf("%v: %v", c, got)
		}
	}
}
