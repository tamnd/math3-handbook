package umptest

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/P2/dist"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

func sum(p []float64) float64 {
	s := 0.0
	for _, m := range p {
		s += m
	}
	return s
}

// Sections 4.1, 4.2 and 4.6: 10 and 22 failures of two machines.
func TestMachines(t *testing.T) {
	p := Binomial(32, 0.5)
	near(t, "ten or fewer", sum(p[:11]), 0.0251, 5e-5)
	near(t, "twice", 2*sum(p[:11]), 0.0501, 5e-5)
	near(t, "exactly 11", p[11], 0.0300, 5e-5)
	phi := Lower(p, 0.05)
	near(t, "size", Mean(p, phi), 0.05, 1e-12)
	near(t, "chance at 10", phi[10], 1, 1e-9)
	near(t, "chance at 11", phi[11], 0.830, 5e-4)
	near(t, "chance at 12", phi[12], 0, 1e-9)
	q := Binomial(32, 1.0/3)
	near(t, "power for the double rate", Mean(q, phi), 0.605, 5e-4)
	near(t, "power without a draw", Mean(q, Whole(phi)), 0.484, 5e-4)
	two := TwoSided(p, 0.05)
	for u := 0; u <= 9; u++ {
		near(t, "two-sided, low", two[u], 1, 1e-9)
		near(t, "two-sided, high", two[32-u], 1, 1e-9)
	}
	near(t, "two-sided at 10", two[10], 0.997, 5e-4)
	near(t, "two-sided at 22", two[22], 0.997, 5e-4)
	near(t, "two-sided at 11", two[11], 0, 1e-9)
}

// Section 4.2: two normal examples of the lemma.
func TestGeneralized(t *testing.T) {
	z := dist.NormalQuantile(0.975)
	near(t, "k1", math.Exp(-0.5)*math.Cosh(z), 2.196, 5e-4)
	near(t, "k2", math.Exp(-0.5)*math.Sinh(z)/z, 1.077, 5e-4)
	near(t, "power at 1", dist.NormalSF(z-1)+dist.NormalSF(z+1), 0.170, 5e-4)
	near(t, "one-sided power at 1", dist.NormalSF(dist.UpperZ(0.05)-1), 0.260, 5e-4)
	c := NormalBetween(1, 1, 0.05)
	near(t, "cut", c, 0.1033, 5e-5)
	near(t, "k", math.Exp(0.5)/(2*math.Cosh(c)), 0.820, 5e-4)
	near(t, "power at 0", 2*dist.NormalCDF(c)-1, 0.0823, 5e-5)
}

// Section 4.3: bioequivalence for the mean of n normal values.
func TestEquivalence(t *testing.T) {
	z := dist.UpperZ(0.05)
	for _, c := range []struct{ n, cut, power, cut2, power2 float64 }{
		{100, 0.0425, 0.329, 0.0355, 0.278},
		{200, 0.0837, 0.764, 0.0837, 0.763},
		{400, 0.1178, 0.981, 0.1178, 0.981},
	} {
		s := 1 / math.Sqrt(c.n)
		cut := NormalBetween(0.2, 1/c.n, 0.05)
		near(t, "cut", cut, c.cut, 5e-5)
		near(t, "power", 2*dist.NormalCDF(cut/s)-1, c.power, 5e-4)
		near(t, "cut of two tests", 0.2-z*s, c.cut2, 5e-5)
		near(t, "power of two tests", 2*dist.NormalCDF((0.2-z*s)/s)-1, c.power2, 5e-4)
	}
	if n := math.Pow(z/0.2, 2); n < 67 || n > 68 {
		t.Errorf("the two tests never reject up to n = %v", n)
	}
	p, q := Binomial(20, 0.3), Binomial(20, 0.7)
	phi := Between(p, q, 0.05)
	near(t, "size at 0.3", Mean(p, phi), 0.05, 1e-9)
	near(t, "size at 0.7", Mean(q, phi), 0.05, 1e-9)
}

