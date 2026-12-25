package quadratic

import (
	"reflect"
	"slices"
	"testing"
)

func isPrime(n int64) bool {
	if n < 2 {
		return false
	}
	for p := int64(2); p*p <= n; p++ {
		if n%p == 0 {
			return false
		}
	}
	return true
}

func fundamentals(lo, hi int64) []int64 {
	var ds []int64
	for d := lo; d <= hi; d++ {
		if Fundamental(d) {
			ds = append(ds, d)
		}
	}
	return ds
}

func TestFundamental(t *testing.T) {
	want := []int64{-20, -19, -15, -11, -8, -7, -4, -3, 5, 8, 12, 13, 17}
	if got := fundamentals(-20, 20); !slices.Equal(got, want) {
		t.Errorf("got %v, want %v", got, want)
	}
	if got := len(fundamentals(-9999, -1)); got != 3043 {
		t.Errorf("%d fundamental discriminants between -10000 and 0", got)
	}
	if got := len(fundamentals(-999, -1)); got != 305 {
		t.Errorf("%d fundamental discriminants between -1000 and 0", got)
	}
	if got := len(fundamentals(1, 999)); got != 302 {
		t.Errorf("%d fundamental discriminants between 0 and 1000", got)
	}
}

func TestPrimeDiscriminants(t *testing.T) {
	for d, want := range map[int64][]int64{
		-20: {5, -4}, -23: {-23}, -56: {-7, 8}, -84: {-3, -7, -4}, 40: {5, 8},
		12: {-3, -4}, -104: {13, -8}, -5460: {-3, 5, -7, 13, -4}, 60: {-3, 5, -4},
	} {
		if got := PrimeDiscriminants(d); !slices.Equal(got, want) {
			t.Errorf("d = %d: got %v, want %v", d, got, want)
		}
	}
}

// Chi must tell how each prime splits: count the roots of the minimal
// polynomial of w modulo p.
func TestChi(t *testing.T) {
	for _, d := range fundamentals(-300, 300) {
		for p := int64(2); p < 60; p++ {
			if !isPrime(p) {
				continue
			}
			roots := 0
			e := mod(d, 2)
			for x := range p { // x^2 - e x + (e - d)/4
				if mod(x*x-e*x+(e-d)/4, p) == 0 {
					roots++
				}
			}
			if Chi(d, p) != roots-1 {
				t.Errorf("chi_%d(%d) = %d, but %d roots", d, p, Chi(d, p), roots)
			}
		}
		for n := int64(1); n < 40; n++ {
			if Chi(d, n) != Chi(d, n+abs(d)) {
				t.Errorf("chi_%d has not the period |d| at %d", d, n)
			}
		}
	}
	var plus []int64
	for n := int64(1); n < 23; n++ {
		if Chi(-23, n) == 1 {
			plus = append(plus, n)
		}
	}
	if want := []int64{1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18}; !slices.Equal(plus, want) {
		t.Errorf("chi_-23 is 1 on %v", plus)
	}
}

func TestClassNumbers(t *testing.T) {
	for d, h := range map[int64]int{
		-3: 1, -4: 1, -19: 1, -20: 2, -23: 3, -24: 2, -39: 4, -47: 5, -56: 4, -71: 7,
		-43: 1, -67: 1, -84: 4, -104: 6, -163: 1, -5460: 16,
		5: 1, 8: 1, 12: 1, 24: 1, 40: 2, 60: 2, 229: 3,
	} {
		if got := ClassNumber(d); got != h {
			t.Errorf("h(%d) = %d, want %d", d, got, h)
		}
	}
	want := []Form{{1, 1, 6}, {2, -1, 3}, {2, 1, 3}}
	if got := Reduced(-23); !slices.Equal(got, want) {
		t.Errorf("reduced forms of -23: %v", got)
	}
	want = []Form{{1, 1, 10}, {2, -1, 5}, {2, 1, 5}, {3, 3, 4}}
	if got := Reduced(-39); !slices.Equal(got, want) {
		t.Errorf("reduced forms of -39: %v", got)
	}
	if got := Reduce(Form{7, 11, 5}); got != (Form{1, 1, 5}) {
		t.Errorf("7x^2 + 11xy + 5y^2 reduces to %v", got)
	}
}

