package ecfp

import (
	"math"
	"math/rand/v2"
	"testing"
)

// The curve y^2 = x^3 + x + 1 has 9 points over F_5, and a_5 = -3.
func TestNinePoints(t *testing.T) {
	E := Short(1, 1)
	if n := E.Count(5); n != 9 {
		t.Fatalf("#E(F_5) = %d, want 9", n)
	}
	if a := E.Trace(5); a != -3 {
		t.Fatalf("a_5 = %d, want -3", a)
	}
}

// Count agrees with a search over all pairs (x, y), for curves in long form.
func TestCountBySearch(t *testing.T) {
	curves := []Curve{{0, 0, 1, -1, 0}, {1, 0, 0, 0, 1}, {0, 0, 0, -1, 0}, {1, -1, 1, 2, 3}}
	for _, c := range curves {
		for _, p := range Primes(60) {
			if got, want := c.Count(p), c.countSmall(p); got != want {
				t.Errorf("%v over F_%d: Count %d, search %d", c, p, got, want)
			}
		}
	}
}

// The counts of the tables of the chapter, for p <= 23.
func TestCountTables(t *testing.T) {
	minus := map[int64]int64{3: 4, 5: 8, 7: 8, 11: 12, 13: 8, 17: 16, 19: 20, 23: 24}
	plus := map[int64]int64{5: 6, 7: 12, 11: 12, 13: 12, 17: 18, 19: 12, 23: 24}
	for p, n := range minus {
		if got := Short(-1, 0).Count(p); got != n {
			t.Errorf("y^2 = x^3 - x over F_%d: %d points, want %d", p, got, n)
		}
	}
	for p, n := range plus {
		if got := Short(0, 1).Count(p); got != n {
			t.Errorf("y^2 = x^3 + 1 over F_%d: %d points, want %d", p, got, n)
		}
	}
	E37 := Curve{0, 0, 1, -1, 0}
	want := []int64{-2, -3, -2, -1, -5, -2, 0, 0, 2}
	for i, p := range []int64{2, 3, 5, 7, 11, 13, 17, 19, 23} {
		if a := E37.Trace(p); a != want[i] {
			t.Errorf("37a: a_%d = %d, want %d", p, a, want[i])
		}
	}
}

// a_p = 0 for y^2 = x^3 - x when p = 3 mod 4, and for y^2 = x^3 + 1 when
// p = 2 mod 3 (p >= 5).
func TestSupersingular(t *testing.T) {
	for _, p := range Primes(2000)[2:] {
		if p%4 == 3 && Short(-1, 0).Trace(p) != 0 {
			t.Errorf("y^2 = x^3 - x: a_%d != 0", p)
		}
		if p%3 == 2 && Short(0, 1).Trace(p) != 0 {
			t.Errorf("y^2 = x^3 + 1: a_%d != 0", p)
		}
	}
}

// For y^2 = x^3 - x and p = 1 mod 4, a_p = 2A where p = A^2 + B^2, B is
// even and A + B = 1 mod 4.
func TestGauss(t *testing.T) {
	for _, p := range Primes(2000) {
		if p%4 != 1 {
			continue
		}
		a := Short(-1, 0).Trace(p)
		ok := false
		for A := -isqrt(p); A <= isqrt(p); A++ {
			B := isqrt(p - A*A)
			if A*A+B*B == p && B%2 == 0 && mod(A+B, 4) == 1 && a == 2*A {
				ok = true
			}
		}
		if !ok {
			t.Errorf("a_%d = %d is not 2A", p, a)
		}
	}
}

// Traces agrees with Trace.
func TestTraces(t *testing.T) {
	E := Curve{0, 0, 1, -1, 0}
	for _, r := range E.Traces(3000) {
		if a := E.Trace(r.P); a != r.A {
			t.Fatalf("a_%d: Traces %d, Trace %d", r.P, r.A, a)
		}
	}
}

