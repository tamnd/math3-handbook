package peterweyl

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s: got %.8g, want %.8g", name, got, want)
	}
}

const quarter = math.Pi / 2

// distance returns half the integral of |p - p0| over [0, pi] for a density p
// of the angle and the density p0 of Haar measure.
func distance(p func(float64) float64) float64 {
	return simpson(func(t float64) float64 {
		return math.Abs(p(t) - (1-math.Cos(t))/math.Pi)
	}, 0, math.Pi, 20000) / 2
}

func TestTwoTurns(t *testing.T) {
	p := func(x float64) float64 { return math.Sin(x/2) / 2 }
	mean := simpson(func(x float64) float64 { return x * p(x) }, 0, math.Pi, 2000)
	near(t, "mean angle", mean, 2, 1e-9)
	near(t, "mean angle in degrees", mean*180/math.Pi, 114.59, 5e-3)
	near(t, "at most 90 degrees", simpson(p, 0, quarter, 2000), 0.2929, 5e-5)
	near(t, "Haar, at most 90 degrees", 0.5-1/math.Pi, 0.1817, 5e-5)
	near(t, "distance", distance(p), 0.1154, 5e-5)
}

func TestQuarterTurns(t *testing.T) {
	for l, want := range []float64{1, 1. / 3, -1. / 5, -1. / 7, 1. / 9, 1. / 11} {
		near(t, "factor", Factor(l, quarter), want, 1e-12)
	}
	rows := []struct {
		n                    int
		sum, bound, low, eps float64
	}{
		{2, 0.2337, 0.2417, 0.0556, 5e-5},
		{3, 0.01468, 0.0606, 0.0185, 5e-6},
		{4, 0.001447, 0.0190, 0.0062, 5e-7},
		{5, 0.000155, 0.0062, 0.0021, 5e-7},
	}
	for _, r := range rows {
		b, tail := Bound(quarter, r.n, 20000)
		near(t, "bound", b, r.bound, 5e-5)
		near(t, "sum", 4*b*b, r.sum, r.eps)
		near(t, "lower bound", math.Pow(3, -float64(r.n))/2, r.low, 5e-5)
		if tail > 1e-4 {
			t.Errorf("n = %d: tail %g", r.n, tail)
		}
	}
	near(t, "B_2", math.Pi*math.Pi/8-1, 0.2337, 5e-5)
	near(t, "B_3", math.Pow(math.Pi, 4)/96-1, 0.01468, 5e-6)
	near(t, "B_4", math.Pow(math.Pi, 6)/960-1, 0.001447, 5e-7)
	b6, _ := Bound(quarter, 6, 1000)
	b7, _ := Bound(quarter, 7, 1000)
	near(t, "n = 6", b6, 0.00206, 5e-6)
	near(t, "n = 7", b7, 0.00069, 5e-6)
	near(t, "distance 3", distance(DensityThree), 0.0537, 5e-5)
	for n, want := range map[int]float64{4: 0.0143, 5: 0.0054} {
		near(t, "distance", distance(func(x float64) float64 {
			return AngleDensity(x, quarter, n, 100)
		}), want, 5e-5)
	}
}

// The tail must be at least the part of the sum that it bounds.
func TestTail(t *testing.T) {
	for _, a := range []float64{0.3, 1, quarter, 2.5, math.Pi} {
		for n := 2; n <= 6; n++ {
			for _, L := range []int{1, 5, 40} {
				b, tail := Bound(a, n, L)
				c, _ := Bound(a, n, 4000)
				if d := 4 * (c*c - b*b); d > tail*(1+1e-9) {
					t.Errorf("a = %g, n = %d, L = %d: %g > %g", a, n, L, d, tail)
				}
			}
		}
	}
}

func TestSixty(t *testing.T) {
	a := math.Pi / 3
	want := []float64{1, 2. / 3, 1. / 5, -1. / 7, -2. / 9, -1. / 11,
		1. / 13, 2. / 15, 1. / 17, -1. / 19, -2. / 21, -1. / 23}
	for l, w := range want {
		near(t, "factor", Factor(l, a), w, 1e-12)
	}
	bounds := []float64{0.7566, 0.4483, 0.2965, 0.1975, 0.1317, 0.0878, 0.0585, 0.0390, 0.0260}
	for i, w := range bounds {
		b, _ := Bound(a, i+2, 20000)
		near(t, "bound", b, w, 5e-5)
	}
}

func TestSeriesOfThreeTurns(t *testing.T) {
	for x := 0.1; x < math.Pi; x += 0.1 {
		near(t, "density", AngleDensity(x, quarter, 3, 4000), DensityThree(x), 2e-3)
	}
}

func TestSimulation(t *testing.T) {
	const walks, bins = 100000, 20
	r := rand.New(rand.NewSource(1))
	var count [bins]int
	for range walks {
		k := int(AngleAfter(r, quarter, 3) / math.Pi * bins)
		count[min(k, bins-1)]++
	}
	h := math.Pi / bins
	worst := 0.0
	for k, c := range count {
		mean := simpson(DensityThree, float64(k)*h, float64(k+1)*h, 100) / h
		worst = math.Max(worst, math.Abs(float64(c)/walks/h-mean))
	}
	t.Logf("largest difference %.4f", worst)
	if worst >= 0.02 {
		t.Errorf("largest difference %g", worst)
	}
}

func TestAngle(t *testing.T) {
	c := ClassCoefficients(func(x float64) float64 { return x }, 6)
	near(t, "c_0", c[0], math.Pi/2+2/math.Pi, 1e-8)
	near(t, "c_0", c[0], 2.2074, 5e-5)
	near(t, "degrees", c[0]*180/math.Pi, 126.48, 5e-3)
	for l := 1; l <= 6; l++ {
		want := -2 / (math.Pi * float64(l*l))
		if l%2 == 0 {
			want = 2 / (math.Pi * float64((l+1)*(l+1)))
		}
		near(t, "c_l", c[l], want, 1e-8)
	}
	near(t, "three terms", c[0]*c[0]+c[1]*c[1]+c[2]*c[2], 5.2828, 2e-4)
	near(t, "mean square", math.Pi*math.Pi/3+2, 5.2899, 5e-5)
}

func TestLamp(t *testing.T) {
	f := func(p [3]float64) float64 { return math.Max(0, p[2]) }
	c := []float64{0.25, 0.5, 5. / 16, 0, -3. / 32}
	for l, w := range c {
		for _, x := range [][3]float64{{0, 0, 1}, {0.6, 0, 0.8}, {0, 0.8, -0.6}} {
			near(t, "part", SpherePart(f, l, x), w*Legendre(l, x[2]), 1e-4)
		}
	}
	s := c[0]*c[0] + c[1]*c[1]/3 + c[2]*c[2]/5
	near(t, "norm", s, 127./768, 1e-12)
	near(t, "quotient", s*6, 127./128, 1e-12)
	near(t, "percent", s*600, 99.2, 0.05)
}

// The eigenvalues of the operator of the power of the cosine.
func TestEigenvalues(t *testing.T) {
	const m = 4
	f := func(x float64) float64 { return math.Pow(math.Cos(x/2), 2*m) }
	c := ClassCoefficients(f, 6)
	want := []float64{1, 2. / 3, 2. / 7, 1. / 14, 1. / 126, 0, 0}
	rank := 0
	for l, w := range want {
		near(t, "eigenvalue", c[l]/float64(2*l+1)/c[0], w, 1e-9)
		if w > 0 {
			rank += (2*l + 1) * (2*l + 1)
		}
	}
	if rank != 165 {
		t.Errorf("rank %d", rank)
	}
}
