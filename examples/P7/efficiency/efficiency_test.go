package efficiency

import (
	"flag"
	"math"
	"testing"
)

// go test -run Long -long repeats the run with 400,000 samples of Section 12.9.
var long = flag.Bool("long", false, "check the median with 400,000 samples")

// near compares with a number of the text. The tolerance is half a unit of
// its last digit.
func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

func TestHodges(t *testing.T) {
	for _, r := range []struct {
		n, zero, worst, tol, theta float64
	}{
		{100, 0.0186, 5.58, 0.005, 0.297},
		{400, 0.0002, 11.4, 0.05, 0.199},
		{1e4, 0, 68.9, 0.05, 0.088},
		{1e6, 0, 858, 0.5, 0.030},
	} {
		c := math.Pow(r.n, 0.25)
		worst, at := WorstCut(c)
		near(t, "risk at 0", CutRisk(0, c), r.zero, 5e-5)
		near(t, "largest risk", worst, r.worst, r.tol)
		near(t, "its place", at/math.Sqrt(r.n), r.theta, 5e-4)
		if low := (math.Sqrt(r.n)+1)/2 - 1e-9; CutRisk(c, c) < low || worst < low {
			t.Errorf("n = %v: the risk at the cut is below %v", r.n, low)
		}
	}
	c := math.Pow(100, 0.25)
	_, at := WorstCut(c)
	near(t, "cut", c, 3.162, 5e-4)
	near(t, "risk at the cut", CutRisk(c, c), 5.50, 5e-3)
	near(t, "place", at, 2.966, 5e-4)
}

func TestFixedCut(t *testing.T) {
	for _, r := range []struct{ c, zero, worst, at float64 }{
		{1, 0.801, 1.261, 1.73},
		{2, 0.261, 2.538, 2.19},
	} {
		worst, at := WorstCut(r.c)
		near(t, "risk at 0", CutRisk(0, r.c), r.zero, 5e-4)
		near(t, "largest risk", worst, r.worst, 5e-4)
		near(t, "its place", at, r.at, 5e-3)
	}
}

// The exercise with the cut n^(-1/3).
func TestCutThird(t *testing.T) {
	for _, r := range []struct{ n, zero, zeroTol, worst, tol float64 }{
		{1e2, 0.2000, 5e-5, 2.840, 5e-4},
		{1e4, 0.0000811, 5e-8, 12.35, 5e-3},
		{1e6, 0, 1e-15, 68.89, 5e-3},
	} {
		c := math.Pow(r.n, 1.0/6)
		worst, _ := WorstCut(c)
		near(t, "risk at 0", CutRisk(0, c), r.zero, r.zeroTol)
		near(t, "largest risk", worst, r.worst, r.tol)
	}
	worst, _ := WorstCut(math.Pow(1e4, 0.25))
	near(t, "cut n^(-1/4)", worst, 68.89, 5e-3)
}

func TestStein(t *testing.T) {
	want := map[float64]float64{0: 2.000, 1: 2.275, 4: 2.680, 9: 2.869, 25: 2.958, 100: 2.990}
	for square, risk := range want {
		near(t, "risk of the rule of James and Stein", SteinRisk(square), risk, 5e-4)
	}
}

func TestGamma(t *testing.T) {
	v := Trigamma(2)
	near(t, "trigamma, exact", v, math.Pi*math.Pi/6-1, 1e-12)
	near(t, "trigamma", v, 0.6449, 5e-5)
	near(t, "efficient information", v-0.5, 0.1449, 5e-5)
	near(t, "scale known", 1/v, 1.551, 5e-4)
	near(t, "scale unknown", 1/(v-0.5), 6.900, 5e-4)
	near(t, "noise of the moment estimator", 12-1/(v-0.5), 5.100, 5e-4)
}

