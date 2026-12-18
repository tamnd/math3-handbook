package galoisgroup

import (
	"math"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/irreducible"
	"github.com/tamnd/math3-handbook/examples/A4/zpoly"
)

func TestDisc(t *testing.T) {
	cases := []struct {
		f    zpoly.Poly
		want int64
	}{
		{zpoly.New(-3, 0, 1), 12},               // x^2 - 3: b^2 - 4c
		{zpoly.New(1, -3, 0, 1), 81},            // x^3 - 3x + 1
		{zpoly.New(-2, 0, 0, 1), -108},          // x^3 - 2
		{zpoly.New(7, -7, 0, 1), 49},            // x^3 - 7x + 7
		{zpoly.New(-2, 0, 0, 0, 1), -2048},      // x^4 - 2
		{zpoly.New(1, 0, 0, 0, 1), 256},         // x^4 + 1
		{zpoly.New(2, 0, -4, 0, 1), 2048},       // x^4 - 4x^2 + 2
		{zpoly.New(12, 8, 0, 0, 1), 331776},     // x^4 + 8x + 12, 576^2
		{zpoly.New(-1, -1, 0, 0, 1), -283},      // x^4 - x - 1
		{zpoly.New(5, 5, 0, 0, 1), 15125},       // x^4 + 5x + 5
		{zpoly.New(1, 0, -10, 0, 1), 147456},    // x^4 - 10x^2 + 1, 384^2
		{zpoly.New(2, -4, 0, 0, 0, 1), -212144}, // x^5 - 4x + 2
	}
	for _, c := range cases {
		if got := Disc(c.f); got.Cmp(big.NewInt(c.want)) != 0 {
			t.Errorf("Disc(%v) = %v, want %d", c.f, got, c.want)
		}
	}
	// The formula -4p^3 - 27q^2 for x^3 + px + q.
	for p := int64(-5); p <= 5; p++ {
		for q := int64(-5); q <= 5; q++ {
			want := -4*p*p*p - 27*q*q
			if got := Disc(zpoly.New(q, p, 0, 1)); got.Cmp(big.NewInt(want)) != 0 {
				t.Errorf("Disc(x^3 + %dx + %d) = %v, want %d", p, q, got, want)
			}
		}
	}
}

func TestResolventCubic(t *testing.T) {
	cases := []struct{ f, r zpoly.Poly }{
		{zpoly.New(-2, 0, 0, 0, 1), zpoly.New(0, 8, 0, 1)},      // x^3 + 8x
		{zpoly.New(1, 0, 0, 0, 1), zpoly.New(0, -4, 0, 1)},      // x^3 - 4x
		{zpoly.New(2, 0, -4, 0, 1), zpoly.New(-32, -8, 4, 1)},   // (x + 4)(x^2 - 8)
		{zpoly.New(12, 8, 0, 0, 1), zpoly.New(-64, -48, 0, 1)},  // x^3 - 48x - 64
		{zpoly.New(-1, -1, 0, 0, 1), zpoly.New(-1, 4, 0, 1)},    // x^3 + 4x - 1
		{zpoly.New(5, 5, 0, 0, 1), zpoly.New(-25, -20, 0, 1)},   // (x - 5)(x^2 + 5x + 5)
		{zpoly.New(1, 0, -10, 0, 1), zpoly.New(-40, -4, 10, 1)}, // (x - 2)(x + 2)(x + 10)
	}
	for _, c := range cases {
		if got := ResolventCubic(c.f); !got.Equal(c.r) {
			t.Errorf("ResolventCubic(%v) = %v, want %v", c.f, got, c.r)
		}
		// The resolvent cubic has the same discriminant as the quartic.
		if Disc(c.f).Cmp(Disc(c.r)) != 0 {
			t.Errorf("Disc of the resolvent of %v differs", c.f)
		}
	}
}

func TestGroup(t *testing.T) {
	cases := []struct {
		f    zpoly.Poly
		want string
	}{
		{zpoly.New(1, -3, 0, 1), "A3"},
		{zpoly.New(-2, 0, 0, 1), "S3"},
		{zpoly.New(7, -7, 0, 1), "A3"},
		{zpoly.New(-2, 0, 0, 0, 1), "D4"},
		{zpoly.New(1, 0, 0, 0, 1), "V4"},
		{zpoly.New(2, 0, -4, 0, 1), "C4"},
		{zpoly.New(12, 8, 0, 0, 1), "A4"},
		{zpoly.New(-1, -1, 0, 0, 1), "S4"},
		{zpoly.New(5, 5, 0, 0, 1), "C4"},
		{zpoly.New(1, 0, -10, 0, 1), "V4"},
		{zpoly.New(5, 0, -5, 0, 1), "C4"}, // x^4 - 5x^2 + 5
		{zpoly.New(3, 0, 0, 0, 1), "D4"},  // x^4 + 3
	}
	for _, c := range cases {
		got, err := Group(c.f)
		if err != nil || got != c.want {
			t.Errorf("Group(%v) = %q, %v; want %q", c.f, got, err, c.want)
		}
	}
	// The quartic with a = 1: x^4 + x^3 + x^2 + x + 1 is the fifth
	// cyclotomic polynomial, with group (Z/5)^x, cyclic of order 4.
	if got, _ := Group(zpoly.New(1, 1, 1, 1, 1)); got != "C4" {
		t.Errorf("Group(Phi_5) = %q, want C4", got)
	}
}

