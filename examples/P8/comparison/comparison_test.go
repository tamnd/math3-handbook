package comparison

import (
	"math"
	"math/rand/v2"
	"testing"
)

func seeded(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 2026)) }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

// The means of the opening section and the ratios of the section on Sudakov.
func TestMeanMax(t *testing.T) {
	near(t, "one", MeanMax(1), 0, 1e-12)
	near(t, "two", MeanMax(2), 1/math.Sqrt(math.Pi), 1e-6)
	near(t, "three", MeanMax(3), 1.5/math.Sqrt(math.Pi), 1e-6)
	near(t, "ten", MeanMax(10), 1.539, 5e-4)
	first := MeanMax(2) / math.Sqrt(math.Log(2))
	near(t, "ratio for two", first, 0.678, 5e-4)
	for n := 3; n <= 1000; n++ {
		if r := MeanMax(n) / math.Sqrt(math.Log(float64(n))); r <= first {
			t.Errorf("ratio for %d is %v", n, r)
		}
	}
	for k, want := range map[float64]float64{0: 1.539, 0.5: 1.088, 0.9: 0.487} {
		near(t, "common correlation", math.Sqrt(1-k)*MeanMax(10), want, 5e-4)
	}
}

// The mean of the minimum of two maxima in the section on Gordon's inequality.
func TestTable(t *testing.T) {
	const h = 1e-3
	s := 0.0
	for x := h / 2; x < 12; x += h {
		tail := func(y float64) float64 {
			p := 0.5 * math.Erfc(-y/math.Sqrt2)
			return (1 - p*p) * (1 - p*p)
		}
		s += tail(x) - (1 - tail(-x))
	}
	near(t, "min of max", s*h, 0.099, 5e-4)
}

// The two sets of four points with the same distances in another order.
func TestFourPoints(t *testing.T) {
	square := [][]float64{{.5, .5}, {.5, -.5}, {-.5, .5}, {-.5, -.5}}
	other := [][]float64{{0, 0, 0}, {1, 0, 0}, {.5, math.Sqrt(3) / 2, 0}, {0, 0, 1}}
	for _, set := range [][][]float64{square, other} {
		short, long := 0, 0
		for i, p := range set {
			for _, q := range set[:i] {
				switch d := Dist(p, q); {
				case math.Abs(d-1) < 1e-12:
					short++
				case math.Abs(d-math.Sqrt2) < 1e-12:
					long++
				}
			}
		}
		if short != 4 || long != 2 {
			t.Errorf("distances: %d and %d", short, long)
		}
	}
	w, _ := Width(seeded(1), square, 1000000, 0.01)
	near(t, "square", w, 0.798, 3e-3)
	w, _ = Width(seeded(2), other, 1000000, 0.01)
	near(t, "other set", w, 0.829, 3e-3)

	// The maximum over the other set is at least 0, so its mean is the integral
	// of the tail probabilities over the positive numbers.
	const h = 0.01
	cdf := func(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }
	mean := 0.0
	for y := h / 2; y < 9; y += h {
		p := 0.0
		for x := y - h/2; x > -9; x -= h {
			p += h * math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) * cdf((2*y-x)/math.Sqrt(3))
		}
		mean += h * (1 - p*cdf(y))
	}
	near(t, "other set, integral", mean, 0.829, 5e-4)
}

// Ten variables with a common correlation, as in the solution of the exercise.
func TestCorrelations(t *testing.T) {
	rng := seeded(50)
	for i, r := range []float64{-1. / 9, 0, 0.25, 0.5, 0.75, 1} {
		s := 0.0
		for range 100000 {
			g, sum, top := Gaussian(rng, 11), 0.0, math.Inf(-1)
			for _, v := range g[:10] {
				sum, top = sum+v, max(top, v)
			}
			s += math.Sqrt(1-r)*(top-sum/10) + math.Sqrt(max(0, 1+9*r)/10)*g[10]
		}
		t.Logf("correlation %.3f: %.4f", r, s/1e5)
		near(t, "correlation", s/1e5, []float64{1.624, 1.544, 1.326, 1.091, 0.770, 0.002}[i], 6e-4)
		near(t, "correlation and formula", s/1e5, math.Sqrt(1-r)*MeanMax(10), 0.0128)
	}
}

