package galton

import (
	"math"
	"math/rand/v2"
	"testing"
)

func die(r *rand.Rand) float64  { return float64(r.IntN(6) + 1) }
func expo(r *rand.Rand) float64 { return r.ExpFloat64() }

func TestBoardMatchesBinomial(t *testing.T) {
	// 10000 balls through 12 rows: the counts agree with the binomial law, by
	// the chi-squared statistic with 12 degrees of freedom (its 0.999 quantile
	// is 32.9).
	const rows, balls = 12, 10000
	counts := Board(rand.New(rand.NewPCG(2026, 1)), rows, balls)
	pmf := BinomialPMF(rows, 0.5)
	total, chi2 := 0, 0.0
	sd := math.Sqrt(float64(rows)) / 2
	for k, c := range counts {
		total += c
		e := balls * pmf[k]
		chi2 += (float64(c) - e) * (float64(c) - e) / e
		normal := balls * (Phi((float64(k)+0.5-6)/sd) - Phi((float64(k)-0.5-6)/sd))
		t.Logf("bin %2d: %5d balls, binomial %7.1f, normal %7.1f", k, c, e, normal)
	}
	t.Logf("chi-squared statistic %.2f", chi2)
	if total != balls {
		t.Fatalf("the bins hold %d balls, want %d", total, balls)
	}
	if chi2 > 32.9 {
		t.Errorf("chi-squared statistic %.2f is above 32.9", chi2)
	}
}

func TestBinomialPMF(t *testing.T) {
	pmf := BinomialPMF(10, 0.3)
	s := 0.0
	for _, p := range pmf {
		s += p
	}
	if math.Abs(s-1) > 1e-12 || math.Abs(pmf[3]-0.266827932) > 1e-9 {
		t.Errorf("sum %v, P(S = 3) = %v; want 1 and 0.266827932", s, pmf[3])
	}
}

func TestSupDistanceExact(t *testing.T) {
	// For the samples 1, 2, 3, 4 and F the uniform law on [0, 4], the
	// empirical function is 1/4 above F just after each sample.
	F := func(x float64) float64 { return min(max(x/4, 0), 1) }
	if d := SupDistance([]float64{3, 1, 4, 2}, F); math.Abs(d-0.25) > 1e-12 {
		t.Errorf("SupDistance = %v, want 0.25", d)
	}
}

// berryEsseen returns 0.4748 rho / (sigma^3 sqrt(n)).
func berryEsseen(rho, sigma float64, n int) float64 {
	return 0.4748 * rho / (sigma * sigma * sigma * math.Sqrt(float64(n)))
}

func TestStandardizedSums(t *testing.T) {
	// Sums of dice and of exponentials, 100000 samples each. The distance to
	// Phi falls with n, and it stays below the Berry-Esseen bound plus the
	// sampling error 0.0085 of the empirical function (the DKW inequality
	// with the risk 1e-6).
	const reps = 100000
	type law struct {
		name           string
		draw           func(*rand.Rand) float64
		mu, sigma, rho float64
	}
	laws := []law{
		{"dice", die, 3.5, math.Sqrt(35.0 / 12), 38.25 / 6},
		{"exponential", expo, 1, 1, 12/math.E - 2},
	}
	for li, l := range laws {
		prev := 1.0
		for i, n := range []int{1, 5, 20, 100} {
			rng := rand.New(rand.NewPCG(2026, uint64(100*li+i)))
			z := StandardizedSums(rng, n, reps, l.draw, l.mu, l.sigma)
			mean, sq := 0.0, 0.0
			for _, x := range z {
				mean += x
				sq += x * x
			}
			mean /= reps
			sq /= reps
			d := SupDistance(z, Phi)
			be := berryEsseen(l.rho, l.sigma, n)
			t.Logf("%-11s n = %3d: mean %+.4f, second moment %.4f, distance to Phi %.4f, Berry-Esseen %.4f", l.name, n, mean, sq, d, be)
			if math.Abs(mean) > 0.02 || math.Abs(sq-1) > 0.03 {
				t.Errorf("%s n = %d: mean %v and second moment %v, want 0 and 1", l.name, n, mean, sq)
			}
			if d > be+0.0085 {
				t.Errorf("%s n = %d: distance %v above the bound %v", l.name, n, d, be+0.0085)
			}
			if d >= prev {
				t.Errorf("%s n = %d: distance %v did not fall", l.name, n, d)
			}
			prev = d
		}
	}
}