func TestLists(t *testing.T) {
	var one, two []int64
	var top, topAt int64
	sum, three := 0, 0
	for _, d := range fundamentals(-9999, -1) {
		h := ClassNumber(d)
		sum += h
		switch h {
		case 1:
			one = append(one, d)
		case 2:
			two = append(two, d)
		case 3:
			three++
		}
		if int64(h) > top {
			top, topAt = int64(h), d
		}
	}
	if want := []int64{-163, -67, -43, -19, -11, -8, -7, -4, -3}; !slices.Equal(one, want) {
		t.Errorf("class number 1: %v", one)
	}
	if len(two) != 18 || two[0] != -427 {
		t.Errorf("class number 2: %v", two)
	}
	if top != 139 || topAt != -9239 || sum != 93501 || three != 16 {
		t.Errorf("largest %d at %d, sum %d, class number 3 for %d", top, topAt, sum, three)
	}
	top = 0
	for _, d := range fundamentals(-999, -1) {
		if h := int64(ClassNumber(d)); h > top {
			top, topAt = h, d
		}
	}
	if top != 36 || topAt != -959 {
		t.Errorf("largest up to 1000: %d at %d", top, topAt)
	}
	n := 0
	for _, d := range fundamentals(1, 999) {
		if ClassNumber(d) == 1 {
			n++
		}
	}
	if n != 176 {
		t.Errorf("%d real fields with d < 1000 have class number 1", n)
	}
}

func TestCompose(t *testing.T) {
	for _, d := range []int64{-23, -47, -56, -84, -104, -5460} {
		fs := Reduced(d)
		mul := func(f, g Form) Form { return Reduce(Compose(f, g)) }
		for _, f := range fs {
			if mul(fs[0], f) != f || mul(f, Form{f.A, -f.B, f.C}) != fs[0] {
				t.Errorf("d = %d: identity or inverse fails at %v", d, f)
			}
			for _, g := range fs {
				if mul(f, g) != mul(g, f) {
					t.Errorf("d = %d: %v and %v do not commute", d, f, g)
				}
				if d == -5460 {
					continue
				}
				for _, h := range fs {
					if mul(mul(f, g), h) != mul(f, mul(g, h)) {
						t.Errorf("d = %d: not associative at %v, %v, %v", d, f, g, h)
					}
				}
			}
			if d == -5460 && mul(f, f) != fs[0] {
				t.Errorf("%v has order more than 2", f)
			}
		}
	}
	a := Form{2, 1, 3}
	if got := Compose(a, a); got != (Form{4, 5, 3}) || Reduce(got) != (Form{2, -1, 3}) {
		t.Errorf("square of %v: %v", a, got)
	}
	b := Form{3, 2, 5}
	if got := Compose(b, b); got != (Form{9, 14, 7}) || Reduce(got) != (Form{2, 0, 7}) {
		t.Errorf("square of %v: %v", b, got)
	}
}

func TestCycles(t *testing.T) {
	want := [][]Form{
		{{2, 4, -3}, {-3, 2, 3}, {3, 4, -2}, {-2, 4, 3}, {3, 2, -3}, {-3, 4, 2}},
		{{1, 6, -1}, {-1, 6, 1}},
	}
	got := Cycles(40)
	if len(got) != 2 || len(got[0]) != 6 || len(got[1]) != 2 {
		t.Fatalf("cycles of 40: %v", got)
	}
	i := slices.Index(got[0], want[0][0])
	if i < 0 || !reflect.DeepEqual(slices.Concat(got[0][i:], got[0][:i]), want[0]) {
		t.Errorf("long cycle of 40: %v", got[0])
	}
	if !reflect.DeepEqual(got[1], want[1]) {
		t.Errorf("short cycle of 40: %v", got[1])
	}
	for d, n := range map[int64]int{5: 1, 8: 1, 12: 2, 21: 2, 24: 2, 40: 2, 60: 4, 229: 3} {
		if got := len(Cycles(d)); got != n {
			t.Errorf("d = %d has %d cycles, want %d", d, got, n)
		}
	}
}

