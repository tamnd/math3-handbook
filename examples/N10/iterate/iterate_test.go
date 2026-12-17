package iterate

import (
	"math"
	"math/big"
	"testing"
)

func TestOrbitCosine(t *testing.T) {
	o := Orbit(math.Cos, 1, 200)
	if math.Abs(o[200]-0.7390851332151607) > 1e-12 {
		t.Errorf("cos orbit ends at %v", o[200])
	}
}

func TestCobweb(t *testing.T) {
	f := func(x float64) float64 { return x * x }
	got := Cobweb(f, 0.5, 2)
	want := [][2]float64{{0.5, 0}, {0.5, 0.25}, {0.25, 0.25}, {0.25, 0.0625}, {0.0625, 0.0625}}
	if len(got) != len(want) {
		t.Fatalf("got %v", got)
	}
	for i := range want {
		if got[i] != want[i] {
			t.Errorf("corner %d: got %v, want %v", i, got[i], want[i])
		}
	}
}

// ord2 is the order of 2 modulo an odd q > 1.
func ord2(q int64) int {
	k, p := 1, int64(2)%q
	for p != 1 {
		p = 2 * p % q
		k++
	}
	return k
}

// TestFloydDoubling checks the orbit of p/q under the doubling map: with
// q = 2^m r and r odd, the preperiod is m and the period is the order of 2
// modulo r (1 when r = 1).
func TestFloydDoubling(t *testing.T) {
	for q := int64(2); q <= 200; q++ {
		for p := int64(1); p < q; p++ {
			if gcd(p, q) != 1 {
				continue
			}
			m, r := 0, q
			for r%2 == 0 {
				r /= 2
				m++
			}
			wantL := 1
			if r > 1 {
				wantL = ord2(r)
			}
			mu, lambda, err := Floyd(Doubling, NewFrac(p, q), 1000)
			if err != nil || mu != m || lambda != wantL {
				t.Errorf("%d/%d: got (%d, %d, %v), want (%d, %d)", p, q, mu, lambda, err, m, wantL)
			}
		}
	}
}

func TestFloydTent(t *testing.T) {
	cases := []struct {
		x         Frac
		mu, lamda int
	}{
		{NewFrac(1, 7), 1, 3},  // 1/7, 2/7, 4/7, 6/7, 2/7
		{NewFrac(2, 5), 0, 2},  // 2/5, 4/5, 2/5
		{NewFrac(2, 3), 0, 1},  // a fixed point
		{NewFrac(1, 4), 3, 1},  // 1/4, 1/2, 1, 0, 0
		{NewFrac(1, 11), 1, 5}, // 1/11, 2/11, 4/11, 8/11, 6/11, 10/11, 2/11
	}
	for _, c := range cases {
		mu, l, err := Floyd(Tent, c.x, 1000)
		if err != nil || mu != c.mu || l != c.lamda {
			t.Errorf("%v: got (%d, %d, %v), want (%d, %d)", c.x, mu, l, err, c.mu, c.lamda)
		}
	}
}

func tent() PL { return NewPL(2, []int64{0, 1, 2}, []int64{0, 2, 0}) }

// TestTentCounts: the tent map T^n has 2^n laps and 2^n fixed points, and
// the numbers of points of prime period 1, ..., 6 are 2, 2, 6, 12, 30, 54.
func TestTentCounts(t *testing.T) {
	m := tent()
	c, err := m.CountPeriodic(10)
	if err != nil {
		t.Fatal(err)
	}
	for n := 1; n <= 10; n++ {
		if c[n-1] != 1<<n {
			t.Errorf("Fix(T^%d) has %d points, want %d", n, c[n-1], 1<<n)
		}
		if l := m.Iterate(n).Laps(); l != 1<<n {
			t.Errorf("T^%d has %d laps", n, l)
		}
	}
	want := []int{2, 2, 6, 12, 30, 54}
	for n, w := range want {
		if p := PrimeCounts(c)[n]; p != w {
			t.Errorf("prime period %d: got %d, want %d", n+1, p, w)
		}
	}
}

// TestTentFixedValues: the fixed points of T^2 are 0, 2/5, 2/3, 4/5.
func TestTentFixedValues(t *testing.T) {
	fp, err := tent().Iterate(2).FixedPoints()
	if err != nil {
		t.Fatal(err)
	}
	want := []*big.Rat{big.NewRat(0, 1), big.NewRat(2, 5), big.NewRat(2, 3), big.NewRat(4, 5)}
	if len(fp) != len(want) {
		t.Fatalf("got %v", fp)
	}
	for i := range want {
		if fp[i].Cmp(want[i]) != 0 {
			t.Errorf("fixed point %d: got %v, want %v", i, fp[i], want[i])
		}
	}
}

// TestSkewTent: a tent with its top at 1/3 still has 2^n fixed points of
// its n-th iterate, and a map with a flat piece on the diagonal is caught.
func TestSkewTent(t *testing.T) {
	m := NewPL(3, []int64{0, 1, 3}, []int64{0, 3, 0})
	c, err := m.CountPeriodic(8)
	if err != nil {
		t.Fatal(err)
	}
	for n := 1; n <= 8; n++ {
		if c[n-1] != 1<<n {
			t.Errorf("skew tent: Fix(f^%d) has %d points", n, c[n-1])
		}
	}
	id := NewPL(2, []int64{0, 1, 2}, []int64{0, 1, 2})
	if _, err := id.FixedPoints(); err != ErrInfinite {
		t.Errorf("identity: got %v", err)
	}
}

// TestLowTent: the tent of slope 3/2 and height 3/4 has the fixed points 0
// and 3/5, and f^2 has 4 laps and the fixed points 0, 6/13, 3/5, 9/13, so
// that {6/13, 9/13} is a 2-cycle.
func TestLowTent(t *testing.T) {
	m := NewPL(4, []int64{0, 2, 4}, []int64{0, 3, 0})
	fp, err := m.FixedPoints()
	if err != nil || len(fp) != 2 || fp[1].Cmp(big.NewRat(3, 5)) != 0 {
		t.Fatalf("got %v %v", fp, err)
	}
	m2 := m.Iterate(2)
	if l := m2.Laps(); l != 4 {
		t.Errorf("f^2 has %d laps, want 4", l)
	}
	fp2, err := m2.FixedPoints()
	want := []*big.Rat{big.NewRat(0, 1), big.NewRat(6, 13), big.NewRat(3, 5), big.NewRat(9, 13)}
	if err != nil || len(fp2) != len(want) {
		t.Fatalf("got %v %v", fp2, err)
	}
	for i := range want {
		if fp2[i].Cmp(want[i]) != 0 {
			t.Errorf("fixed point %d of f^2: got %v, want %v", i, fp2[i], want[i])
		}
	}
}
