package expfamily

import (
	"math"
	"math/rand/v2"
	"testing"
)

var counts = []int{4, 2, 5, 3, 6, 1, 4, 3, 5, 3}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v with error at most %v", name, got, want, tol)
	}
}

func TestSplitChance(t *testing.T) {
	near(t, "chance of the ten counts", SplitChance(counts), 1.44e-7, 0.005e-7)
}

func TestNewtonTruncatedPoisson(t *testing.T) {
	f := TruncatedPoisson()
	path, ok := f.MLE(2.5, math.Log(2.5), 1e-10)
	if !ok || len(path) < 4 {
		t.Fatalf("no solution, path %v", path)
	}
	for i, want := range []float64{2.5, 2.24919, 2.23170, 2.231612} {
		near(t, "lambda on the path", math.Exp(path[i]), want, 5e-6)
	}
	eta := path[len(path)-1]
	near(t, "lambda", math.Exp(eta), 2.231612, 5e-7)
	near(t, "eta", eta, 0.8027, 5e-5)
	near(t, "A''", f.D2A(eta), 1.829, 5e-4)
	near(t, "A", f.A(eta), 2.118, 5e-4)
	h := 1e-5
	near(t, "A' by differences", (f.A(eta+h)-f.A(eta-h))/(2*h), f.DA(eta), 1e-8)
	near(t, "A'' by differences", (f.DA(eta+h)-f.DA(eta-h))/(2*h), f.D2A(eta), 1e-8)
}

// Near the solution the gain of a step is smaller than the rounding of the
// likelihood. The halving must not stop the method there.
func TestNewtonRounding(t *testing.T) {
	f := TruncatedPoisson()
	for i := 11; i <= 200; i++ {
		mean := float64(i) / 10
		for _, tol := range []float64{1e-8, 1e-10} {
			path, ok := f.MLE(mean, math.Log(mean), tol)
			if !ok {
				t.Errorf("mean %v, tol %v: no solution after %d steps", mean, tol, len(path))
			}
		}
	}
}

// Newton's method for the equation in lambda in place of eta.
func TestNewtonInLambda(t *testing.T) {
	f := TruncatedPoisson()
	l := 2.5
	for _, want := range []float64{2.2357, 2.23161, 2.23161} {
		l += (2.5 - f.DA(math.Log(l))) / (f.D2A(math.Log(l)) / l)
		near(t, "lambda", l, want, 5e-5)
	}
}

// Full Newton steps leave the parameter space here, and the halving stops it.
func TestNewtonHalving(t *testing.T) {
	f := Exponential()
	mean := f.MeanT([]float64{0.1, 0.4, 0.4})
	path, ok := f.MLE(mean, -0.1, 1e-10)
	if !ok {
		t.Fatalf("no solution, path %v", path)
	}
	near(t, "eta", path[len(path)-1], -1/0.3, 1e-8)
	path, ok = f.MLE(mean, -20, 1e-10)
	if !ok {
		t.Fatalf("no solution, path %v", path)
	}
	near(t, "eta", path[len(path)-1], -1/0.3, 1e-8)
}

// All counts equal to 1: the mean lies on the boundary, and eta runs away.
func TestNoMaximum(t *testing.T) {
	f := TruncatedPoisson()
	path, _ := f.MLE(1, 0, 1e-6)
	if last := path[len(path)-1]; last > -10 {
		t.Errorf("last eta = %v, want a value below -10", last)
	}
}

func TestShare(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 1))
	const samples = 400000
	sum := 0.0
	for range samples {
		s, first := 0.0, 0.0
		for i := range 5 {
			x := rng.ExpFloat64()
			if i == 0 {
				first = x
			}
			s += x
		}
		sum += (first / s) * (first / s)
	}
	near(t, "mean square of the share", sum/samples, 1.0/15, 5e-4)
}

func TestUniformRange(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 2))
	const samples = 400000
	w := (1 - math.Pow(0.05, 0.2)) / 2
	near(t, "half width without the range", w, 0.225, 5e-4)
	plain, given, width := 0, 0, 0.0
	short, shortHits, long, longHits := 0, 0, 0, 0
	for range samples {
		lo, hi := 1.0, -1.0
		for range 5 {
			x := rng.Float64() - 0.5
			lo, hi = min(lo, x), max(hi, x)
		}
		r, m := hi-lo, math.Abs(lo+hi)/2
		if m <= w {
			plain++
		}
		if m <= 0.475*(1-r) {
			given++
		}
		width += 0.475 * (1 - r)
		if math.Abs(r-0.3) < 0.02 {
			short++
			if m <= 0.225 {
				shortHits++
			}
		}
		if math.Abs(r-0.8) < 0.02 {
			long++
			if m <= 0.225 {
				longHits++
			}
		}
	}
	near(t, "coverage without the range", float64(plain)/samples, 0.95, 2e-3)
	near(t, "coverage given the range", float64(given)/samples, 0.95, 2e-3)
	near(t, "mean half width", width/samples, 0.475/3, 1e-3)
	near(t, "coverage for the range 0.3", float64(shortHits)/float64(short), 0.225/0.35, 2e-2)
	if longHits != long {
		t.Errorf("range 0.8: %d of %d intervals are right, want all", longHits, long)
	}
}

func TestTableLaw(t *testing.T) {
	for _, c := range []struct{ psi, mean float64 }{{1, 8.5}, {3, 11.18}, {4.5, 12.09}} {
		mean := 0.0
		for k, p := range TableLaw(20, 20, 17, c.psi) {
			mean += float64(k) * p
		}
		near(t, "mean of the cell", mean, c.mean, 5e-3)
	}
	p := TableLaw(20, 20, 17, 1)
	near(t, "chance of 12", p[12], 0.0220, 5e-5)
	tail := 0.0
	for _, v := range p[12:] {
		tail += v
	}
	near(t, "chance of 12 or more", tail, 0.0268, 5e-5)
}

func TestFit(t *testing.T) {
	near(t, "sum of squares", SumSquares(counts), 150, 0)
	p := FitP(counts, SumSquares, 100000, rand.New(rand.NewPCG(7, 3)))
	near(t, "p-value", p, 0.81, 0.01)
	one := []int{36, 0, 0, 0, 0, 0, 0, 0, 0, 0}
	p = FitP(one, SumSquares, 999, rand.New(rand.NewPCG(7, 4)))
	near(t, "p-value of all counts in one second", p, 0.001, 1e-12)
}