// Section 4.4: a normal variance with 9 degrees of freedom.
func TestVariance(t *testing.T) {
	a, b := dist.ChiSquaredQuantile(0.025, 9), dist.ChiSquaredQuantile(0.975, 9)
	near(t, "equal lower", a, 2.700, 5e-4)
	near(t, "equal upper", b, 19.023, 5e-4)
	c, d := VarianceCuts(9, 0.05)
	near(t, "unbiased lower", c, 2.953, 5e-4)
	near(t, "unbiased upper", d, 20.305, 5e-4)
	near(t, "lower tail", dist.ChiSquaredCDF(c, 9), 0.0339, 5e-5)
	near(t, "upper tail", dist.ChiSquaredSF(d, 9), 0.0161, 5e-5)
	near(t, "same height", 4.5*math.Log(c)-c/2, 4.5*math.Log(d)-d/2, 1e-6)
	low, at := 1.0, 0.0
	for r := 0.5; r < 1.5; r += 0.001 {
		if v := VariancePower(9, a, b, r); v < low {
			low, at = v, r
		}
		if v := VariancePower(9, c, d, r); v < 0.05-1e-9 {
			t.Errorf("power %v of the unbiased test at %v", v, r)
		}
	}
	near(t, "lowest power", low, 0.0473, 5e-5)
	near(t, "place", at, 0.929, 2e-3)
	for _, r := range []struct{ ratio, equal, unbiased float64 }{
		{0.5, 0.202, 0.251}, {0.9, 0.048, 0.055}, {1.1, 0.062, 0.055}, {2, 0.393, 0.341},
	} {
		near(t, "equal tails", VariancePower(9, a, b, r.ratio), r.equal, 5e-4)
		near(t, "unbiased", VariancePower(9, c, d, r.ratio), r.unbiased, 5e-4)
	}
}

// Sections 4.6 and 4.10: 12 of 20 against 5 of 20, and 3 of 8 against 15 of 18.
func TestTables(t *testing.T) {
	p := Table(20, 20, 17, 0)
	near(t, "sum", sum(p), 1, 1e-12)
	near(t, "one side", sum(p[12:]), 0.0268, 5e-5)
	phi := Upper(p, 0.05)
	near(t, "chance at 11", phi[11], 0.3165, 5e-5)
	near(t, "chance at 12", phi[12], 1, 1e-9)
	a, b, c := PValues(p, 12)
	near(t, "double", a, 0.0536, 5e-5)
	near(t, "chance", b, 0.0536, 5e-5)
	near(t, "distance", c, 0.0536, 5e-5)
	two := TwoSided(p, 0.05)
	near(t, "two-sided at 12", two[12], 0.919, 5e-4)
	near(t, "two-sided at 5", two[5], 0.919, 5e-4)
	near(t, "two-sided at 13", two[13], 1, 1e-9)

	q := Table(8, 18, 18, 0)
	near(t, "mean", Mean(q, []float64{0, 1, 2, 3, 4, 5, 6, 7, 8}), 72.0/13, 1e-9)
	a, b, c = PValues(q, 3)
	near(t, "double", a, 0.0642, 5e-5)
	near(t, "chance", b, 0.0601, 5e-5)
	near(t, "distance", c, 0.0321, 5e-5)
	near(t, "chance of 8", q[8], 0.0280, 5e-5)
	two = TwoSided(q, 0.05)
	near(t, "unbiased at 3", two[3], 0.725, 5e-4)
	near(t, "unbiased at 8", two[8], 0.927, 5e-4)
}

func TestTablePower(t *testing.T) {
	best := func(p []float64) []float64 { return Upper(p, 0.05) }
	whole := func(p []float64) []float64 { return Whole(Upper(p, 0.05)) }
	near(t, "size", TablePower(20, 20, 0.3, 0.3, best), 0.05, 1e-9)
	for _, c := range []struct {
		n           int
		best, whole float64
	}{{10, 0.456, 0.329}, {20, 0.729, 0.610}, {40, 0.943, 0.909}} {
		near(t, "best", TablePower(c.n, c.n, 0.6, 0.25, best), c.best, 5e-4)
		near(t, "whole", TablePower(c.n, c.n, 0.6, 0.25, whole), c.whole, 5e-4)
	}
	// Exercise: the size of the test without a draw for two groups of 20.
	top, at := 0.0, 0.0
	for i := 1; i < 200; i++ {
		p := float64(i) / 200
		if v := TablePower(20, 20, p, p, whole); v > top {
			top, at = v, p
		}
	}
	near(t, "size", top, 0.0266, 5e-5)
	near(t, "place", math.Min(at, 1-at), 0.32, 0.006)
	near(t, "size at 0.05", TablePower(20, 20, 0.05, 0.05, whole), 0.0010, 5e-5)
	near(t, "size at 0.1", TablePower(20, 20, 0.1, 0.1, whole), 0.0084, 5e-5)
	near(t, "size at 0.5", TablePower(20, 20, 0.5, 0.5, whole), 0.0213, 5e-5)
}

