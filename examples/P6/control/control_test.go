package control

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %.6f", what, got, want, tol)
	}
}

// The seed of exr:hjb-compute. The figure programs in figs/P6 use the seeds
// 1001 (fig:hjb-controlled), 1002 (fig:hjb-dpp), 1003 (fig:hjb-lqr-paths) and
// 1004 (fig:hjb-merton-wealth).
const computeSeed = 1017

// The numbers of the plan, as the text and the figures use them.
func TestConstants(t *testing.T) {
	pi := MertonFraction(0.08, 0.02, 0.2, 2)
	t.Logf("Merton fraction, mu 0.08, r 0.02, sigma 0.2, gamma 2: %.4f", pi)
	near(t, "fraction", pi, 0.75, 1e-12)
	pi3 := MertonFraction(0.1, 0.03, 0.25, 3)
	t.Logf("Merton fraction, mu 0.1, r 0.03, sigma 0.25, gamma 3: %.4f", pi3)
	near(t, "fraction 3", pi3, 0.3733, 5e-5)
	t.Logf("lambda for gamma 2: %.6f", MertonRate(0.08, 0.02, 0.2, 2))
	near(t, "lambda", MertonRate(0.08, 0.02, 0.2, 2), -(0.02 + 0.0036/0.16), 1e-12)
	gold := RiccatiLimit(-0.5, 1, 1, 1)
	t.Logf("p for the discount 1: %.6f", gold)
	near(t, "golden", gold, (math.Sqrt(5)-1)/2, 1e-12)
	near(t, "no discount", RiccatiLimit(0, 1, 1, 1), 1, 1e-12)
	b := PutBoundary(0.05, 0.2, 100)
	v := PutValue(100, 0.05, 0.2, 100)
	t.Logf("put: level %.4f, value at 100 %.4f", b, v)
	near(t, "put level", b, 71.43, 5e-3)
	near(t, "put value", v, 12.32, 5e-3)
	b2 := PutBoundary(0.03, 0.3, 100)
	t.Logf("put level for r 0.03, sigma 0.3: %.4f", b2)
	near(t, "put level 2", b2, 40, 1e-9)
}

// The fraction 0.75 maximizes the expected utility at every horizon.
func TestFractionMaximizes(t *testing.T) {
	for _, T := range []float64{1, 5, 30} {
		best, arg := math.Inf(-1), 0.0
		for k := 0; k <= 2000; k++ {
			p := float64(k) / 1000
			if u := ExpectedUtility(p, 1, T, 0.08, 0.02, 0.2, 2); u > best {
				best, arg = u, p
			}
		}
		near(t, "argmax", arg, 0.75, 1e-9)
	}
}

// With the discount 1 (a = -1/2) the solution from p(T) = 0 tends to 0.618;
// without it (a = 0) it is tanh(T - t) and tends to 1.
func TestRiccati(t *testing.T) {
	gold := (math.Sqrt(5) - 1) / 2
	for _, T := range []float64{1, 2, 4, 8} {
		p, _ := Riccati(-0.5, 1, 1, 1, 0, 1, T, 1000*int(T))
		t.Logf("discount, T = %.0f: p(0) = %.6f", T, p[0])
		q, _ := Riccati(0, 1, 1, 1, 0, 1, T, 1000*int(T))
		t.Logf("no discount, T = %.0f: p(0) = %.6f", T, q[0])
		near(t, "tanh", q[0], math.Tanh(T), 1e-9)
	}
	p, _ := Riccati(-0.5, 1, 1, 1, 0, 1, 30, 30000)
	near(t, "discount limit", p[0], gold, 1e-9)
	q, _ := Riccati(0, 1, 1, 1, 0, 1, 30, 30000)
	near(t, "no discount limit", q[0], 1, 1e-9)
	// The closed form for the discount: p(0) = (g A - g - 1)/(1 + A) with
	// g = 0.618..., A = ((g + 1)/g) e^(k T) and k = 2g + 1 = sqrt 5.
	for _, T := range []float64{1, 2, 4} {
		p, _ := Riccati(-0.5, 1, 1, 1, 0, 1, T, 1000*int(T))
		A := (gold + 1) / gold * math.Exp(math.Sqrt(5)*T)
		near(t, "closed form", p[0], (gold*A-gold-1)/(1+A), 1e-9)
	}
}

// The finite-difference solver agrees with p(0) x^2 + c(0) for a = 0,
// b = q = r = 1, sigma = 0.5, T = 1, where p(0) = tanh 1 and
// c(0) = sigma^2 log cosh 1.
func TestRegulatorFD(t *testing.T) {
	x, v := RegulatorFD(0, 1, 1, 1, 0.5, 0, 1, 4, 161, 4000)
	for i, xi := range x {
		if math.Abs(xi) > 2.01 {
			continue
		}
		want := math.Tanh(1)*xi*xi + 0.25*math.Log(math.Cosh(1))
		near(t, "v(0, x)", v[i], want, 2e-3)
		if math.Abs(xi-1) < 1e-9 {
			t.Logf("v(0, 1) = %.5f by differences, %.5f exact", v[i], want)
		}
	}
}

// The mean discounted payoff of stopping at the level b, by the formula, by
// the integral up to the horizon 50, and by simulation (exr:hjb-compute).
func TestPutStop(t *testing.T) {
	levels := []float64{60, 65, 70, 75, 80, 85}
	mean, se := PutStopSim(levels, 100, 0.05, 0.2, 100, 50, 5000, 20000, computeSeed)
	bestSim, bestF := 0, 0
	for j, b := range levels {
		f := PutStop(100, b, 0.05, 0.2, 100)
		tr := PutStopTruncated(100, b, 0.05, 0.2, 100, 50, 200000)
		inf := PutStopTruncated(100, b, 0.05, 0.2, 100, 4000, 4000000)
		t.Logf("b = %.0f: formula %.4f, up to 50 %.4f, simulated %.4f (se %.4f)", b, f, tr, mean[j], se[j])
		near(t, "integral to infinity", inf, f, 2e-3)
		near(t, "simulation", mean[j], tr, 4*se[j]+0.05)
		if f > PutStop(100, levels[bestF], 0.05, 0.2, 100) {
			bestF = j
		}
		if mean[j] > mean[bestSim] {
			bestSim = j
		}
	}
	near(t, "best level by the formula", levels[bestF], 70, 0)
	t.Logf("best level by simulation: %.0f", levels[bestSim])
}
