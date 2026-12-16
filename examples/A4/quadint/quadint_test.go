package quadint

import (
	"math/rand"
	"testing"
)

func TestNewPanicsOnSquares(t *testing.T) {
	for _, d := range []int64{0, 1, 4, 9, 144} {
		func() {
			defer func() {
				if recover() == nil {
					t.Errorf("New(%d) did not panic", d)
				}
			}()
			New(d)
		}()
	}
	for _, d := range []int64{-5, -1, 2, 3, 13} {
		New(d)
	}
}

func TestIsqrt(t *testing.T) {
	for n := int64(0); n < 100000; n++ {
		r := isqrt(n)
		if r*r > n || (r+1)*(r+1) <= n {
			t.Fatalf("isqrt(%d) = %d", n, r)
		}
	}
	big := int64(3037000499) // the largest r with r*r < 2^63
	if isqrt(big*big) != big || isqrt(big*big-1) != big-1 {
		t.Fatal("isqrt fails near 2^63")
	}
}

// The norm is multiplicative, and conjugation is a ring homomorphism.
func TestNormMultiplicative(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for _, d := range []int64{-5, -3, -2, -1, 2, 3, 5, 7, 13} {
		r := New(d)
		for k := 0; k < 2000; k++ {
			x := Elem{rng.Int63n(2001) - 1000, rng.Int63n(2001) - 1000}
			y := Elem{rng.Int63n(2001) - 1000, rng.Int63n(2001) - 1000}
			if r.Norm(r.Mul(x, y)) != r.Norm(x)*r.Norm(y) {
				t.Fatalf("d = %d: N(%v %v) is not N(x)N(y)", d, x, y)
			}
			if r.Conj(r.Mul(x, y)) != r.Mul(r.Conj(x), r.Conj(y)) {
				t.Fatalf("d = %d: conjugation does not respect %v %v", d, x, y)
			}
			if r.Norm(x) != r.Mul(x, r.Conj(x)).A || r.Mul(x, r.Conj(x)).B != 0 {
				t.Fatalf("d = %d: x Conj(x) is not N(x) for %v", d, x)
			}
		}
	}
}

func TestDiv(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for _, d := range []int64{-5, -1, 2, 6} {
		r := New(d)
		for k := 0; k < 2000; k++ {
			y := Elem{rng.Int63n(41) - 20, rng.Int63n(41) - 20}
			q := Elem{rng.Int63n(41) - 20, rng.Int63n(41) - 20}
			if y == (Elem{}) {
				continue
			}
			got, ok := r.Div(r.Mul(q, y), y)
			if !ok || got != q {
				t.Fatalf("d = %d: Div(%v * %v, %v) = %v, %v", d, q, y, y, got, ok)
			}
		}
	}
	r := New(-5)
	if _, ok := r.Div(Int(6), Elem{2, 1}); ok {
		t.Error("2 + √-5 divides 6")
	}
	if q, ok := r.Div(Int(6), Elem{1, 1}); !ok || q != (Elem{1, -1}) {
		t.Errorf("6 / (1 + √-5) = %v, %v", q, ok)
	}
}

func TestString(t *testing.T) {
	r := New(-5)
	cases := map[Elem]string{
		{2, 0}: "2", {0, 1}: "√-5", {0, -1}: "-√-5", {1, -1}: "1 - √-5",
		{-3, 2}: "-3 + 2√-5", {0, 0}: "0",
	}
	for x, want := range cases {
		if got := r.String(x); got != want {
			t.Errorf("String(%v) = %q, want %q", x, got, want)
		}
	}
	if got := New(-1).String(Elem{1, -2}); got != "1 - 2i" {
		t.Errorf("String in Z[i] = %q", got)
	}
}

// The units of Z[√2] with |b| <= 10^6 are the 66 elements ±(1 + √2)^n with
// |n| <= 16, and the least unit greater than 1 is 1 + √2.
func TestUnitsSqrt2(t *testing.T) {
	r := New(2)
	units := r.Units(1000000)
	eps := Elem{1, 1}
	want := map[Elem]bool{}
	p := Int(1)
	for n := 0; n <= 16; n++ {
		q, _ := r.Inverse(p)
		for _, u := range []Elem{p, r.Neg(p), q, r.Neg(q)} {
			want[u] = true
		}
		p = r.Mul(p, eps)
	}
	if len(units) != 66 || len(want) != 66 {
		t.Fatalf("found %d units, expected %d", len(units), len(want))
	}
	for _, u := range units {
		if !want[u] || !r.IsUnit(u) {
			t.Fatalf("%v is not ±(1 + √2)^n", u)
		}
	}
	if p.B <= 1000000 {
		t.Fatalf("(1 + √2)^17 = %v is inside the bound", p)
	}
	if u, ok := r.FundamentalUnit(10); !ok || u != eps {
		t.Fatalf("fundamental unit of Z[√2] = %v", u)
	}
}

