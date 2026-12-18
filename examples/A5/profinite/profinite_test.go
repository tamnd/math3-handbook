package profinite

import (
	"slices"
	"testing"
)

// The family Odd of the chapter: its values at the levels of the text, and
// its compatibility up to level 360.
func TestOdd(t *testing.T) {
	want := map[int]int{1: 0, 2: 0, 3: 1, 4: 0, 5: 1, 6: 4, 8: 0, 10: 6, 12: 4, 15: 1, 20: 16, 24: 16, 60: 16}
	for n, a := range want {
		if Odd(n) != a {
			t.Errorf("Odd(%d) = %d, want %d", n, Odd(n), a)
		}
	}
	if !Compatible(Odd, 360) {
		t.Error("Odd is not compatible")
	}
	if !Compatible(Power(7), 200) || !Compatible(Power(-1), 200) {
		t.Error("an integer family is not compatible")
	}
	bad := func(n int) int { return Mod(n-1, n) * Mod(n, 2) }
	if Compatible(bad, 12) {
		t.Error("a family that is not compatible passes")
	}
	// Odd is an idempotent: Odd(n)^2 = Odd(n) mod n at each level.
	for n := 1; n <= 200; n++ {
		if Odd(n)*Odd(n)%n != Odd(n) {
			t.Errorf("Odd(%d)^2 != Odd(%d)", n, n)
		}
	}
}

// The powers of the Frobenius that agree with Odd on finitely many levels,
// and the failure for all levels at once.
func TestMatch(t *testing.T) {
	cases := []struct {
		levels []int
		k, L   int
	}{
		{[]int{4, 3}, 4, 12},
		{[]int{4, 3, 5}, 16, 60},
		{[]int{8, 3, 5, 7}, 736, 840},
		{[]int{16, 9, 5, 7}, 4096, 5040},
		{[]int{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15}, 135136, 360360},
	}
	for _, c := range cases {
		k, L := Match(Odd, c.levels)
		if k != c.k || L != c.L {
			t.Errorf("Match(%v) = %d, %d, want %d, %d", c.levels, k, L, c.k, c.L)
		}
	}
	// k must be 0 mod 2^e and 1 mod 3, so k >= 2^e: no integer works for all e.
	for e := 1; e <= 10; e++ {
		k, _ := Match(Odd, []int{1 << e, 3})
		if k < 1<<e || k%(1<<e) != 0 || k%3 != 1 {
			t.Errorf("e = %d: k = %d", e, k)
		}
	}
}

// Counting irreducible polynomials confirms one field F_(p^n) of each degree.
func TestCount(t *testing.T) {
	want := map[[2]int]int{{2, 1}: 2, {2, 2}: 1, {2, 3}: 2, {2, 4}: 3, {2, 5}: 6, {2, 6}: 9, {2, 12}: 335,
		{3, 1}: 3, {3, 2}: 3, {3, 3}: 8, {3, 4}: 18, {3, 6}: 116, {5, 2}: 10, {5, 3}: 40}
	for pn, c := range want {
		if got := CountIrreducible(pn[0], pn[1]); got != c {
			t.Errorf("CountIrreducible%v = %d, want %d", pn, got, c)
		}
	}
	for _, pn := range [][2]int{{2, 1}, {2, 4}, {2, 6}, {2, 8}, {3, 3}, {3, 4}, {5, 2}, {5, 3}} {
		if b, c := BruteIrreducible(pn[0], pn[1]), CountIrreducible(pn[0], pn[1]); b != c {
			t.Errorf("BruteIrreducible%v = %d, CountIrreducible = %d", pn, b, c)
		}
	}
	// sum over d | n of d N_d = p^n: the roots of x^(p^n) - x.
	for _, p := range []int{2, 3, 5, 7} {
		for n := 1; n <= 8; n++ {
			s, q := 0, 1
			for d := 1; d <= n; d++ {
				if n%d == 0 {
					s += d * CountIrreducible(p, d)
				}
			}
			for i := 0; i < n; i++ {
				q *= p
			}
			if s != q {
				t.Errorf("p = %d, n = %d: %d != %d", p, n, s, q)
			}
		}
	}
}

