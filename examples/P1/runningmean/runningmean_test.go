package runningmean

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestCauchyHalfOutside(t *testing.T) {
	// For the standard Cauchy law, P(|X| > 1) = 1 - (2/pi) arctan 1 = 1/2.
	rng := rand.New(rand.NewPCG(2026, 4))
	n, far := 200000, 0
	for i := 0; i < n; i++ {
		if math.Abs(Cauchy(rng)) > 1 {
			far++
		}
	}
	if f := float64(far) / float64(n); math.Abs(f-0.5) > 0.01 {
		t.Errorf("fraction of Cauchy samples outside [-1, 1] = %v, want about 1/2", f)
	}
}

func TestNormalMeanSettles(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 4))
	m := Means(rng, 1000000, Normal)
	// The mean of 10^6 standard normal samples has the standard deviation 0.001.
	if x := m[len(m)-1]; math.Abs(x) > 0.005 {
		t.Errorf("normal running mean after 10^6 samples = %v, want within 0.005 of 0", x)
	}
}

func TestCauchyMeanDoesNotSettle(t *testing.T) {
	// The mean of n standard Cauchy samples is again standard Cauchy, so for each
	// n it lies outside [-1, 1] with probability 1/2. For normal samples this
	// probability tends to 0.
	rng := rand.New(rand.NewPCG(2026, 4))
	c := FarFraction(rng, 400, 1000, Cauchy)
	g := FarFraction(rng, 400, 1000, Normal)
	if c < 0.4 || c > 0.6 {
		t.Errorf("Cauchy runs ending outside [-1, 1]: %v, want about 1/2", c)
	}
	if g != 0 {
		t.Errorf("normal runs ending outside [-1, 1]: %v, want 0", g)
	}
	t.Logf("runs of 1000 samples ending outside [-1, 1]: Cauchy %d of 400, normal %d of 400",
		int(math.Round(400*c)), int(math.Round(400*g)))
}

func TestTable(t *testing.T) {
	// The running means at n = 10, 100, ..., 10^6 for one run of each law, as in
	// the table of P1 Chapter 4.
	const n = 1000000
	c := Means(rand.New(rand.NewPCG(2026, 4)), n, Cauchy)
	g := Means(rand.New(rand.NewPCG(2026, 4)), n, Normal)
	for k := 10; k <= n; k *= 10 {
		t.Logf("n = %7d  Cauchy %10.4f  normal %8.4f", k, c[k-1], g[k-1])
	}
}