// The compute exercise: Hasse's bound for y^2 + y = x^3 - x at every prime
// p < 10^5 other than 37, the extreme values of a_p/(2 sqrt p), and the
// histogram of these values in ten bins of width 0.2.
func TestHasse37a(t *testing.T) {
	rows := Curve{0, 0, 1, -1, 0}.Traces(100000)
	if len(rows) != 9591 {
		t.Fatalf("%d primes of good reduction, want 9591", len(rows))
	}
	hist := make([]int, 10)
	hiP, loP, zeros := int64(0), int64(0), 0
	hi, lo := -2.0, 2.0
	for _, r := range rows {
		if r.A*r.A > 4*r.P {
			t.Fatalf("Hasse's bound fails at p = %d, a_p = %d", r.P, r.A)
		}
		x := float64(r.A) / (2 * math.Sqrt(float64(r.P)))
		if x > hi {
			hi, hiP = x, r.P
		}
		if x < lo {
			lo, loP = x, r.P
		}
		if r.A == 0 {
			zeros++
		}
		hist[min(int((x+1)/0.2), 9)]++
	}
	if hiP != 26699 || loP != 49531 || zeros != 31 {
		t.Fatalf("max at %d, min at %d, %d zeros", hiP, loP, zeros)
	}
	want := []int{496, 862, 1092, 1110, 1231, 1245, 1193, 1006, 847, 509}
	for i := range want {
		if hist[i] != want[i] {
			t.Fatalf("histogram %v, want %v", hist, want)
		}
	}
	t.Logf("max %.5f at %d, min %.5f at %d", hi, hiP, lo, loP)
}

// The order of (0, 1) on y^2 = x^3 + x + 1 over F_101 is 21, and the point
// (6, 18) has order 105 = #E(F_101).
func TestOrder(t *testing.T) {
	E := Short(1, 1).Over(101)
	if M, _ := Multiple(E, 101, E.PointInt(0, 1)); M != 84 {
		t.Errorf("first multiple of (0, 1): %d, want 84", M)
	}
	if n, _ := Order(E, 101, E.PointInt(0, 1)); n != 21 {
		t.Errorf("order of (0, 1): %d, want 21", n)
	}
	if n, _ := Order(E, 101, E.PointInt(6, 18)); n != 105 {
		t.Errorf("order of (6, 18): %d, want 105", n)
	}
	// Every point of y^2 = x^3 - x over F_1019 has order dividing 1020.
	F := Short(-1, 0).Over(1019)
	rng := rand.New(rand.NewPCG(1, 2))
	for range 50 {
		P := Random(-1, 0, 1019, rng)
		n, err := Order(F, 1019, P)
		if err != nil || 1020%n != 0 {
			t.Fatalf("order %d of %v, error %v", n, P, err)
		}
	}
}

// E(F_7) = Z/3 x Z/3 for y^2 = x^3 + 2, E(F_5) = Z/9 for y^2 = x^3 + x + 1,
// and E(F_p) = Z/2 x Z/((p+1)/2) for y^2 = x^3 - x and p = 3 mod 4.
func TestStructure(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 4))
	cases := []struct{ a, b, p, n1, n2 int64 }{
		{0, 2, 7, 3, 3}, {1, 1, 5, 1, 9}, {1, 1, 101, 1, 105},
		{-1, 0, 7, 2, 4}, {-1, 0, 11, 2, 6}, {-1, 0, 1019, 2, 510},
	}
	for _, c := range cases {
		n1, n2, err := Structure(c.a, c.b, c.p, 30, rng)
		if err != nil || n1 != c.n1 || n2 != c.n2 {
			t.Errorf("y^2 = x^3 + %dx + %d over F_%d: (%d, %d), want (%d, %d)", c.a, c.b, c.p, n1, n2, c.n1, c.n2)
		}
		if (c.p-1)%n1 != 0 {
			t.Errorf("n1 = %d does not divide p - 1 = %d", n1, c.p-1)
		}
	}
}