func TestCoverage(t *testing.T) {
	// The interval mean +- 1.96 s / sqrt(n) for exponential data: its coverage
	// is below 0.95 for n = 5 and close to 0.95 for n = 1000.
	for i, c := range []struct {
		n      int
		lo, hi float64
	}{{5, 0.80, 0.90}, {30, 0.90, 0.945}, {1000, 0.94, 0.96}} {
		cov := Coverage(rand.New(rand.NewPCG(2026, uint64(200+i))), 10000, c.n, expo, 1)
		t.Logf("exponential data, n = %4d: coverage %.4f", c.n, cov)
		if cov < c.lo || cov > c.hi {
			t.Errorf("n = %d: coverage %v, want in [%v, %v]", c.n, cov, c.lo, c.hi)
		}
	}
}

func TestBoardHundredRows(t *testing.T) {
	// 100000 balls through 100 rows (the exercise exr:clt-galton). The middle
	// bin holds about 100000 C(100, 50) / 2^100 = 7958.9 balls, and the local
	// form of de Moivre and Laplace gives 100000 phi(0) / 5 = 7978.8.
	const rows, balls = 100, 100000
	counts := Board(rand.New(rand.NewPCG(2026, 2)), rows, balls)
	pmf := BinomialPMF(rows, 0.5)
	chi2, df := 0.0, 0
	for k, c := range counts {
		e := balls * pmf[k]
		if e < 5 {
			continue // bins with tiny expected counts are left out of the statistic
		}
		df++
		chi2 += (float64(c) - e) * (float64(c) - e) / e
	}
	local := balls * math.Exp(0) / math.Sqrt(2*math.Pi) / 5
	t.Logf("bin 50: %d balls, binomial %.1f, local form %.1f", counts[50], balls*pmf[50], local)
	t.Logf("chi-squared statistic %.2f over %d bins", chi2, df)
	if math.Abs(float64(counts[50])-balls*pmf[50]) > 5*math.Sqrt(balls*pmf[50]) {
		t.Errorf("bin 50 holds %d balls, far from %.1f", counts[50], balls*pmf[50])
	}
	if chi2 > float64(df)+6*math.Sqrt(2*float64(df)) {
		t.Errorf("chi-squared statistic %.2f is too large for %d bins", chi2, df)
	}
}

func TestBernoulliTenth(t *testing.T) {
	// Bernoulli variables with p = 0.1 (the exercise exr:clt-sup-distance).
	// The distance to Phi stays below the Berry-Esseen bound 1.298 / sqrt(n)
	// plus the sampling error.
	const reps, p = 100000, 0.1
	bern := func(r *rand.Rand) float64 {
		if r.Float64() < p {
			return 1
		}
		return 0
	}
	sigma := math.Sqrt(p * (1 - p))
	rho := p * (1 - p) * (p*p + (1-p)*(1-p))
	for i, n := range []int{10, 100, 1000} {
		z := StandardizedSums(rand.New(rand.NewPCG(2026, uint64(300+i))), n, reps, bern, p, sigma)
		d := SupDistance(z, Phi)
		be := berryEsseen(rho, sigma, n)
		t.Logf("Bernoulli 0.1, n = %4d: distance %.4f, sqrt(n) times distance %.3f, Berry-Esseen %.4f", n, d, d*math.Sqrt(float64(n)), be)
		if d > be+0.0085 {
			t.Errorf("n = %d: distance %v above the bound %v", n, d, be+0.0085)
		}
	}
}