// The Frobenius has order n modulo an irreducible polynomial of degree n.
func TestFrobOrder(t *testing.T) {
	cases := []struct {
		m    []int
		p, k int
	}{
		{[]int{1, 1, 1}, 2, 2},             // x^2 + x + 1 over F_2
		{[]int{1, 1, 0, 1}, 2, 3},          // x^3 + x + 1
		{[]int{1, 1, 0, 0, 1}, 2, 4},       // x^4 + x + 1
		{[]int{1, 0, 1, 0, 0, 1}, 2, 5},    // x^5 + x^2 + 1
		{[]int{1, 1, 0, 0, 0, 0, 1}, 2, 6}, // x^6 + x + 1
		{[]int{1, 0, 1}, 3, 2},             // x^2 + 1 over F_3
		{[]int{1, 2, 0, 1}, 3, 3},          // x^3 + 2x + 1
		{[]int{2, 0, 1}, 5, 2},             // x^2 + 2 over F_5
	}
	for _, c := range cases {
		if got := FrobOrder(c.m, c.p); got != c.k {
			t.Errorf("FrobOrder(%v, %d) = %d, want %d", c.m, c.p, got, c.k)
		}
	}
	// x^2 + 1 over F_5 splits: (x - 2)(x - 3), and the Frobenius fixes x.
	if FrobOrder([]int{1, 0, 1}, 5) != 1 {
		t.Error("x^2 + 1 over F_5")
	}
}

// The structure of (Z/p^k)^x of the section on cyclotomic towers.
func TestUnits(t *testing.T) {
	q := 1
	for k := 1; k <= 8; k++ {
		q *= 3
		if Order(2, q) != 2*q/3 {
			t.Errorf("2 does not generate (Z/3^%d)^x", k)
		}
	}
	for k := 3; k <= 16; k++ {
		m := 1 << k
		if Order(5, m) != m/4 {
			t.Errorf("order of 5 mod 2^%d", k)
		}
		x := 1
		for j := 0; j < m/4; j++ {
			if x == m-1 {
				t.Errorf("-1 is a power of 5 mod 2^%d", k)
			}
			x = x * 5 % m
		}
	}
	// 1 + 3 = 4 has order 3^(k-1) mod 3^k: it generates 1 + 3Z_3 at each level.
	q = 3
	for k := 2; k <= 8; k++ {
		q *= 3
		if Order(4, q) != q/3 {
			t.Errorf("order of 4 mod 3^%d", k)
		}
	}
	// the 2-adic integer 1/3 and the 2-adic integer -1.
	if got := Inverses(3, 2, 6); !slices.Equal(got, []int{1, 3, 3, 11, 11, 43}) {
		t.Errorf("1/3 in Z_2: %v", got)
	}
	if got := Inverses(-1, 2, 4); !slices.Equal(got, []int{1, 3, 7, 15}) {
		t.Errorf("-1 in Z_2: %v", got)
	}
	// the degrees of Q(cos 2pi/3^k), phi(3^k)/2 = 3^(k-1).
	if Order(-1, 9) != 2 || Order(2, 27) != 18 {
		t.Error("small orders")
	}
}

// The index-2 subgroups of (Z/2)^n are 2^n - 1 in number, one for each
// quadratic subfield Q(sqrt d) of Q(sqrt 2, sqrt 3, ...) with n primes.
func TestIndexTwo(t *testing.T) {
	for n := 1; n <= 4; n++ {
		N := 1 << n
		count := 0
		for s := 0; s < 1<<N; s++ { // s is a subset of (Z/2)^n, as a bit mask
			size, closed := 0, true
			for a := 0; a < N && closed; a++ {
				if s>>a&1 == 0 {
					continue
				}
				size++
				for b := 0; b < N; b++ {
					if s>>b&1 == 1 && s>>(a^b)&1 == 0 {
						closed = false
						break
					}
				}
			}
			if closed && s&1 == 1 && size == N/2 {
				count++
			}
		}
		if count != N-1 {
			t.Errorf("n = %d: %d subgroups of index 2", n, count)
		}
	}
	// the sign of sqrt 6 and sqrt 30 under eps = (-1, -1, +1) on 2, 3, 5.
	eps := map[int]int{2: -1, 3: -1, 5: 1}
	if Sign(6, eps) != 1 || Sign(30, eps) != 1 || Sign(10, eps) != -1 || Sign(15, eps) != -1 {
		t.Error("signs")
	}
}
