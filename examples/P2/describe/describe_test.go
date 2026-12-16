package describe

import (
	"math"
	"math/rand/v2"
	"testing"
)

func close(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

// sleep holds the ten differences of Student's sleep table, in hours.
var sleep = []float64{1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4}

func TestWelfordAgreesWithTwoPass(t *testing.T) {
	var w Welford
	xs := make([]float64, 100)
	for i := range xs {
		xs[i] = float64(i + 1)
		w.Add(xs[i])
	}
	m, v := TwoPass(xs)
	// For 1, ..., n the variance with divisor n - 1 is n(n + 1)/12.
	if !close(m, 50.5, 1e-12) || !close(v, 100.0*101/12, 1e-9) {
		t.Errorf("two-pass: mean %v, variance %v", m, v)
	}
	if !close(w.Mean(), m, 1e-12) || !close(w.Variance(), v, 1e-9) || w.N() != 100 {
		t.Errorf("Welford: mean %v, variance %v, want %v, %v", w.Mean(), w.Variance(), m, v)
	}
}

func TestEmpty(t *testing.T) {
	var w Welford
	if !math.IsNaN(w.Mean()) || !math.IsNaN(w.Variance()) {
		t.Error("an empty sample has no mean and no variance")
	}
	w.Add(3)
	if w.Mean() != 3 || !math.IsNaN(w.Variance()) {
		t.Error("one value has a mean and no sample variance")
	}
}

func TestLargeMean(t *testing.T) {
	// The values 10^9 + 4, 7, 13, 16 have the mean 10^9 + 10 and the sample
	// variance (36 + 9 + 9 + 36)/3 = 30.
	xs := []float64{1e9 + 4, 1e9 + 7, 1e9 + 13, 1e9 + 16}
	var w Welford
	for _, x := range xs {
		w.Add(x)
	}
	_, one := OnePass(xs)
	t.Logf("variance: Welford %.10g, one pass %.10g, true 30", w.Variance(), one)
	if !close(w.Variance(), 30, 30e-6) {
		t.Errorf("Welford variance %v, want 30 to 6 digits", w.Variance())
	}
	if close(one, 30, 1) {
		t.Errorf("one pass gave %v; the test expects it to lose the digits", one)
	}
}

func TestLargeMeanRandom(t *testing.T) {
	// 10^5 values 10^9 + Z with Z standard normal. Subtracting 10^9 is exact
	// here, so the two-pass variance of the shifted values is a true reference.
	rng := rand.New(rand.NewPCG(1962, 1))
	n := 100000
	xs := make([]float64, n)
	shifted := make([]float64, n)
	var w Welford
	for i := range xs {
		xs[i] = 1e9 + rng.NormFloat64()
		shifted[i] = xs[i] - 1e9
		w.Add(xs[i])
	}
	_, ref := TwoPass(shifted)
	_, one := OnePass(xs)
	t.Logf("variance: reference %.8f, Welford %.8f, one pass %.8f", ref, w.Variance(), one)
	if !close(w.Variance(), ref, 1e-6*ref) {
		t.Errorf("Welford %v, reference %v", w.Variance(), ref)
	}
	if close(one, ref, 1e-2) {
		t.Errorf("one pass %v is too good; reference %v", one, ref)
	}
}

func TestQuantilesOneToHundred(t *testing.T) {
	s := make([]float64, 100)
	for i := range s {
		s[i] = float64(i + 1)
	}
	inv := map[float64]float64{0.01: 1, 0.25: 25, 0.5: 50, 0.505: 51, 0.75: 75, 1: 100}
	for p, want := range inv {
		if got := QuantileInverse(s, p); got != want {
			t.Errorf("QuantileInverse(%v) = %v, want %v", p, got, want)
		}
	}
	lin := map[float64]float64{0: 1, 0.25: 25.75, 0.5: 50.5, 0.75: 75.25, 1: 100}
	for p, want := range lin {
		if got := QuantileLinear(s, p); !close(got, want, 1e-12) {
			t.Errorf("QuantileLinear(%v) = %v, want %v", p, got, want)
		}
	}
	if f := FiveNumber(s); f != [5]float64{1, 25.5, 50.5, 75.5, 100} {
		t.Errorf("FiveNumber = %v", f)
	}
}

func TestSleep(t *testing.T) {
	var w Welford
	for _, x := range sleep {
		w.Add(x)
	}
	sd := math.Sqrt(w.Variance())
	if !close(w.Mean(), 1.58, 1e-12) || !close(sd, 1.2300, 5e-5) {
		t.Errorf("mean %v, sd %v", w.Mean(), sd)
	}
	if f := FiveNumber(sleep); !close(f[1], 1.0, 1e-12) || f[2] != 1.3 || f[3] != 1.8 || f[0] != 0 || f[4] != 4.6 {
		t.Errorf("five numbers %v", f)
	}
	if tm := TrimmedMean(sleep, 0.1); !close(tm, 1.4, 1e-12) {
		t.Errorf("10%% trimmed mean %v, want 1.4", tm)
	}
	if m := MAD(sleep); !close(m, 0.4, 1e-12) {
		t.Errorf("MAD %v, want 0.4", m)
	}
	t.Logf("sleep: mean %.4f sd %.4f median %.2f trimmed %.2f MAD %.2f scaled MAD %.4f bandwidth %.4f",
		w.Mean(), sd, Median(sleep), TrimmedMean(sleep, 0.1), MAD(sleep), MADNormal*MAD(sleep), Bandwidth(sleep))
}

func TestSchoolQuartiles(t *testing.T) {
	// The homework times of S13: the quartiles are 26 and 36, the median 30.5.
	xs := []float64{31, 25, 44, 20, 35, 28, 40, 22, 33, 27, 37, 30}
	if f := FiveNumber(xs); f != [5]float64{20, 26, 30.5, 36, 44} {
		t.Errorf("FiveNumber = %v", f)
	}
	odd := []float64{3, 5, 6, 8, 9, 10, 12, 13, 15, 18, 20}
	if f := FiveNumber(odd); f != [5]float64{3, 6, 10, 15, 20} {
		t.Errorf("FiveNumber = %v", f)
	}
}

func TestTrimmedMeanResists(t *testing.T) {
	// One wild value moves the mean far and the trimmed mean not at all.
	xs := []float64{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
	ys := []float64{1, 2, 3, 4, 5, 6, 7, 8, 9, 1000}
	if TrimmedMean(xs, 0.1) != TrimmedMean(ys, 0.1) {
		t.Error("the trimmed mean moved")
	}
	if TrimmedMean(xs, 0) != 5.5 {
		t.Error("alpha = 0 must give the mean")
	}
}

func TestMADNormal(t *testing.T) {
	// For a large normal sample with sigma = 2, MADNormal * MAD is near 2.
	rng := rand.New(rand.NewPCG(1974, 2))
	xs := make([]float64, 200000)
	for i := range xs {
		xs[i] = 5 + 2*rng.NormFloat64()
	}
	if s := MADNormal * MAD(xs); !close(s, 2, 0.02) {
		t.Errorf("scaled MAD %v, want about 2", s)
	}
}

func TestKDEIsDensity(t *testing.T) {
	h := Bandwidth(sleep)
	area := 0.0
	step := 0.001
	for x := -10.0; x <= 15; x += step {
		area += KDE(sleep, h, x) * step
	}
	if !close(area, 1, 1e-6) {
		t.Errorf("area under the estimate %v, want 1", area)
	}
}

func TestDKWBand(t *testing.T) {
	if e := DKWBand(100, 0.05); !close(e, 0.1358, 1e-4) {
		t.Errorf("band for n = 100: %v", e)
	}
	rng := rand.New(rand.NewPCG(1990, 7))
	miss := BandMisses(rng, 100, 20000, 0.05)
	t.Logf("samples of 100 whose F_n leaves the 95%% band: %.4f", miss)
	if miss > 0.06 {
		t.Errorf("miss rate %v, want at most about 0.05", miss)
	}
}