func TestLosses(t *testing.T) {
	near(t, "square", Loss(func(x float64) float64 { return x * x }), 1, 1e-9)
	near(t, "size", Loss(math.Abs), 0.798, 5e-4)
	near(t, "size, exact", Loss(math.Abs), math.Sqrt(2/math.Pi), 1e-6)
	near(t, "outside", 1-Mass(0, 1), 0.317, 5e-4)
	near(t, "half the size", Loss(math.Abs)/2, 0.399, 5e-4)
	near(t, "Poisson", 2/math.Sqrt(math.Pi), 1.128, 5e-4)
	for i, want := range []float64{0.683, 0.477, 0.157} {
		near(t, "mass of [-1, 1]", Mass(float64(i), 1), want, 5e-4)
	}
	// The density exp(-|x|)/2 and the masses of [-1, 1] moved by 0, 1 and 2.
	laplace := func(x float64) float64 { return math.Exp(-math.Abs(x)) / 2 }
	for i, want := range []float64{0.632, 0.432, 0.159} {
		a := float64(i)
		got := Simpson(laplace, -1-a, -a, 500) + Simpson(laplace, -a, 1-a, 500)
		near(t, "Laplace", got, want, 5e-4)
	}
}

func TestCheck(t *testing.T) {
	const n, reps = 100, 20000
	third := math.Pi*math.Pi/3 - 3
	near(t, "variance of the logistic law", third+3, 3.290, 5e-4)
	near(t, "noise of the mean", third, 0.290, 5e-4)
	for _, r := range []struct {
		name           string
		rep            Report
		slope, slopeSE float64
		rest, restSE   float64
	}{
		{"logistic, mean", Check(Mean, LogisticScore, 1.0/3, Logistic, n, reps, 1), 0.998, 0.010, 0.287, 0.003},
		{"logistic, median", Check(Median, LogisticScore, 1.0/3, Logistic, n, reps, 1), 0.999, 0.011, 0.949, 0.010},
		{"logistic, one step", Check(OneStep, LogisticScore, 1.0/3, Logistic, n, reps, 1), 1.002, 0.010, 0.0079, 0.0002},
		{"normal, Hodges", Check(Hodges, SumScore, 1, Normal, n, reps, 1), 0.015, 0.003, 1.006, 0.010},
	} {
		near(t, r.name+", slope", r.rep.Slope, r.slope, 5e-4)
		near(t, r.name+", error of the slope", r.rep.SlopeErr, r.slopeSE, 5e-4)
		near(t, r.name+", rest", r.rep.Rest, r.rest, 5e-4)
		near(t, r.name+", error of the rest", r.rep.RestErr, r.restSE, 5e-4)
	}
	step := Check(OneStep, LogisticScore, 1.0/3, Logistic, n, reps, 1)
	near(t, "one step, rest", step.Rest, 0.0079, 5e-5)
	near(t, "one step, error of the rest", step.RestErr, 0.0002, 5e-5)
	// The exact values for the estimator of Hodges: the means of Y^2 on
	// |Y| >= c and on |Y| < c, where Y has the law N(0, 1).
	near(t, "Hodges, exact slope", CutRisk(0, math.Sqrt(10)), 0.019, 5e-4)
	near(t, "Hodges, exact rest", 1-CutRisk(0, math.Sqrt(10)), 0.981, 5e-4)
}

func TestLong(t *testing.T) {
	if !*long {
		t.Skip("use -long")
	}
	r := Check(Median, LogisticScore, 1.0/3, Logistic, 100, 400000, 1)
	t.Logf("%.4f +- %.4f, %.4f +- %.4f", r.Slope, r.SlopeErr, r.Rest, r.RestErr)
	near(t, "median, rest", r.Rest, 0.963, 5e-4)
	near(t, "median, error of the rest", r.RestErr, 0.002, 5e-4)
}

// Under h/sqrt(n) the mean keeps its law and the estimator of Hodges does not.
func TestLimit(t *testing.T) {
	const n, reps = 100, 4000
	for _, h := range []float64{0, 1, 2} {
		mean, square := Limit(Mean, h, n, reps, 3)
		near(t, "mean", mean, 0, 5/math.Sqrt(reps))
		near(t, "mean square", square, 1, 5*math.Sqrt(2.0/reps))
		_, square = Limit(Hodges, h, n, reps, 3)
		near(t, "Hodges", square, CutRisk(h, math.Pow(n, 0.25)), 0.25)
	}
	_, square := Limit(Half, 1, n, reps, 3)
	near(t, "half of the data", square, 2, 5*math.Sqrt(8.0/reps))
}
