package mle

import (
	"math"
	"math/rand/v2"
	"testing"
)

const euler = 0.57721566490153286

func TestPolygamma(t *testing.T) {
	cases := []struct{ got, want float64 }{
		{Digamma(1), -euler},
		{Digamma(0.5), -euler - 2*math.Ln2},
		{Digamma(10), 2.251752589066721},
		{Trigamma(1), math.Pi * math.Pi / 6},
		{Trigamma(0.5), math.Pi * math.Pi / 2},
	}
	for i, c := range cases {
		if math.Abs(c.got-c.want) > 1e-12 {
			t.Errorf("case %d: got %.15f, want %.15f", i, c.got, c.want)
		}
	}
}

func TestGammaShape(t *testing.T) {
	rng := rand.New(rand.NewPCG(4, 2026))
	const shape, rate = 2.5, 1.5
	x := GammaSample(rng, 500, shape, rate)
	a, b, se, p := GammaFit(x)
	if !p.Converged || len(p.Theta) > 10 {
		t.Fatalf("Newton took %d steps, converged %v", len(p.Theta)-1, p.Converged)
	}
	if math.Abs(a-shape) > 3*se {
		t.Errorf("shape %.4f is more than 3 standard errors (%.4f) from %v", a, se, shape)
	}
	if _, s, _ := GammaProfile(x)(a); math.Abs(s) > 1e-9 {
		t.Errorf("the score at the estimate is %g", s)
	}
	t.Logf("shape %.4f (se %.4f), rate %.4f, %d Newton steps", a, se, b, len(p.Theta)-1)
}

// In the gamma model the second derivative of the profile does not depend on
// the data, so Fisher scoring with the information -h is Newton's method.
func TestScoringMatchesNewton(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 2026))
	x := GammaSample(rng, 200, 4, 1)
	f := GammaProfile(x)
	info := func(a float64) float64 { _, _, h := f(a); return -h }
	pn := Newton(f, 1, nil, 1e-12, 100)
	ps := Newton(f, 1, info, 1e-12, 100)
	if math.Abs(pn.Last()-ps.Last()) > 1e-9 {
		t.Errorf("Newton %v and scoring %v differ", pn.Last(), ps.Last())
	}
}

var cauchyData = []float64{-5.1, -4.3, 0.2, 0.9, 6.4, 7.0}

func TestCauchyLocalMaximum(t *testing.T) {
	f := Cauchy(cauchyData)
	far := Newton(f, 9, nil, 1e-10, 200)
	near := Newton(f, 0.55, nil, 1e-10, 200) // the median of the data
	lf, sf, hf := f(far.Last())
	ln, _, _ := f(near.Last())
	if !far.Converged || math.Abs(sf) > 1e-8 || hf >= 0 {
		t.Fatalf("Newton from 9 did not stop at a local maximum: %v", far.Last())
	}
	if lf >= ln {
		t.Errorf("the local maximum %.4f (l = %.4f) should be below the global one %.4f (l = %.4f)",
			far.Last(), lf, near.Last(), ln)
	}
	if math.Abs(far.Last()-6.343) > 1e-3 || math.Abs(near.Last()-0.509) > 1e-3 {
		t.Errorf("maxima at %.4f and %.4f, want 6.343 and 0.509", far.Last(), near.Last())
	}
	sc := Newton(f, 9, CauchyInfo(len(cauchyData)), 1e-10, 200)
	t.Logf("from 9: Newton stops at %.4f (l = %.4f), scoring at %.4f; from the median: %.4f (l = %.4f)",
		far.Last(), lf, sc.Last(), near.Last(), ln)
}