// Section 4.7: six batches of five values.
func TestBatches(t *testing.T) {
	f := 11271.5 / 2451.25
	near(t, "F", f, 4.60, 5e-3)
	near(t, "p-value", dist.FSF(f, 5, 24), 0.0044, 5e-5)
	c := dist.UpperF(0.05, 5, 24)
	near(t, "cut", c, 2.621, 5e-4)
	near(t, "power for equal variances", dist.FSF(c/6, 5, 24), 0.818, 5e-4)
}

// Section 4.9: errors of the best tests.
func TestErrors(t *testing.T) {
	rho := Affinity(2)
	near(t, "error sum", 2*dist.NormalSF(1), 0.3173, 5e-5)
	near(t, "affinity", rho, 0.6065, 5e-5)
	near(t, "affinity of 100 values", math.Pow(Affinity(0.2), 100), rho, 1e-12)
	near(t, "lower", 1-math.Sqrt(1-rho*rho), 0.2049, 5e-5)
	near(t, "half square", rho*rho/2, 0.1839, 5e-5)
	near(t, "bound from the relative entropy", math.Exp(-2)/2, 0.0677, 5e-5)
	near(t, "divergence", Divergence(0.5, 0.6), 0.0204, 5e-5)
	near(t, "divergence back", Divergence(0.6, 0.5), 0.0201, 5e-5)
	for _, c := range []struct {
		n    int
		rate float64
	}{{100, 0.0103}, {500, 0.0124}, {2000, 0.0151}} {
		e := SecondError(c.n, 0.5, 0.6, 0.05)
		near(t, "rate", -math.Log(e)/float64(c.n), c.rate, 5e-5)
	}
	near(t, "error for 100 tosses", SecondError(100, 0.5, 0.6, 0.05), 0.359, 5e-4)
}

// The numbers of the exercises.
func TestExercises(t *testing.T) {
	p := Binomial(15, 1.0/3)
	near(t, "3 of 15", sum(p[:4]), 0.209, 5e-4)
	a, b := VarianceCuts(2, 0.05)
	near(t, "lower rate cut", a/2, 0.0424, 5e-5)
	near(t, "upper rate cut", b/2, 4.765, 5e-4)
	near(t, "lower tail", 1-math.Exp(-a/2), 0.0415, 5e-5)
	near(t, "upper tail", math.Exp(-b/2), 0.0085, 5e-5)
	near(t, "t, n = 5", MeanTLength(5, 0.05), 2.334, 5e-4)
	near(t, "t, n = 20", MeanTLength(20, 0.05), 0.924, 5e-4)
	z := dist.UpperZ(0.025)
	near(t, "z, n = 5", 2*z/math.Sqrt(5), 1.753, 5e-4)
	near(t, "z, n = 20", 2*z/math.Sqrt(20), 0.877, 5e-4)
	m := Binomial(20, 0.5)
	near(t, "McNemar", 2*sum(m[:6]), 0.0414, 5e-5)
	near(t, "McNemar at 6", TwoSided(m, 0.05)[6], 0.116, 5e-4)
	lo, hi := 0.1611847, 0.5000776 // ends of the interval for a binomial chance
	q, r := Binomial(32, lo), Binomial(32, hi)
	near(t, "upper tail at the lower end", sum(q[10:]), 0.025, 1e-6)
	near(t, "lower tail at the upper end", sum(r[:11]), 0.025, 1e-6)
	near(t, "ratio, lower end", lo/(1-lo), 0.192, 5e-4)
	near(t, "ratio, upper end", hi/(1-hi), 1.0003, 5e-5)
	near(t, "affinity at 1", Affinity(1), 0.882, 5e-4)
}
