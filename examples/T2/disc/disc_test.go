package disc

import (
	"math/big"
	"slices"
	"testing"
)

func full(K *Field) ([]Elem, int64, int64) {
	d0 := K.Discriminant(K.Powers())
	w, d := K.IntegralBasis(SquarePrimes(d0))
	return w, d0.Int64(), d.Int64()
}

// fields holds a polynomial, the discriminant of 1, a, ..., and that of the
// field.
var fields = []struct {
	f     []int64
	d0, d int64
}{
	{[]int64{1, 0}, -4, -4},
	{[]int64{-5, 0}, 20, 5},
	{[]int64{-75, 0}, 300, 12},
	{[]int64{-2, 0, 0}, -108, -108},
	{[]int64{-10, 0, 0}, -2700, -300},
	{[]int64{-12, 0, 0}, -3888, -972},
	{[]int64{-28, 0, 0}, -21168, -588},
	{[]int64{-1, -1, 0}, -23, -23},
	{[]int64{-2, -1, 0}, -104, -104},
	{[]int64{-4, -1, 0}, -428, -107},
	{[]int64{1, -3, 0}, 81, 81},
	{[]int64{-8, -2, -1}, -2012, -503},
	{[]int64{-1, -1, 0, 0}, -283, -283},
	{[]int64{-1, -1, 0, 0, 0}, 2869, 2869},
	{[]int64{1, 0, -10, 0}, 147456, 2304},      // sqrt 2 + sqrt 3
	{[]int64{36, 0, -8, 0}, 3686400, 400},      // i + sqrt 5
	{[]int64{16, 0, -4, 0}, 589824, 144},       // i + sqrt 3
	{[]int64{64, 0, -36, 0}, 1107558400, 4225}, // sqrt 5 + sqrt 13
	{[]int64{1, 0, 3, 0}, 400, 400},            // i (1 + sqrt 5)/2
	{[]int64{1, 1, 1, 1}, 125, 125},
	{[]int64{1, 0, 0, 1, 0, 0}, -19683, -19683},
}

func TestFields(t *testing.T) {
	for _, c := range fields {
		K := New(c.f...)
		w, d0, d := full(K)
		if d0 != c.d0 || d != c.d {
			t.Errorf("%v: got %d and %d, want %d and %d", c.f, d0, d, c.d0, c.d)
		}
		if K.Discriminant(w).Int64() != d {
			t.Errorf("%v: the basis does not have the discriminant %d", c.f, d)
		}
		for _, x := range w {
			for _, y := range w {
				if !K.IsInteger(K.Mul(x, y)) {
					t.Errorf("%v: a product of basis elements is no integer", c.f)
				}
			}
		}
	}
}

// TestZeta7 checks the discriminant of the powers of a 7th root of unity.
// By the lemma on Eisenstein polynomials no search is necessary at 7.
func TestZeta7(t *testing.T) {
	K := New(1, 1, 1, 1, 1, 1)
	if d := K.Discriminant(K.Powers()); d.Int64() != -16807 {
		t.Errorf("got %v, want -16807", d)
	}
}

// inside reports whether every x in v is an integer combination of w. The
// coordinates of x solve the system with the trace matrix of w, by Cramer.
func inside(K *Field, v, w []Elem) bool {
	d := K.Discriminant(w)
	for _, x := range v {
		for k := range w {
			m := make([][]*big.Int, len(w))
			for i := range w {
				for j := range w {
					y := w[j]
					if j == k {
						y = x
					}
					m[i] = append(m[i], K.Trace(K.Mul(w[i], y)).Num())
				}
			}
			if new(big.Int).Rem(Det(m), d).Sign() != 0 {
				return false
			}
		}
	}
	return true
}

// TestOrder checks that the lattice found does not depend on the order of
// the primes.
func TestOrder(t *testing.T) {
	for _, c := range fields {
		K := New(c.f...)
		ps := SquarePrimes(K.Discriminant(K.Powers()))
		if len(ps) < 2 {
			continue
		}
		v, d := K.IntegralBasis(ps)
		slices.Reverse(ps)
		w, e := K.IntegralBasis(ps)
		if d.Cmp(e) != 0 || !inside(K, v, w) || !inside(K, w, v) {
			t.Errorf("%v: the order of %v changes the result", c.f, ps)
		}
	}
	K := New(-28, 0, 0)
	if ps := SquarePrimes(big.NewInt(-21168)); !slices.Equal(ps, []int64{2, 3, 7}) {
		t.Errorf("got the primes %v", ps)
	}
	if v, _ := K.IntegralBasis([]int64{2}); inside(K, K.Powers(), v) == inside(K, v, K.Powers()) {
		t.Error("the lattice did not grow at 2")
	}
}

