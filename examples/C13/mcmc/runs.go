package mcmc

import (
	"math"
	"math/rand/v2"
)

// The seeded experiments of Chapter 7. The program numbers prints them and
// the test TestSeededNumbers checks the values that the text quotes.

// Stats holds the summary of one seeded run.
type Stats struct {
	Acc     float64   // fraction of accepted proposals
	AccSE   float64   // batch-means standard error of Acc, when recorded
	Mean    float64   // ergodic mean of the observed function
	SE      float64   // batch-means standard error of Mean
	NSE2    float64   // n times SE squared, an estimate of the asymptotic variance
	Stay    int       // longest stay at one point: longest run of rejections plus 1
	Running []float64 // running means after 1000 and 10000 steps, when recorded
	ACF     []float64 // autocorrelations at lags 0, 1, 2, 3, when recorded
	ACFSE   []float64 // batch-means standard errors of ACF (ACFSE[0] = 0), when recorded
}

func seeded(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

// BananaRun runs random walk Metropolis on the banana density with step h,
// from (0, 0), for 100000 steps with seed (2026, 71), and observes y.
func BananaRun(h float64) Stats {
	r := seeded(2026, 71)
	const n = 100000
	x := []float64{0, 0}
	y := make([]float64, 2)
	lx := BananaLog(x)
	ys := make([]float64, n)
	ind := make([]float64, n)
	acc, run, longest := 0, 0, 0
	for k := 0; k < n; k++ {
		var ok bool
		lx, ok = RWMStep(BananaLog, x, lx, h, y, r)
		if ok {
			ind[k] = 1
			acc++
			run = 0
		} else {
			run++
			longest = max(longest, run)
		}
		ys[k] = x[1]
	}
	m, se := BatchMeans(ys, 50)
	_, ase := BatchMeans(ind, 50)
	run1000, run10000 := 0.0, 0.0
	for k, v := range ys[:10000] {
		run10000 += v
		if k < 1000 {
			run1000 += v
		}
	}
	return Stats{Acc: float64(acc) / n, AccSE: ase, Mean: m, SE: se, NSE2: n * se * se, Stay: longest + 1,
		Running: []float64{run1000 / 1000, run10000 / 10000}}
}

// IndepRun runs the independence sampler for the density x e^{-x} with
// proposal Exp(beta), from x = 1, for 100000 steps with seed (2026, 73).
func IndepRun(beta float64) Stats {
	r := seeded(2026, 73)
	const n = 100000
	x := 1.0
	xs := make([]float64, n)
	ind := make([]float64, n)
	acc, run, longest := 0, 0, 0
	for k := 0; k < n; k++ {
		var ok bool
		x, ok = IndepStep(x, beta, r)
		if ok {
			ind[k] = 1
			acc++
			run = 0
		} else {
			run++
			longest = max(longest, run)
		}
		xs[k] = x
	}
	m, se := BatchMeans(xs, 50)
	_, ase := BatchMeans(ind, 50)
	return Stats{Acc: float64(acc) / n, AccSE: ase, Mean: m, SE: se, NSE2: n * se * se, Stay: longest + 1}
}

// GibbsRun runs the Gibbs sampler for the standard bivariate normal with
// correlation rho, from (0, 0), for 1000000 sweeps (systematic scan) or
// 1000000 single updates (random scan), with seed (2026, 75), and observes x.
func GibbsRun(rho float64, random bool) Stats { return GibbsRunSeed(rho, random, 75) }

// GibbsRunSeed is GibbsRun with the seed (2026, b).
func GibbsRunSeed(rho float64, random bool, b uint64) Stats {
	r := seeded(2026, b)
	const n = 1000000
	xs := make([]float64, n)
	x, y := 0.0, 0.0
	for k := 0; k < n; k++ {
		if random {
			x, y = GibbsRandom(rho, x, y, r)
		} else {
			x, y = GibbsSystematic(rho, x, y, r)
		}
		xs[k] = x
	}
	m, se := BatchMeans(xs, 100)
	return Stats{Acc: 1, Mean: m, SE: se, NSE2: n * se * se, ACF: ACF(xs, 3), ACFSE: ACFSE(xs, 3, 100)}
}

// SliceRun runs a slice sampler for Exp(1), from x = 1, for 1000000 steps
// with seed (2026, 76). With stepping false it uses the exact slice; with
// stepping true it uses stepping out (w = 1, m = 10) and shrinkage.
func SliceRun(stepping bool) Stats { return SliceRunSeed(stepping, 76) }

// SliceRunSeed is SliceRun with the seed (2026, b).
func SliceRunSeed(stepping bool, b uint64) Stats {
	r := seeded(2026, b)
	const n = 1000000
	xs := make([]float64, n)
	x := 1.0
	lf := func(t float64) float64 {
		if t < 0 {
			return math.Inf(-1)
		}
		return -t
	}
	for k := 0; k < n; k++ {
		if stepping {
			x = SliceStep(lf, x, 1, 10, r)
		} else {
			x = SliceExp(x, r)
		}
		xs[k] = x
	}
	m, se := BatchMeans(xs, 100)
	return Stats{Acc: 1, Mean: m, SE: se, NSE2: n * se * se, ACF: ACF(xs, 3), ACFSE: ACFSE(xs, 3, 100)}
}

// OverSeeds evaluates f at the 30 seeds b0, b0+1, ..., b0+29 and returns the
// mean of the 30 values, their sample standard deviation, and the standard
// error sd/√30 of the mean.
func OverSeeds(b0 uint64, f func(b uint64) float64) (mean, sd, se float64) {
	const k = 30
	v := make([]float64, k)
	for i := range v {
		v[i] = f(b0 + uint64(i))
		mean += v[i]
	}
	mean /= k
	q := 0.0
	for _, x := range v {
		q += (x - mean) * (x - mean)
	}
	sd = math.Sqrt(q / (k - 1))
	return mean, sd, sd / math.Sqrt(k)
}

// HighDimRun runs random walk Metropolis on N(0, I_d) with d = 1000 and step
// l/sqrt(d), l = 2.38, for 20000 steps with seed (2026, 78), from a draw of
// the target, and observes the acceptance indicator.
func HighDimRun() Stats {
	const d, n = 1000, 20000
	r := seeded(2026, 78)
	x := make([]float64, d)
	for i := range x {
		x[i] = r.NormFloat64()
	}
	y := make([]float64, d)
	lx := GaussLog(x)
	ind := make([]float64, n)
	acc := 0
	for k := 0; k < n; k++ {
		var ok bool
		lx, ok = RWMStep(GaussLog, x, lx, 2.38/math.Sqrt(d), y, r)
		if ok {
			ind[k] = 1
			acc++
		}
	}
	m, se := BatchMeans(ind, 50)
	return Stats{Acc: float64(acc) / n, Mean: m, SE: se, NSE2: n * se * se}
}
