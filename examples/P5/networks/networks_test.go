package networks

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

const half = 5.001e-4

var fair = []float64{0.5, 0.5}

func adder() [][][]float64 {
	return [][][]float64{{{1, 0, 0}, {0, 1, 0}}, {{0, 1, 0}, {0, 0, 1}}}
}

func product() [][][]float64 {
	return [][][]float64{{{1, 0}, {1, 0}}, {{1, 0}, {0, 1}}}
}

func clash() [][][]float64 {
	return [][][]float64{{{1, 0}, {0, 1}}, {{0, 1}, {0.5, 0.5}}}
}

func three(t *testing.T, name string, w [][][]float64, p1, p2 []float64, a, b, c float64) {
	t.Helper()
	x, y, z := Bounds(w, p1, p2)
	near(t, name+" a", x, a, half)
	near(t, name+" b", y, b, half)
	near(t, name+" c", z, c, half)
}

func TestBounds(t *testing.T) {
	three(t, "adder", adder(), fair, fair, 1, 1, 1.5)
	loud := []float64{0.1, 0.9}
	three(t, "loud adder", adder(), loud, loud, 0.469, 0.469, 0.758)
	r := math.Sqrt(0.5)
	three(t, "product", product(), []float64{1 - r, r}, []float64{1 - r, r}, 0.617, 0.617, 1)
	three(t, "clash", clash(), fair, []float64{0.9, 0.1}, 0.931, 0.328, 0.948)
}

func TestRegions(t *testing.T) {
	h := Region(adder(), 100)
	near(t, "adder R1", Reach(h, 1, 0), 1, 1e-9)
	near(t, "adder R2", Reach(h, 0, 1), 1, 1e-9)
	near(t, "adder sum", Reach(h, 1, 1), 1.5, 1e-9)
	near(t, "adder corner", Largest(h, 0.5), 1, 1e-9)
	if len(h) != 5 {
		t.Errorf("the hull of the adder has %d corners", len(h))
	}
	h = Region(clash(), 100)
	near(t, "clash R1", Reach(h, 1, 0), 1, 1e-9)
	near(t, "clash R2", Reach(h, 0, 1), 1, 1e-9)
	near(t, "clash sum", Reach(h, 1, 1), 1, 1e-9)
	if len(h) != 3 {
		t.Errorf("the hull of the clash has %d corners", len(h))
	}
}

func TestNormalSenders(t *testing.T) {
	near(t, "one phone", Capacity(10), 1.730, half)
	near(t, "both", Capacity(20), 2.196, half)
	near(t, "corner", Capacity(20)-Capacity(10), 0.466, half)
	near(t, "corner again", Capacity(10.0/11), 0.466, half)
	near(t, "turns", Capacity(20)/2, 1.098, half)
	near(t, "turns with power 10", Capacity(10)/2, 0.865, half)
	near(t, "first of three", Capacity(10.0/21), 0.281, half)
	near(t, "sum of three", Capacity(30), 2.477, half)
	near(t, "ten senders", Capacity(100), 3.329, half)
	near(t, "a hundred senders", Capacity(1000), 4.984, half)
}

func TestClouds(t *testing.T) {
	strong, weak := 1-H(0.05), 1-H(0.2)
	near(t, "strong", strong, 0.7136, 5e-5)
	near(t, "weak", weak, 0.2781, 5e-5)
	for _, c := range []struct{ beta, r1, r2, turns float64 }{
		{0.05, 0.167, 0.222, 0.144}, {0.1, 0.298, 0.173, 0.269},
		{0.2, 0.492, 0.096, 0.468}, {0.3, 0.618, 0.042, 0.606},
	} {
		p := Clouds(c.beta, 0.05, 0.2)
		near(t, "R1", p.R1, c.r1, half)
		near(t, "R2", p.R2, c.r2, half)
		near(t, "turns", strong*(1-p.R2/weak), c.turns, half)
	}
	near(t, "equal rates by turns", strong*weak/(strong+weak), 0.200, half)
	p := Clouds(0.064, 0.05, 0.2)
	near(t, "equal rates, strong", p.R1, 0.206, half)
	near(t, "equal rates, weak", p.R2, 0.208, half)
	near(t, "Gerber", H(Star(0.1, 0.2)), 0.827, half)
}

func TestSplit(t *testing.T) {
	p := Split(0.2, 10, 1, 5)
	near(t, "near", p.R1, 0.792, 5.1e-4)
	near(t, "far", p.R2, 0.550, half)
	near(t, "turns", Capacity(2)*(1-p.R1/Capacity(10)), 0.429, half)
	p = Split(0.25, 10, 1, 5)
	near(t, "near with a quarter", p.R1, 0.904, half)
	near(t, "far with the rest", p.R2, 0.5, 1e-9)
	near(t, "turns for the far rate 1/2", Capacity(10)*(1-0.5/Capacity(2)), 0.638, half)
}

func TestSearch(t *testing.T) {
	h := Search(0.1, 0.1, 100)
	near(t, "strong", Reach(h, 1, 0), 0.7628, 1e-4)
	near(t, "weak", Reach(h, 0, 1), 1-H(0.1), 1e-9)
	for _, r2 := range []float64{0.1, 0.2, 0.3, 0.4} {
		r1 := Largest(h, r2)
		turns := 0.76285 * (1 - r2/(1-H(0.1)))
		if r1 <= turns {
			t.Errorf("clouds give %v and turns %v", r1, turns)
		}
		t.Logf("R2 = %.1f: R1 = %.4f, turns %.4f", r2, r1, turns)
	}
}

func TestFeedback(t *testing.T) {
	rng := rand.New(rand.NewPCG(1975, 12))
	k := 1_000_000
	a, b := make([]int, k), make([]int, k)
	for i := range a {
		a[i], b[i] = rng.IntN(2), rng.IntN(2)
	}
	ones, steps := Feedback(a, b)
	near(t, "part of the sums 1", float64(ones)/float64(k), 0.5, 0.002)
	near(t, "rate", float64(k)/float64(steps), 0.760, 0.001)
	near(t, "limit", 1/(1+1/(2*math.Log2(3))), 0.760, half)
}
