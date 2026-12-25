package progressions

import (
	"math"
	"slices"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

var known = []int{0, 1, 2, 2, 3, 4, 4, 4, 4, 5, 5, 6, 6, 7, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 10, 10, 11, 11, 11, 11, 12, 12, 13, 13, 13, 13, 14, 14, 14, 14, 15}

func TestR3(t *testing.T) {
	r, set := R3(40)
	if !slices.Equal(r, known) {
		t.Errorf("r_3 = %v", r)
	}
	for n := 1; n <= 40; n++ {
		e := Elements(set[n])
		if len(e) != r[n] || HasProgression(e) || e[0] < 1 || e[len(e)-1] > n {
			t.Errorf("N = %d: %v", n, e)
		}
		t.Logf("%d %d %v", n, r[n], e)
	}
}

// TestR3AllSubsets goes through all subsets of {1, ..., N} for N <= 14.
func TestR3AllSubsets(t *testing.T) {
	best := make([]int, 15)
	nine := 0
	for s := uint64(2); s < 1<<15; s += 2 {
		e := Elements(s)
		if HasProgression(e) {
			continue
		}
		for n := e[len(e)-1]; n <= 14; n++ {
			best[n] = max(best[n], len(e))
		}
		if e[len(e)-1] <= 9 && len(e) == 5 {
			nine++
		}
	}
	if !slices.Equal(best, known[:15]) || nine != 4 {
		t.Errorf("best %v, sets for 9: %d", best, nine)
	}
}

func TestPrintedSets(t *testing.T) {
	for _, s := range [][]int{
		{1, 2, 4, 8, 9}, {1, 2, 6, 7, 9}, {1, 2, 6, 8, 9}, {1, 3, 4, 8, 9},
		{1, 3, 4, 8, 9, 11, 16, 20, 22, 25, 26},
	} {
		if HasProgression(s) || len(s) != known[s[len(s)-1]] {
			t.Errorf("%v is not a largest set", s)
		}
	}
	if !HasProgression([]int{3, 9, 6}) {
		t.Error("3, 6, 9 is a progression")
	}
}

func TestBehrend(t *testing.T) {
	want := map[int]int{100: 6, 1000: 20, 10000: 70, 100000: 252, 1000000: 924}
	for N, points := range want {
		d, n, p := BestSphere(N)
		set := Behrend(d, n)
		if d != 2 || p != points || len(set) != p || HasProgression(set) {
			t.Errorf("N = %d: d = %d, n = %d, %d points, %d in the set", N, d, n, p, len(set))
		}
		for _, x := range set {
			if x < 1 || x > N {
				t.Errorf("N = %d: the set contains %d", N, x)
			}
		}
	}
	// Other cubes, also with more than two digits.
	for d := 1; d <= 6; d++ {
		for n := 1; n <= 5; n++ {
			set := Behrend(d, n)
			_, p := Sphere(d, n)
			last := math.Pow(float64(2*d-1), float64(n))
			if len(set) != p || HasProgression(set) || float64(slices.Max(set)) > last {
				t.Errorf("d = %d, n = %d: %d points", d, n, len(set))
			}
			if float64(p)*float64(n) < math.Pow(float64(d), float64(n-2)) {
				t.Errorf("d = %d, n = %d: %d points are too few", d, n, p)
			}
		}
	}
}

func TestGreedy(t *testing.T) {
	want := map[int]int{100: 24, 1000: 105, 10000: 512, 100000: 2048, 1000000: 8192}
	for N, c := range want {
		if BaseThree(N) != c {
			t.Errorf("BaseThree(%d) = %d", N, BaseThree(N))
		}
		if N <= 100000 && len(Greedy(N)) != c {
			t.Errorf("the greedy set up to %d has %d elements", N, len(Greedy(N)))
		}
	}
	for N := 1; N <= 800; N++ {
		if len(Greedy(N)) != BaseThree(N) {
			t.Errorf("greedy and base 3 differ at %d", N)
		}
	}
}

// TestLarge compares a sphere with the greedy set up to 10^17.
func TestLarge(t *testing.T) {
	N := int(1e17)
	if power(35, 11, N) > N {
		t.Error("35^11 is more than 10^17")
	}
	radius, p := Sphere(18, 11)
	g := BaseThree(N)
	t.Logf("sphere %d of radius^2 %d, greedy %d", p, radius, g)
	if p != 86795786209 || radius != 1049 || g != 1<<36 {
		t.Errorf("sphere %d, greedy %d", p, g)
	}
}

// TestBound checks the inequality of prop:fmr-behrend with the two numbers
// of its proof for N = 2^j.
func TestBound(t *testing.T) {
	for j := 2; j <= 40; j++ {
		N := float64(int(1) << j)
		s := math.Sqrt(math.Log(N))
		n := int(math.Ceil(s))
		d := int((math.Pow(N, 1/float64(n)) + 1) / 2)
		if d < 1 || float64(d) < math.Pow(N, 1/float64(n))/3 {
			t.Errorf("N = 2^%d: d = %d", j, d)
		}
		_, p := Sphere(d, n)
		if float64(p) < N*math.Exp(-4*s) {
			t.Errorf("N = 2^%d: %d points", j, p)
		}
	}
}

func TestRotation(t *testing.T) {
	// The integral of c over [0, 1) from its values at the 1000 points j/1000:
	// c is linear between them.
	near(t, "exact sum", Mean(1000, func(j int) float64 { return RotationTriple(0.1, float64(j)/1000) }), 0.005, 1e-12)
	// The angle sqrt(2) - 1 and 10^5 steps are fixed beforehand.
	alpha := math.Sqrt2 - 1
	mean := Mean(100000, func(n int) float64 { return RotationTriple(0.1, float64(n)*alpha) })
	near(t, "rotation", mean, 0.005, 1e-5)
	near(t, "two sets", Mean(1000, func(j int) float64 {
		x := float64(j) / 1000
		return math.Max(0, 0.1-math.Min(x, 1-x))
	}), 0.01, 1e-12)
	// Count the points x of a grid that are in all three sets.
	for _, u := range []float64{0.01, 0.024, 0.04, 0.3, 0.5, 0.97} {
		c := 0
		for i := range 100000 {
			x := (float64(i) + 0.5) / 100000
			if x < 0.1 && math.Mod(x+u, 1) < 0.1 && math.Mod(x+2*u, 1) < 0.1 {
				c++
			}
		}
		near(t, "count", float64(c)/100000, RotationTriple(0.1, u), 3e-5)
	}
}

func TestMarkov(t *testing.T) {
	// The chain with P(1,1) = 0.55 and P(0,1) = 0.05 has p = 0.1, q = 1/2.
	in, stay := 0.05, 0.55
	at := 1.0
	for n := range 30 {
		near(t, "triple", 0.1*at*at, MarkovTriple(0.1, 0.5, n), 1e-14)
		at = at*stay + (1-at)*in
	}
	near(t, "mean", Mean(100000, func(n int) float64 { return MarkovTriple(0.1, 0.5, n) }), 0.001, 2e-6)
}