func elem(den int64, c ...int64) Elem {
	var z Elem
	for _, x := range c {
		z = append(z, big.NewRat(x, den))
	}
	return z
}

// TestCharPoly checks the polynomials of the elements named in the text.
func TestCharPoly(t *testing.T) {
	cases := []struct {
		K    *Field
		z    Elem
		want []int64
	}{
		{New(-10, 0, 0), elem(3, 1, 1, 1), []int64{-1, -3, -3}},
		{New(-8, -2, -1), elem(2, 0, 1, 1), []int64{-3, -10, -8}},
		{New(-2, 0, 0), elem(1, 1, 1, 0), []int64{-3, 3, -3}},
		{New(1, -3, 0), elem(1, -2, 0, 1), []int64{0, -3, 1}},
	}
	for _, c := range cases {
		for i, x := range c.K.CharPoly(c.z) {
			if x.Cmp(big.NewRat(c.want[i], 1)) != 0 {
				t.Errorf("%v: got %v, want %v", c.z, c.K.CharPoly(c.z), c.want)
			}
		}
	}
	// trace 0 and norm 1, and still no integer
	if K := New(-8, 2, 0); K.IsInteger(elem(2, 0, 1, 0)) {
		t.Error("the root of x^3 + x/2 - 1 is no integer")
	}
}

// TestOpening counts the integers r + s a + t a^2 for a = cbrt m, with 3 r,
// 3 m s and 3 m t among 0, 1, ..., as in the first section.
func TestOpening(t *testing.T) {
	for _, c := range []struct{ m, tests, integers int64 }{{2, 108, 1}, {10, 2700, 3}} {
		K := New(-c.m, 0, 0)
		var tests, integers int64
		for r := range int64(3) {
			for s := range 3 * c.m {
				for u := range 3 * c.m {
					tests++
					if K.IsInteger(Elem{big.NewRat(r, 3), big.NewRat(s, 3*c.m), big.NewRat(u, 3*c.m)}) {
						integers++
					}
				}
			}
		}
		if tests != c.tests || integers != c.integers {
			t.Errorf("m = %d: %d integers in %d tests", c.m, integers, tests)
		}
	}
}

// TestPureCubic checks the formula for the discriminant of Q(cbrt m) for
// every cube-free m from 2 to 50.
func TestPureCubic(t *testing.T) {
	for m := int64(2); m <= 50; m++ {
		if m%8 == 0 || m%27 == 0 {
			continue
		}
		k := int64(1)
		for _, p := range []int64{2, 3, 5, 7} {
			if m%(p*p) == 0 {
				k *= p
			}
		}
		h := m / (k * k)
		want := -27 * h * h * k * k
		if r := m % 9; r == 1 || r == 8 {
			want /= 9
		}
		if _, _, d := full(New(-m, 0, 0)); d != want {
			t.Errorf("m = %d: got %d, want %d", m, d, want)
		}
	}
}

// TestCubics is the table of all cubic fields x^3 + a x + b with |a| and |b|
// at most 5.
func TestCubics(t *testing.T) {
	index := map[int64]int{}
	discs := map[int64]bool{}
	for a := int64(-5); a <= 5; a++ {
	next:
		for b := int64(-5); b <= 5; b++ {
			for r := int64(-5); r <= 5; r++ {
				if r*r*r+a*r+b == 0 {
					continue next // a root in Q
				}
			}
			_, d0, d := full(New(b, a, 0))
			if d0 != -4*a*a*a-27*b*b {
				t.Errorf("a = %d, b = %d: got %d", a, b, d0)
			}
			index[d0/d]++
			discs[d] = true
		}
	}
	if index[1] != 74 || index[4] != 12 || index[9] != 2 || len(index) != 3 || len(discs) != 42 {
		t.Errorf("got the squares of the indexes %v and %d discriminants", index, len(discs))
	}
}
