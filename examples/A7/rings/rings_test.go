package rings

import (
	"reflect"
	"testing"
)

// The numbers printed on the page "The rings of this book".

func TestZ12(t *testing.T) {
	if got := PrimeFactors(12); !reflect.DeepEqual(got, []int{2, 3}) {
		t.Errorf("primes of Z/12: %v", got)
	}
	if got := PrimePowers(12); !reflect.DeepEqual(got, []int{4, 3}) {
		t.Errorf("Z/12 as a product: %v", got)
	}
	if got := Units(12); !reflect.DeepEqual(got, []int{1, 5, 7, 11}) {
		t.Errorf("units of Z/12: %v", got)
	}
	if got := Nilpotents(12); !reflect.DeepEqual(got, []int{0, 6}) {
		t.Errorf("nilpotents of Z/12: %v", got)
	}
	if got := Idempotents(12); !reflect.DeepEqual(got, []int{0, 1, 4, 9}) {
		t.Errorf("idempotents of Z/12: %v", got)
	}
}

func TestZn(t *testing.T) {
	if got := PrimePowers(60); !reflect.DeepEqual(got, []int{4, 3, 5}) {
		t.Errorf("Z/60 as a product: %v", got)
	}
	// Z/n has 2^r idempotents, where r is the number of primes that divide n, and its nilpotents are the multiples
	// of the product of those primes.
	for n := 2; n <= 200; n++ {
		ps := PrimeFactors(n)
		if got := len(Idempotents(n)); got != 1<<len(ps) {
			t.Errorf("Z/%d has %d idempotents, want %d", n, got, 1<<len(ps))
		}
		rad := 1
		for _, p := range ps {
			rad *= p
		}
		if got := len(Nilpotents(n)); got != n/rad {
			t.Errorf("Z/%d has %d nilpotents, want %d", n, got, n/rad)
		}
	}
}

func TestQuadraticRings(t *testing.T) {
	cases := []struct {
		name       string
		b, c       int // the ring Z[x]/(x^2 + bx + c)
		form       NormForm
		disc       int
		units      int
		fibres     map[int][]Point
		classCount int
	}{
		{"Z[i]", 0, 1, NormForm{1, 0, 1}, -4, 4,
			map[int][]Point{2: {{1, true}}, 3: {{-1, false}}, 5: {{2, false}, {3, false}}}, 1},
		{"Z[√-5]", 0, 5, NormForm{1, 0, 5}, -20, 2,
			map[int][]Point{2: {{1, true}}, 3: {{1, false}, {2, false}}, 5: {{0, true}}, 7: {{3, false}, {4, false}}}, 2},
		{"Z[(1+√-3)/2]", -1, 1, NormForm{1, 1, 1}, -3, 6,
			map[int][]Point{2: {{-1, false}}, 3: {{2, true}}, 7: {{3, false}, {5, false}}}, 1},
	}
	for _, tc := range cases {
		if got := len(tc.form.Represent(1)); got != tc.units {
			t.Errorf("%s: %d units, want %d", tc.name, got, tc.units)
		}
		if got := ClassNumber(tc.disc); got != tc.classCount {
			t.Errorf("%s: class number %d, want %d", tc.name, got, tc.classCount)
		}
		for p, want := range tc.fibres {
			if got := Fibre(tc.b, tc.c, p); !reflect.DeepEqual(got, want) {
				t.Errorf("%s: fibre over %d is %v, want %v", tc.name, p, got, want)
			}
		}
	}
}

func TestSixInZSqrtMinus5(t *testing.T) {
	f := NormForm{1, 0, 5}
	// No element has norm 2 or 3, so 2, 3 and 1 ± √-5, of norms 4, 9, 6 and 6, are irreducible.
	if len(f.Represent(2)) != 0 || len(f.Represent(3)) != 0 {
		t.Error("Z[√-5] has an element of norm 2 or 3")
	}
	want := [][2]int{{-1, -1}, {-1, 1}, {1, -1}, {1, 1}}
	if got := f.Represent(6); !reflect.DeepEqual(got, want) {
		t.Errorf("elements of norm 6: %v", got)
	}
}

func TestHilbertFunctions(t *testing.T) {
	x2, xy, xz := Monomial{2, 0}, Monomial{1, 1}, Monomial{1, 0, 1}
	for d := 0; d <= 8; d++ {
		if got := Standard(2, d, nil); got != d+1 {
			t.Errorf("k[x, y] in degree %d: %d", d, got)
		}
		want := 1
		if d == 1 {
			want = 2
		}
		if got := Standard(2, d, []Monomial{x2, xy}); got != want {
			t.Errorf("k[x, y]/(x^2, xy) in degree %d: %d, want %d", d, got, want)
		}
		want = 2
		if d == 0 {
			want = 1
		}
		if got := Standard(2, d, []Monomial{xy}); got != want {
			t.Errorf("k[x, y]/(xy) in degree %d: %d, want %d", d, got, want)
		}
		// The initial ideal of (xz - y^2) in the lexicographic order with x > y > z is (xz).
		if got := Standard(3, d, []Monomial{xz}); got != 2*d+1 {
			t.Errorf("the cone in degree %d: %d, want %d", d, got, 2*d+1)
		}
		if got := TwistedCubicHilbert(d); got != 3*d+1 {
			t.Errorf("the twisted cubic in degree %d: %d, want %d", d, got, 3*d+1)
		}
	}
}

func TestSamuel(t *testing.T) {
	curves := []struct {
		name string
		f    Poly2
		mult int // the length of A/m^n is mult*n - (mult - 1) for the curves here
	}{
		{"node", Poly2{{0, 2}: 1, {3, 0}: -1, {2, 0}: -1}, 2},
		{"cusp", Poly2{{0, 2}: 1, {3, 0}: -1}, 2},
		{"axes", Poly2{{1, 1}: 1}, 2},
		{"parabola", Poly2{{0, 1}: 1, {2, 0}: -1}, 1},
	}
	for _, c := range curves {
		for n := 1; n <= 7; n++ {
			want := c.mult*n - (c.mult - 1)
			if got := SamuelLength(c.f, n); got != want {
				t.Errorf("%s: length %d at n = %d, want %d", c.name, got, n, want)
			}
		}
	}
}

func TestPAdic(t *testing.T) {
	if got := SqrtLifts(-1, 5, 2, 6); !reflect.DeepEqual(got, []int64{2, 7, 57, 182, 2057, 14557}) {
		t.Errorf("square roots of -1 modulo 5^k: %v", got)
	}
	if got := SqrtLifts(2, 7, 3, 3); !reflect.DeepEqual(got, []int64{3, 10, 108}) {
		t.Errorf("square roots of 2 modulo 7^k: %v", got)
	}
}

func TestPowerSeries(t *testing.T) {
	if got := SeriesInverse([]int64{1, -1}, 6); !reflect.DeepEqual(got, []int64{1, 1, 1, 1, 1, 1}) {
		t.Errorf("1/(1 - x): %v", got)
	}
	if got := SeriesInverse([]int64{1, -1, -1}, 8); !reflect.DeepEqual(got, []int64{1, 1, 2, 3, 5, 8, 13, 21}) {
		t.Errorf("1/(1 - x - x^2): %v", got)
	}
}