func TestFactorDegrees(t *testing.T) {
	x32 := zpoly.New(-2, 0, 0, 1)
	for _, c := range []struct {
		p    int
		want string
	}{{5, "1+2"}, {7, "3"}, {31, "1+1+1"}} {
		if got := Pattern(FactorDegrees(x32, c.p)); got != c.want {
			t.Errorf("x^3 - 2 mod %d: %s, want %s", c.p, got, c.want)
		}
	}
	// Distinct-degree factorization agrees with the search of A4.
	fs := []zpoly.Poly{x32, zpoly.New(2, -4, 0, 0, 0, 1), zpoly.New(-1, -1, 0, 0, 1)}
	for _, f := range fs {
		delta := Disc(f)
		for _, p := range Primes(40) {
			if new(big.Int).Mod(delta, big.NewInt(int64(p))).Sign() == 0 {
				continue
			}
			a, b := Pattern(FactorDegrees(f, p)), Pattern(irreducible.FactorDegrees(f, p))
			if a != b {
				t.Errorf("%v mod %d: %s against %s", f, p, a, b)
			}
		}
	}
	// x^4 + 1 is reducible modulo every prime: the pattern 4 never occurs.
	counts, _ := Shares(zpoly.New(1, 0, 0, 0, 1), 1000)
	if counts["4"] != 0 || counts["1+3"] != 0 || counts["1+1+2"] != 0 {
		t.Errorf("x^4 + 1: %v", counts)
	}
}

func TestChebotarev(t *testing.T) {
	counts, n := Shares(zpoly.New(-2, 0, 0, 1), 10000)
	if n != 9998 || counts["1+1+1"] != 1634 || counts["1+2"] != 5010 || counts["3"] != 3354 {
		t.Errorf("x^3 - 2: %d primes, %v", n, counts)
	}
	if s := float64(counts["1+1+1"]) / float64(n); math.Abs(s-1.0/6) > 0.01 {
		t.Errorf("x^3 - 2 splits for a share %.4f of the primes", s)
	}
	want := map[string]int{"1+1+1+1+1": 69, "1+1+1+2": 820, "1+1+3": 1667, "1+2+2": 1261, "1+4": 2555, "2+3": 1692, "5": 1934}
	counts, n = Shares(zpoly.New(2, -4, 0, 0, 0, 1), 10000)
	if n != 9998 || len(counts) != len(want) {
		t.Errorf("x^5 - 4x + 2: %d primes, %v", n, counts)
	}
	for k, v := range want {
		if counts[k] != v {
			t.Errorf("x^5 - 4x + 2, pattern %s: %d, want %d", k, counts[k], v)
		}
	}
	// The first 200 primes, for the opening figure.
	counts, n = Shares(zpoly.New(2, -4, 0, 0, 0, 1), 200)
	if n != 199 || counts["5"] != 41 || counts["1+4"] != 52 || counts["1+1+1+1+1"] != 1 {
		t.Errorf("x^5 - 4x + 2, 200 primes: %d, %v", n, counts)
	}
}

// TestGuessFromShares guesses the group of five quartics from the shares of
// their patterns over the first 2000 primes, by the nearest list of
// cycle-type shares of a transitive subgroup of S_4, and compares the guess
// with Group.
func TestGuessFromShares(t *testing.T) {
	pats := []string{"1+1+1+1", "1+1+2", "2+2", "1+3", "4"}
	// The numbers of elements of each cycle type, out of 24, scaled to S_4.
	types := map[string][5]float64{
		"S4": {1, 6, 3, 8, 6},
		"A4": {2, 0, 6, 16, 0},
		"D4": {3, 6, 9, 0, 6},
		"C4": {6, 0, 6, 0, 12},
		"V4": {6, 0, 18, 0, 0},
	}
	cases := []struct {
		f      zpoly.Poly
		counts [5]int
	}{
		{zpoly.New(-1, -1, 0, 0, 1), [5]int{69, 517, 247, 673, 493}}, // x^4 - x - 1
		{zpoly.New(12, 8, 0, 0, 1), [5]int{167, 0, 497, 1334, 0}},    // x^4 + 8x + 12
		{zpoly.New(1, 0, 0, 0, 1), [5]int{486, 0, 1513, 0, 0}},       // x^4 + 1
		{zpoly.New(2, 0, -4, 0, 1), [5]int{500, 0, 494, 0, 1005}},    // x^4 - 4x^2 + 2
		{zpoly.New(-2, 0, 0, 0, 1), [5]int{236, 508, 755, 0, 500}},   // x^4 - 2
	}
	for _, c := range cases {
		counts, n := Shares(c.f, 2000)
		for i, p := range pats {
			if counts[p] != c.counts[i] {
				t.Errorf("%v: pattern %s counted %d, want %d", c.f, p, counts[p], c.counts[i])
			}
		}
		best, bestD := "", math.Inf(1)
		for g, ty := range types {
			d := 0.0
			for i, p := range pats {
				e := float64(counts[p])/float64(n) - ty[i]/24
				d += e * e
			}
			if d < bestD {
				best, bestD = g, d
			}
		}
		if got, _ := Group(c.f); got != best {
			t.Errorf("%v: the shares suggest %s, Group gives %s", c.f, best, got)
		}
	}
}
