package gaussian

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

const half = 5.001e-4

func TestLine(t *testing.T) {
	near(t, "one number", Capacity(1000, 1), 4.984, half)
	near(t, "the line", 6200*Capacity(1000, 1), 30898, 0.5)
	near(t, "twice the band", 12400*Capacity(500, 1), 55606, 0.5)
	near(t, "twice the power", 6200*Capacity(2000, 1), 33996, 0.5)
	near(t, "the limit", 3.1e6*math.Log2E, 4472355, 0.5)
	near(t, "least energy", 10*math.Log10(math.Ln2), -1.592, half)
}

func TestTemperature(t *testing.T) {
	density := func(x float64) float64 {
		u := (x - 20) / 10
		return 0.075 * max(0, 1-u*u)
	}
	dist := func(x float64) float64 {
		u := min(1, max(-1, (x-20)/10))
		return (2 + 3*u - u*u*u) / 4
	}
	h := Entropy(density, 10, 30, 200000)
	near(t, "h", h, 4.1415, 5e-5)
	near(t, "whole degrees", Rounded(dist, 10, 30, 1), 4.149, half)
	tenth := Rounded(dist, 10, 30, 0.1)
	near(t, "tenths", tenth, 7.4635, 5e-5)
	near(t, "difference", tenth-h-math.Log2(10), 0.0001, 5e-5)
}

func TestLevels(t *testing.T) {
	for _, c := range []struct{ db, two, four, eight, c float64 }{
		{0, 0.486, 0.495, 0.496, 0.500},
		{5, 0.859, 0.987, 0.996, 1.029},
		{10, 0.997, 1.582, 1.634, 1.730},
		{15, 1.000, 1.964, 2.341, 2.514},
		{20, 1.000, 2.000, 2.901, 3.329},
	} {
		p := math.Pow(10, c.db/10)
		near(t, "C", Capacity(p, 1), c.c, half)
		for i, want := range []float64{c.two, c.four, c.eight} {
			m := 2 << i
			x := Levels(m, p)
			got := Information(x, Uniform(m), 0.001)
			near(t, "levels", got, want, half)
			if e := StepError(m, x[m-1], 0.001); e > 0.0001 {
				t.Errorf("error bound %v for %d levels at %v dB", e, m, c.db)
			}
			if got > c.c+half || got > float64(i+1) {
				t.Errorf("%d levels at %v dB are above a bound", m, c.db)
			}
		}
	}
}

func TestManyLevels(t *testing.T) {
	for k, want := range []float64{0.997, 1.582, 1.634, 1.642, 1.644, 1.644} {
		m := 2 << k
		x := Levels(m, 10)
		near(t, "10 dB", Information(x, Uniform(m), 0.005), want, half)
		if e := StepError(m, x[m-1], 0.005); e > 0.0003 {
			t.Errorf("error bound %v for %d levels", e, m)
		}
	}
}

func TestSignSums(t *testing.T) {
	near(t, "C", Capacity(4, 1), 1.161, half)
	for _, c := range []struct {
		k    int
		want float64
	}{{1, 0.9128}, {4, 1.1558}, {16, 1.1608}} {
		x, p := SignSum(c.k, 4)
		near(t, "sum of signs", Information(x, p, 0.005), c.want, 5.1e-5)
	}
}

func TestConverse(t *testing.T) {
	near(t, "V", Spread(1, 1), 0.7805, 5e-5)
	near(t, "V of the line", Spread(1000, 1), 1.041, half)
	for _, c := range []struct {
		n    int
		r, b float64
	}{{1000, 0.6, 0.0960}, {10000, 0.6, 0.0081}, {100000, 0.6, 0.0008}, {100, 0.75, 0.2263}, {1000, 0.75, 0.0141}, {10000, 0.75, 0.0013}, {100000, 0.75, 0.0002}} {
		if g := Success(c.n, c.r, 1); g > c.b || g < c.b-1e-4 {
			t.Errorf("n = %d, rate %v: %v is not %v, rounded up", c.n, c.r, g, c.b)
		}
	}
	if Success(100, 0.6, 1) < 1 {
		t.Error("n = 100 and the rate 0.6 should give no bound")
	}
}

func TestWaterFill(t *testing.T) {
	noise := []float64{1, 2, 5}
	level, s := WaterFill(noise, 4)
	near(t, "level", level, 3.5, 1e-12)
	for i, want := range []float64{2.5, 1.5, 0} {
		near(t, "share", s[i], want, 1e-12)
	}
	near(t, "best", Sum(noise, s), 1.307, half)
	near(t, "equal", Sum(noise, []float64{4. / 3, 4. / 3, 4. / 3}), 1.150, half)
	level, _ = WaterFill(noise, 1)
	near(t, "only one", level, 2, 1e-12)
	level, _ = WaterFill(noise, 13)
	near(t, "all three", level, 7, 1e-12)
	// No shares on a grid are better.
	for a := 0.0; a <= 4; a += 0.05 {
		for b := 0.0; a+b <= 4; b += 0.05 {
			if Sum(noise, []float64{a, b, 4 - a - b}) > Sum(noise, s)+1e-12 {
				t.Fatalf("the shares %v, %v are better", a, b)
			}
		}
	}
}

func TestSmallPower(t *testing.T) {
	for _, p := range []float64{0.01, 0.1, 0.5} {
		loss := (Capacity(p, 1) - Information(Levels(2, p), Uniform(2), 0.005)) * math.Ln2
		if loss < 0 || loss > p*p/2 {
			t.Errorf("P = %v: loss %v", p, loss)
		}
	}
}