func table() []struct {
	name  string
	set   [][]float64
	exact float64
	print [5]float64 // exact, estimate, error, lower, upper
} {
	cross := 0.0 // the mean of the largest absolute value of 100 variables
	const h = 1e-3
	for x := h / 2; x < 12; x += h {
		cross += h * (1 - math.Pow(math.Erf(x/math.Sqrt2), 100))
	}
	arc := math.Pi / 100
	return []struct {
		name  string
		set   [][]float64
		exact float64
		print [5]float64
	}{
		{"basis", Basis(10), MeanMax(10), [5]float64{1.539, 1.561, 0.051, 1.539, 3.393}},
		{"cross", Cross(100), cross, [5]float64{2.747, 2.745, 0.033, 2.746, 3.255}},
		{"cube", Cube(10), 10 * math.Sqrt(2/math.Pi), [5]float64{7.979, 7.980, 0.103, 4.594, 11.774}},
		{"circle", Circle(100), math.Sqrt(math.Pi/2) * math.Sin(arc) / arc, [5]float64{1.253, 1.262, 0.033, 0.111, 3.035}},
	}
}

// The table of the section on computing.
func TestWidthTable(t *testing.T) {
	for k, r := range table() {
		w, e := Width(seeded(uint64(10+k)), r.set, 10000, 0.01)
		lo, up := Bounds(r.set)
		t.Logf("%s: exact %.4f, estimate %.4f, error %.4f, bounds %.4f and %.4f", r.name, r.exact, w, e, lo, up)
		for i, v := range []float64{r.exact, w, e, lo, up} {
			near(t, r.name, v, r.print[i], 6e-4)
		}
		if math.Abs(w-r.exact) > e || lo > r.exact+1e-4 || up < r.exact {
			t.Errorf("%s: a bound fails", r.name)
		}
	}
}

// Three points of the circle give a better lower bound than all of them.
func TestThreePoints(t *testing.T) {
	c := Circle(100)
	d := Separation([][]float64{c[0], c[33], c[66]})
	near(t, "distance", d, 1.72, 5e-3)
	near(t, "bound", d/math.Sqrt2*MeanMax(3), 1.030, 5e-4)
}

// The error bar holds in at least the share 1 - delta of the runs.
func TestErrorBar(t *testing.T) {
	const runs, delta = 2000, 0.2
	fail, rng := 0, seeded(20)
	for range runs {
		if w, e := Width(rng, Cube(1), 25, delta); math.Abs(w-math.Sqrt(2/math.Pi)) > e {
			fail++
		}
	}
	if float64(fail) > delta*runs {
		t.Errorf("%d failures in %d runs", fail, runs)
	}
}

// Translations and reflections do not change the width, and a sum of two sets
// has the sum of the widths.
func TestRules(t *testing.T) {
	rng := seeded(30)
	for range 20 {
		var s, u, sum, moved [][]float64
		y := Gaussian(rng, 3)
		for range 6 {
			s, u = append(s, Gaussian(rng, 3)), append(u, Gaussian(rng, 3))
		}
		for _, p := range s {
			moved = append(moved, []float64{y[0] - p[1], y[1] + p[0], y[2] + p[2]})
			for _, q := range u {
				sum = append(sum, []float64{p[0] + q[0], p[1] + q[1], p[2] + q[2]})
			}
		}
		ws, es := Width(rng, s, 20000, 1e-6)
		wu, eu := Width(rng, u, 20000, 1e-6)
		wt, et := Width(rng, sum, 20000, 1e-6)
		wm, em := Width(rng, moved, 20000, 1e-6)
		near(t, "sum", wt, ws+wu, es+eu+et)
		near(t, "moved", wm, ws, es+em)
	}
}

