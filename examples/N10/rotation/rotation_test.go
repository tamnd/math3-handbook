package rotation

import (
	"math"
	"testing"
)

func TestNumberRotation(t *testing.T) {
	for _, a := range []float64{0, 0.3, math.Sqrt2 - 1, 2.75} {
		f := func(x float64) float64 { return x + a }
		rho, bound := Number(f, 1000)
		if math.Abs(rho-a) > 1e-9 || bound != 1e-3 {
			t.Errorf("alpha %v: got %v, bound %v", a, rho, bound)
		}
	}
}

// TestNumberPeriodic uses the Arnold map with omega = 1/2 and K = 1, which
// sends 0 to 1/2 and 1/2 to 1, so its rotation number is 1/2.
func TestNumberPeriodic(t *testing.T) {
	f := Arnold(0.5, 1)
	if math.Abs(f(0)-0.5) > 1e-15 || math.Abs(f(0.5)-1) > 1e-15 {
		t.Fatalf("F(0) = %v, F(1/2) = %v", f(0), f(0.5))
	}
	for _, n := range []int{10, 100, 10000} {
		rho, bound := Number(f, n)
		if math.Abs(rho-0.5) >= bound {
			t.Errorf("n = %d: rho = %v", n, rho)
		}
	}
}

// TestNumberBound checks |F^n(0)/n - rho| < 1/n against a long orbit.
func TestNumberBound(t *testing.T) {
	f := Arnold(0.3, 0.8)
	ref, _ := Number(f, 1000000)
	for _, n := range []int{1, 3, 10, 50, 300} {
		rho, bound := Number(f, n)
		if math.Abs(rho-ref) >= bound+1e-6 {
			t.Errorf("n = %d: %v is not within %v of %v", n, rho, bound, ref)
		}
	}
}

// TestTongueZero: the map has a fixed point exactly when |omega| <= K/(2 pi).
func TestTongueZero(t *testing.T) {
	for _, k := range []float64{0, 0.25, 0.5, 1} {
		lo, hi, err := Tongue(0, 1, k, 1e-12)
		c := k / (2 * math.Pi)
		if err != nil || math.Abs(lo+c) > 1e-9 || math.Abs(hi-c) > 1e-9 {
			t.Errorf("K = %v: [%v, %v], want [%v, %v]", k, lo, hi, -c, c)
		}
	}
}

func TestTongueWidths(t *testing.T) {
	cases := []struct {
		p, q  int
		k, w  float64
		check bool
	}{
		{1, 2, 0.5, 0.0194986, true},
		{1, 2, 1, 0.0739656, true},
		{1, 3, 1, 0.0305595, true},
		{2, 5, 1, 0.0102235, true},
		{2, 5, 0.5, 0.000352825, true},
	}
	for _, c := range cases {
		lo, hi, err := Tongue(c.p, c.q, c.k, 1e-12)
		if err != nil || math.Abs(hi-lo-c.w) > 1e-6 {
			t.Errorf("%d/%d at K = %v: [%v, %v]", c.p, c.q, c.k, lo, hi)
		}
		r := float64(c.p) / float64(c.q)
		// Inside the tongue the orbit has the rotation number p/q, and
		// outside it does not.
		mid, _ := Number(Arnold((lo+hi)/2, c.k), 100000)
		left, _ := Number(Arnold(lo-1e-3, c.k), 100000)
		right, _ := Number(Arnold(hi+1e-3, c.k), 100000)
		if math.Abs(mid-r) > 1e-4 || left >= r-1e-6 || right <= r+1e-6 {
			t.Errorf("%d/%d at K = %v: rho = %v, %v, %v", c.p, c.q, c.k, left, mid, right)
		}
	}
	// The symmetry x -> -x sends the tongue of 1/2 to itself.
	lo, hi, _ := Tongue(1, 2, 0.7, 1e-12)
	if math.Abs(lo+hi-1) > 1e-9 {
		t.Errorf("tongue of 1/2 is not symmetric: [%v, %v]", lo, hi)
	}
	if _, _, err := Tongue(1, 2, 1.5, 1e-9); err != ErrK {
		t.Errorf("K = 1.5 gave %v", err)
	}
}

// TestThreeGaps checks the three distance theorem for the golden ratio and
// for sqrt 2.
func TestThreeGaps(t *testing.T) {
	for _, a := range []float64{(math.Sqrt(5) - 1) / 2, math.Sqrt2} {
		for n := 2; n <= 400; n++ {
			g := Gaps(a, n)
			if len(g) > 3 {
				t.Fatalf("alpha %v, n = %d: %d lengths", a, n, len(g))
			}
			if len(g) == 3 && math.Abs(g[2]-g[0]-g[1]) > 1e-9 {
				t.Errorf("alpha %v, n = %d: %v", a, n, g)
			}
		}
	}
	g := Gaps((math.Sqrt(5)-1)/2, 300)
	if len(g) != 3 || math.Abs(g[0]-0.0019) > 5e-5 || math.Abs(g[1]-0.0031) > 5e-5 {
		t.Errorf("golden, 300 points: %v", g)
	}
}

// TestClosestReturns: the closest returns of the golden rotation come at the
// Fibonacci numbers, and those of sqrt 2 at the denominators 1, 2, 5, 12,
// 29, 70, 169 of its convergents.
func TestClosestReturns(t *testing.T) {
	got := ClosestReturns((math.Sqrt(5)-1)/2, 400)
	want := []int{1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377}
	if len(got) != len(want) {
		t.Fatalf("golden: %v", got)
	}
	for i := range want {
		if got[i] != want[i] {
			t.Errorf("golden: %v", got)
		}
	}
	got = ClosestReturns(math.Sqrt2, 200)
	want = []int{1, 2, 5, 12, 29, 70, 169}
	if len(got) != len(want) {
		t.Fatalf("sqrt 2: %v", got)
	}
	for i := range want {
		if got[i] != want[i] {
			t.Errorf("sqrt 2: %v", got)
		}
	}
}