func TestUnits(t *testing.T) {
	for d, want := range map[int64][3]int64{
		5: {1, 1, -1}, 8: {2, 1, -1}, 12: {4, 1, 1}, 13: {3, 1, -1}, 24: {10, 2, 1}, 40: {6, 1, -1},
		60: {8, 1, 1}, 61: {39, 5, -1}, 229: {15, 1, -1},
	} {
		x, y, s := Unit(d)
		if [3]int64{x, y, s} != want {
			t.Errorf("d = %d: (%d, %d, %d)", d, x, y, s)
		}
		if NegativeUnit(d) != (s == -1) {
			t.Errorf("d = %d: the cycle and the unit disagree", d)
		}
	}
	// ((39 + 5 sqrt 61)/2)^3 = 29718 + 3805 sqrt 61
	x, y := int64(39), int64(5)
	for range 2 {
		x, y = (39*x+61*5*y)/2, (39*y+5*x)/2
	}
	if x != 2*29718 || y != 2*3805 {
		t.Errorf("cube: %d, %d", x, y)
	}
}

func TestGenus(t *testing.T) {
	for _, d := range fundamentals(-2000, -5) {
		count := map[string]int{}
		fs := Reduced(d)
		two := 0
		for _, f := range fs {
			key := ""
			prod := 1
			for _, v := range Genus(f) {
				key += string(rune('b' + v))
				prod *= v
			}
			if prod != 1 {
				t.Errorf("%v: product of the characters is -1", f)
			}
			count[key]++
			if Reduce(Compose(f, f)) == fs[0] {
				two++
			}
		}
		n := 1 << (len(PrimeDiscriminants(d)) - 1)
		if len(count) != n || two != n {
			t.Errorf("d = %d: %d genera, %d ambiguous classes, want %d", d, len(count), two, n)
		}
		for _, c := range count {
			if c*n != len(fs) {
				t.Errorf("d = %d: genera of different sizes", d)
			}
		}
	}
}

func TestRepresentedPrimes(t *testing.T) {
	first := map[int64][2]int64{ // the least primes x^2 + 14y^2 and 2x^2 + 7y^2
		1: {281, 113}, 9: {233, 401}, 15: {127, 71}, 23: {23, 79}, 25: {137, 193}, 39: {151, 263},
	}
	for p := int64(3); p < 3000; p++ {
		if !isPrime(p) {
			continue
		}
		if r := p % 20; p != 5 {
			if Represents(Form{1, 0, 5}, p) != (r == 1 || r == 9) ||
				Represents(Form{2, 2, 3}, p) != (r == 3 || r == 7) {
				t.Errorf("p = %d for d = -20", p)
			}
		}
		if r := p % 24; p != 3 {
			if Represents(Form{1, 0, 6}, p) != (r == 1 || r == 7) {
				t.Errorf("p = %d for d = -24", p)
			}
		}
		if p == 7 {
			continue
		}
		one, two := Represents(Form{1, 0, 14}, p), Represents(Form{2, 0, 7}, p)
		f, ok := first[p%56]
		if ok != (one || two) || one && two {
			t.Errorf("p = %d for d = -56", p)
		}
		if one && p < f[0] || two && p < f[1] || p == f[0] && !one || p == f[1] && !two {
			t.Errorf("p = %d is a smaller prime in its class", p)
		}
		root := false
		for x := range p {
			root = root || mod((x*x+1)*(x*x+1)-8, p) == 0
		}
		if one != (jacobi(-14, p) == 1 && root) {
			t.Errorf("p = %d: the polynomial for x^2 + 14y^2 fails", p)
		}
	}
}

func TestEuler(t *testing.T) {
	var qs []int64
	for q := int64(2); q < 2000; q++ {
		if !Fundamental(1 - 4*q) {
			continue
		}
		all := true
		for n := int64(0); n <= q-2; n++ {
			all = all && isPrime(n*n+n+q)
		}
		if all != (ClassNumber(1-4*q) == 1) {
			t.Errorf("q = %d", q)
		}
		if all {
			qs = append(qs, q)
		}
	}
	if want := []int64{2, 3, 5, 11, 17, 41}; !slices.Equal(qs, want) {
		t.Errorf("got %v", qs)
	}
}