// Sudakov and Fernique: a map that shortens all distances does not raise the
// width. Both widths are estimates, so the test allows both error bars.
func TestSudakovFernique(t *testing.T) {
	rng := seeded(40)
	for range 40 {
		var s, abs, cut [][]float64
		for range 12 {
			p := Gaussian(rng, 4)
			q, r := make([]float64, 4), make([]float64, 4)
			for i, v := range p {
				q[i], r[i] = math.Abs(v), min(v, 0.5)
			}
			s, abs, cut = append(s, p), append(abs, q), append(cut, r)
		}
		ws, es := Width(rng, s, 20000, 1e-6)
		for _, image := range [][][]float64{abs, cut} {
			for i := range s {
				for j := range i {
					if Dist(image[i], image[j]) > Dist(s[i], s[j])+1e-12 {
						t.Fatal("a distance grew")
					}
				}
			}
			if w, e := Width(rng, image, 20000, 1e-6); w > ws+e+es {
				t.Errorf("width %v of the image, %v of the set", w, ws)
			}
		}
	}
}

// The other numbers that the text prints, from the mean length of a standard
// Gaussian vector and from the formulas beside them.
func TestPrintedNumbers(t *testing.T) {
	mean := func(k float64) float64 {
		a, _ := math.Lgamma((k + 1) / 2)
		b, _ := math.Lgamma(k / 2)
		return math.Sqrt2 * math.Exp(a-b)
	}
	near(t, "gap 1", 1-mean(1), 0.202, 5e-4)
	near(t, "gap 2", math.Sqrt2-mean(2), 0.161, 5e-4)
	near(t, "gap 3", math.Sqrt(3)-mean(3), 0.136, 5e-4)

	width := (1-1/math.Sqrt2)/math.Sqrt(2*math.Pi) + mean(99)/math.Sqrt2
	near(t, "cap", width, 7.13, 5e-3)
	near(t, "codimension 98", mean(98), 9.87, 5e-3)
	d := mean(98) - width
	near(t, "difference", d, 2.74, 5e-3)
	if p := math.Exp(-d * d / 2); d < 2.73 || p > 0.024 || math.Exp(-2.73*2.73/2) > 0.025 {
		t.Errorf("the cap is met with the bound %v", p)
	}

	need := math.Sqrt(2 * math.Log(100))
	near(t, "need", need, 3.035, 5e-4)
	near(t, "codimension 65", mean(65), 8.031, 5e-4)
	near(t, "codimension 66", mean(66), 8.093, 5e-4)
	if mean(65)-5 >= need || mean(66)-5 < need {
		t.Error("the least codimension is not 66")
	}
	near(t, "samples", math.Ceil(2*math.Log(200)*1e4), 105967, 0)

	base := 4 * math.Sqrt(math.E*math.Log(1e6)/1000)
	near(t, "base", base, 0.775, 5e-4)
	if 1000*math.Log10(base) >= -110 {
		t.Error("the power is too large")
	}
	if 1/math.Sqrt(1e5) > 0.0032 || 4*math.Exp(-1.5) >= 1 {
		t.Error("a bound in the solutions fails")
	}
	near(t, "singular values", math.Sqrt(1000), 31.6, 5e-2)
	if 1-2*math.Exp(-4.5) < 0.97 {
		t.Error("the probability is too small")
	}
	for i, r := range []float64{-1. / 9, 0, 0.25, 0.5, 0.75, 1} {
		want := []float64{1.622, 1.539, 1.333, 1.088, 0.769, 0}[i]
		near(t, "correlation", math.Sqrt(1-r)*MeanMax(10), want, 6e-4)
	}
	near(t, "Brownian motion", math.Sqrt(2/math.Pi), 0.798, 5e-4)
	near(t, "straight paths", 1/math.Sqrt(2*math.Pi), 0.399, 5e-4)
}