func TestFundamentalUnits(t *testing.T) {
	want := map[int64]Elem{2: {1, 1}, 3: {2, 1}, 5: {2, 1}, 6: {5, 2}, 7: {8, 3}, 13: {18, 5}, 61: {29718, 3805}}
	for d, e := range want {
		r := New(d)
		u, ok := r.FundamentalUnit(10000)
		if !ok || u != e {
			t.Errorf("d = %d: fundamental unit %v, want %v", d, u, e)
		}
		// Every unit up to the bound is ± a power of the fundamental unit.
		pows := map[Elem]bool{}
		p := Int(1)
		for p.B <= 100000 {
			q, _ := r.Inverse(p)
			for _, v := range []Elem{p, r.Neg(p), q, r.Neg(q)} {
				pows[v] = true
			}
			p = r.Mul(p, u)
		}
		for _, v := range r.Units(100000) {
			if !pows[v] {
				t.Errorf("d = %d: unit %v is not ± a power of %v", d, v, u)
			}
		}
	}
	// 1766319049 + 226153980√61 is the least solution of x² - 61y² = 1: the
	// square of the unit 29718 + 3805√61 of norm -1.
	r := New(61)
	sq := r.Mul(Elem{29718, 3805}, Elem{29718, 3805})
	if sq != (Elem{1766319049, 226153980}) || r.Norm(sq) != 1 {
		t.Errorf("(29718 + 3805√61)² = %v", sq)
	}
}

func TestUnitsImaginary(t *testing.T) {
	if got := New(-1).Units(100); len(got) != 4 {
		t.Errorf("Z[i] has units %v", got)
	}
	for _, d := range []int64{-2, -3, -5, -7} {
		if got := New(d).Units(100); len(got) != 2 {
			t.Errorf("d = %d: units %v", d, got)
		}
	}
}

func TestOfNorm(t *testing.T) {
	r := New(-5)
	count := map[int64]int{1: 2, 2: 0, 3: 0, 4: 2, 5: 2, 6: 4, 7: 0, 9: 6}
	for n, c := range count {
		if got := r.OfNorm(n); len(got) != c {
			t.Errorf("Z[√-5] has %d elements of norm %d, want %d: %v", len(got), n, c, got)
		}
	}
	for _, x := range New(-1).OfNorm(25) {
		if New(-1).Norm(x) != 25 {
			t.Errorf("%v has norm %d", x, New(-1).Norm(x))
		}
	}
	if got := New(-1).OfNorm(25); len(got) != 12 {
		t.Errorf("Z[i] has %d elements of norm 25", len(got))
	}
}

// 6 = 2 * 3 = (1 + √-5)(1 - √-5) in Z[√-5], and these are all the
// factorizations of 6 into two non-units.
func TestFactorSix(t *testing.T) {
	r := New(-5)
	got := r.Factorizations(Int(6))
	want := [][2]Elem{{{2, 0}, {3, 0}}, {{1, 1}, {1, -1}}}
	if len(got) != 2 {
		t.Fatalf("factorizations of 6: %v", got)
	}
	for i := range want {
		if got[i] != want[i] {
			t.Errorf("factorization %d: %v, want %v", i, got[i], want[i])
		}
	}
	nine := r.Factorizations(Int(9))
	if len(nine) != 2 || nine[0] != [2]Elem{{3, 0}, {3, 0}} || nine[1] != [2]Elem{{2, 1}, {2, -1}} {
		t.Errorf("factorizations of 9: %v", nine)
	}
	for _, x := range []Elem{{2, 0}, {3, 0}, {1, 1}, {2, 1}} {
		if f := r.Factorizations(x); len(f) != 0 {
			t.Errorf("%s factors as %v", r.String(x), f)
		}
	}
}

// In every pair, the product is x and both factors are non-units.
func TestFactorProducts(t *testing.T) {
	for _, d := range []int64{-1, -2, -5, -6} {
		r := New(d)
		for a := int64(-12); a <= 12; a++ {
			for b := int64(-6); b <= 6; b++ {
				x := Elem{a, b}
				if x == (Elem{}) {
					continue
				}
				for _, f := range r.Factorizations(x) {
					if r.Mul(f[0], f[1]) != x || r.IsUnit(f[0]) || r.IsUnit(f[1]) {
						t.Fatalf("d = %d: bad factorization %v of %v", d, f, x)
					}
				}
			}
		}
	}
	// In Z[i], 5 = (2 + i)(2 - i) is the only factorization up to units.
	g := New(-1)
	if f := g.Factorizations(Int(5)); len(f) != 1 || f[0] != [2]Elem{{2, 1}, {2, -1}} {
		t.Errorf("factorizations of 5 in Z[i]: %v", f)
	}
}

func TestCanon(t *testing.T) {
	g := New(-1)
	x := Elem{2, 1}
	for k := 0; k < 4; k++ {
		if g.Canon(x) != (Elem{2, 1}) {
			t.Errorf("Canon(%v) = %v", x, g.Canon(x))
		}
		x = g.Mul(x, Elem{0, 1})
	}
	r := New(-5)
	if r.Canon(Elem{-1, 1}) != (Elem{1, -1}) || r.Canon(Elem{0, -1}) != (Elem{0, 1}) {
		t.Error("Canon in Z[√-5]")
	}
}
