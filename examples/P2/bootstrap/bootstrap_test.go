package bootstrap

import (
	"math"
	"math/rand/v2"
	"testing"
)

// the sleep data of Student (1908), the second drug minus the first
var sleep = []float64{1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4}

func TestEnumerateThree(t *testing.T) {
	ms := Enumerate(3)
	if len(ms) != 10 {
		t.Fatalf("%d resamples of 3 points, want 10", len(ms))
	}
	count := map[float64]int{}
	var total float64
	for _, m := range ms {
		total += m.Prob
		count[math.Round(27*m.Prob)]++
	}
	if math.Abs(total-1) > 1e-12 {
		t.Errorf("probabilities add to %v", total)
	}
	if count[6] != 1 || count[3] != 6 || count[1] != 3 {
		t.Errorf("weights times 27: %v, want one 6, six 3 and three 1", count)
	}
}

func TestEnumerateCount(t *testing.T) {
	// the number of resamples is the binomial coefficient C(2n-1, n)
	for n, want := range map[int]int{1: 1, 2: 3, 4: 35, 5: 126, 6: 462} {
		if got := len(Enumerate(n)); got != want {
			t.Errorf("n = %d: %d resamples, want %d", n, got, want)
		}
	}
}

func TestExactBootstrapMean(t *testing.T) {
	// the bootstrap law of the mean has the mean xbar and the variance sigma-hat^2/n
	x := []float64{1, 2, 6}
	var m1, m2 float64
	for _, m := range Enumerate(3) {
		var s float64
		for i, c := range m.Counts {
			s += float64(c) * x[i]
		}
		s /= 3
		m1 += m.Prob * s
		m2 += m.Prob * s * s
	}
	if math.Abs(m1-3) > 1e-12 || math.Abs(m2-m1*m1-14.0/9) > 1e-12 {
		t.Errorf("mean %v variance %v, want 3 and 14/9", m1, m2-m1*m1)
	}
}

func TestJackknifeMean(t *testing.T) {
	// the jackknife variance of the mean is s^2/n exactly, and its bias is 0
	_, bias, se := Jackknife(sleep, Mean)
	if math.Abs(se-MeanSE(sleep)) > 1e-12 || math.Abs(bias) > 1e-12 {
		t.Errorf("jackknife se %v bias %v, want %v and 0", se, bias, MeanSE(sleep))
	}
}

func TestJackknifeVariance(t *testing.T) {
	// the jackknife bias correction turns the plug-in variance into S^2
	_, bias, _ := Jackknife(sleep, PlugInVariance)
	_, s2 := MeanVar(sleep)
	if got := PlugInVariance(sleep) - bias; math.Abs(got-s2) > 1e-12 {
		t.Errorf("corrected variance %v, want S^2 = %v", got, s2)
	}
}

func TestJackknifeMedian(t *testing.T) {
	// for even n the leave-one-out medians take the two middle values only
	loo, _, se := Jackknife(sleep, Median)
	for _, v := range loo {
		if v != 1.3 {
			t.Errorf("leave-one-out median %v, want 1.3", v)
		}
	}
	if se != 0 {
		t.Errorf("jackknife se of the median %v, want 0 (the middle values tie)", se)
	}
}

func TestStandardErrorMean(t *testing.T) {
	// the ideal bootstrap standard error of the mean is sigma-hat/sqrt(n)
	rng := rand.New(rand.NewPCG(9, 2026))
	const B = 40000
	se := StandardError(Replicates(rng, sleep, Mean, B))
	want := math.Sqrt(PlugInVariance(sleep) / 10)
	// the Monte Carlo error of a standard deviation is about se/sqrt(2B)
	if math.Abs(se-want) > 4*want/math.Sqrt(2*B) {
		t.Errorf("bootstrap se %v, want %v", se, want)
	}
}

func TestPercentileInvariance(t *testing.T) {
	// the percentile interval for exp(mean) is exp of the interval for the mean
	lo, hi := Percentile(rand.New(rand.NewPCG(1, 2)), sleep, Mean, 2000, 0.05)
	expMean := func(x []float64) float64 { return math.Exp(Mean(x)) }
	elo, ehi := Percentile(rand.New(rand.NewPCG(1, 2)), sleep, expMean, 2000, 0.05)
	if math.Abs(math.Exp(lo)-elo) > 1e-12 || math.Abs(math.Exp(hi)-ehi) > 1e-12 {
		t.Errorf("exp of [%v, %v] is not [%v, %v]", lo, hi, elo, ehi)
	}
}

func TestBootstrapTCovers(t *testing.T) {
	lo, hi := BootstrapT(rand.New(rand.NewPCG(4, 4)), sleep, Mean, MeanSE, 2000, 0.05)
	if !(lo < 1.58 && 1.58 < hi && hi-1.58 > 1.58-lo) {
		t.Errorf("bootstrap-t interval [%v, %v] should contain 1.58 and lean to the right", lo, hi)
	}
}

func TestMaxAtom(t *testing.T) {
	// P*(X*_(n) = X_(n)) = 1 - (1 - 1/n)^n for distinct values
	rng := rand.New(rand.NewPCG(5, 5))
	const n, B = 20, 100000
	x := make([]float64, n)
	for i := range x {
		x[i] = rng.Float64()
	}
	top, hits := Max(x), 0
	for range B {
		if Max(Resample(rng, x)) == top {
			hits++
		}
	}
	p := 1 - math.Pow(1-1.0/n, n)
	if got := float64(hits) / B; math.Abs(got-p) > 4*math.Sqrt(p*(1-p)/B) {
		t.Errorf("atom at the maximum %v, want %v", got, p)
	}
}
