package estimate

import (
	"math"
	"math/rand/v2"
	"testing"
)

const reps = 200000

func TestS2Unbiased(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 2026))
	r := MonteCarlo(rng, Normal(10, 2), S2, 5, reps, 4)
	if math.Abs(r.Bias) > 4*r.BiasSE {
		t.Errorf("bias of S2 = %.4f, more than 4 standard errors %.4f", r.Bias, r.BiasSE)
	}
}

func TestSigmaHat2BeatsS2(t *testing.T) {
	// for normal data the exact values are 2 sigma^4/(n-1) = 8 and (2n-1) sigma^4/n^2 = 5.76
	rng := rand.New(rand.NewPCG(3, 2027))
	s := MonteCarlo(rng, Normal(0, 2), S2, 5, reps, 4)
	rng = rand.New(rand.NewPCG(3, 2027))
	h := MonteCarlo(rng, Normal(0, 2), SigmaHat2, 5, reps, 4)
	if h.MSE >= s.MSE {
		t.Errorf("MSE of sigma-hat^2 = %.3f is not below the MSE of S2 = %.3f", h.MSE, s.MSE)
	}
	for _, c := range []struct {
		name      string
		got, want float64
		se        float64
	}{{"S2", s.MSE, 8, s.MSESE}, {"sigma-hat^2", h.MSE, 5.76, h.MSESE}} {
		if math.Abs(c.got-c.want) > 4*c.se {
			t.Errorf("MSE of %s = %.3f, want %.3f within 4 x %.3f", c.name, c.got, c.want, c.se)
		}
	}
}

// TestSerialExact checks by enumeration that both serial-number estimators
// are unbiased: it averages them over all samples of 3 out of 1, ..., 12.
func TestSerialExact(t *testing.T) {
	const N = 12
	var sumMax, sumMean, count float64
	for a := 1; a <= N; a++ {
		for b := a + 1; b <= N; b++ {
			for c := b + 1; c <= N; c++ {
				x := []float64{float64(a), float64(b), float64(c)}
				sumMax += SerialMax(x)
				sumMean += SerialMean(x)
				count++
			}
		}
	}
	if count != 220 {
		t.Fatalf("count = %v, want C(12,3) = 220", count)
	}
	for name, s := range map[string]float64{"SerialMax": sumMax, "SerialMean": sumMean} {
		if math.Abs(s/count-N) > 1e-9 {
			t.Errorf("mean of %s = %v, want %d", name, s/count, N)
		}
	}
}

func TestSerialVariance(t *testing.T) {
	// the estimator from the maximum has the smaller variance: for n = 5 out of
	// N = 100 the exact variances are (N-n)(N+1)/(n(n+2)) = 274.1 and
	// (N-n)(N+1)/(3n) = 639.7
	rng := rand.New(rand.NewPCG(5, 100))
	m := MonteCarlo(rng, Serial(100), SerialMax, 5, reps, 100)
	a := MonteCarlo(rng, Serial(100), SerialMean, 5, reps, 100)
	if math.Abs(m.Var-274.14)/274.14 > 0.02 || math.Abs(a.Var-639.67)/639.67 > 0.02 {
		t.Errorf("variances %.1f and %.1f, want 274.1 and 639.7", m.Var, a.Var)
	}
	if math.Abs(m.Bias) > 4*m.BiasSE || math.Abs(a.Bias) > 4*a.BiasSE {
		t.Errorf("biases %.3f and %.3f are not within 4 standard errors", m.Bias, a.Bias)
	}
}

func TestUniformMax(t *testing.T) {
	// E max = n theta/(n+1); the MSE of (n+1)/n max is theta^2/(n(n+2))
	rng := rand.New(rand.NewPCG(7, 1))
	r := MonteCarlo(rng, Uniform(1), UniformMax, 10, reps, 1)
	if math.Abs(r.Bias) > 4*r.BiasSE || math.Abs(r.MSE-1.0/120) > 4*r.MSESE {
		t.Errorf("bias %.5f, MSE %.5f, want 0 and %.5f", r.Bias, r.MSE, 1.0/120)
	}
}

func TestMedian(t *testing.T) {
	if Median([]float64{3, 1, 2}) != 2 || Median([]float64{4, 1, 3, 2}) != 2.5 {
		t.Error("median of small samples")
	}
}
