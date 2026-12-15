package bertrand

import (
	"math"
	"math/rand/v2"
	"testing"
)

const n = 1_000_000

func TestLengthsInRange(t *testing.T) {
	r := rand.New(rand.NewPCG(2026, 1))
	for k, m := range Models {
		for i := 0; i < 1000; i++ {
			if c := m(r); c < 0 || c > 2 {
				t.Fatalf("%s: chord length %g outside [0, 2]", Names[k], c)
			}
		}
	}
}

// The fraction of long chords is a mean of n independent indicators, so its
// standard deviation is sqrt(p(1-p)/n), at most 0.0005. We allow 5 of them.
func TestFrequencies(t *testing.T) {
	for k, m := range Models {
		r := rand.New(rand.NewPCG(2026, 7))
		freq, mean := Simulate(m, n, r)
		sd := math.Sqrt(Exact[k] * (1 - Exact[k]) / n)
		if math.Abs(freq-Exact[k]) > 5*sd {
			t.Errorf("%s: frequency %.5f, exact %.5f", Names[k], freq, Exact[k])
		}
		if math.Abs(mean-MeanLength[k]) > 0.003 {
			t.Errorf("%s: mean length %.5f, exact %.5f", Names[k], mean, MeanLength[k])
		}
		t.Logf("%-9s  frequency %.4f  exact %.4f  mean length %.4f  exact %.4f",
			Names[k], freq, Exact[k], mean, MeanLength[k])
	}
}
