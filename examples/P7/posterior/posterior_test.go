package posterior

import (
	"math"
	"math/rand/v2"
	"testing"
)

const z975 = 1.959964

// near wants got to round to the printed number: tol is half a unit of its
// last digit.
func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol*(1+1e-9)) {
		t.Errorf("%s: got %.7g, the text has %g", name, got, want)
	}
}

// both checks the two ends of an interval.
func both(t *testing.T, name string, f Interval, n, k int, lo, hi, tol float64) {
	t.Helper()
	a, b := f(n, k)
	near(t, name+", lower end", a, lo, tol)
	near(t, name+", upper end", b, hi, tol)
}

// Section 11.1, and the constant of the dotted line of Section 11.4.
func TestOpening(t *testing.T) {
	for _, r := range []struct {
		n             int
		uniform, carl float64
	}{{10, 0.0843, 0.8890}, {100, 0.0243, 0.7365}, {1000, 0.0074, 0.3237}, {10000, 0.0023, 0.1071}} {
		near(t, "distance, uniform prior", CoinDistance(r.n, 3*r.n/10, 1, 1), r.uniform, 0.00005)
		near(t, "distance, prior Beta(20, 5)", CoinDistance(r.n, 3*r.n/10, 20, 5), r.carl, 0.00005)
	}
	near(t, "distance times sqrt n", 100*CoinDistance(10000, 3000, 1, 1), 0.233, 0.0005)
	both(t, "Ann, 30 of 100", Credible(1, 1), 100, 30, 0.219, 0.396, 0.0005)
	both(t, "Bob, 30 of 100", Wald, 100, 30, 0.210, 0.390, 0.0005)
}

// Sections 11.2 and 11.3.
func TestPriorsAndTests(t *testing.T) {
	mean := func(a, b, n, k float64) float64 { return (a + k) / (a + b + n) }
	near(t, "mean, uniform prior, n = 10", mean(1, 1, 10, 3), 0.333, 0.0005)
	near(t, "mean, prior Beta(20, 5), n = 10", mean(20, 5, 10, 3), 0.657, 0.0005)
	near(t, "mean, uniform prior, n = 100", mean(1, 1, 100, 30), 0.304, 0.0005)
	near(t, "mean, prior Beta(20, 5), n = 100", mean(20, 5, 100, 30), 0.400, 0.0005)
	near(t, "error for n = 5", 2*Phi(-math.Sqrt(5)/2), 0.2636, 0.00005)
	near(t, "error for n = 6", 2*Phi(-math.Sqrt(6)/2), 0.2207, 0.00005)
}

// Sections 11.5 and 11.6.
func TestHypothesisAndWrongModel(t *testing.T) {
	near(t, "posterior chance of theta <= 1/2", BetaCDF(0.5, 60, 42), 0.0364, 0.00005)
	near(t, "p-value from the score", Phi(-1.8), 0.0359, 0.00005)
	near(t, "coverage with the variance 4", 2*Phi(z975/2)-1, 0.6729, 0.00005)
	near(t, "coverage with the variance 1/4", 2*Phi(2*z975)-1, 0.9999, 0.00005)
	near(t, "coverage in the regression", 2*Phi(z975*math.Sqrt(1.8/4.5))-1, 0.785, 0.0005)
}

// Section 11.7 and the exercise on the prior of Jeffreys.
func TestEvidence(t *testing.T) {
	e, l, s := LogBayesFair(100, 36)
	near(t, "ln B_10, exact", e, 1.8481, 0.00005)
	near(t, "ln B_10, Laplace", l, 1.8553, 0.00005)
	near(t, "ln B_10, Schwarz", s, 1.6703, 0.00005)
	near(t, "chance of the fair coin", 1/(1+math.Exp(e)), 0.1361, 0.00005)
	near(t, "quotient, n = 100", math.Exp(l-e), 1.007, 0.0005)
	x, y := LogEvidence(10, 3)
	near(t, "quotient, n = 10", math.Exp(y-x), 1.066, 0.0005)
	p := 0.0
	for k := range 37 {
		p += 2 * Binomial(100, k, 0.5)
	}
	near(t, "two-sided p-value", p, 0.0066, 0.00005)
	x, y = LogBayesJeffreys(100, 36)
	near(t, "ln B_10, Jeffreys, exact", x, 1.4419, 0.00005)
	near(t, "ln B_10, Jeffreys, Laplace", y, 1.4445, 0.00005)
	near(t, "gain of the best coin", 36*math.Log(0.72)+64*math.Log(1.28), 3.9729, 0.00005)
	near(t, "ln 10", math.Log(10), 2.30, 0.005)
}

// Section 11.8 and the exercise on the unknown start.
func TestJump(t *testing.T) {
	near(t, "exact tail", math.Pow(0.9, 10), 0.3487, 0.00005)
	near(t, "exponential tail", math.Exp(-10.0/9), 0.3292, 0.00005)
	near(t, "exact end", 0.9*math.Pow(0.05, -0.1), 1.214, 0.0005)
	near(t, "exponential end", 0.9-0.09*math.Log(0.05), 1.170, 0.0005)
	near(t, "tail for n = 20", math.Pow(0.9, 20), 0.1216, 0.00005)
	near(t, "error of the median", 1+(1-math.Ln2)*(1-math.Ln2), 1.094, 0.0005)
	near(t, "coverage at the edge", 1/1.05, 0.952, 0.0005)
}

// The tables of Section 11.9 and of the exercise on a small proportion.
func TestCoverage(t *testing.T) {
	ann, carl, jeffreys, few := Credible(1, 1), Credible(20, 5), Credible(0.5, 0.5), Credible(1, 19)
	for _, r := range [][7]float64{
		{0.05, 0.925, 0.639, 0.966, 0.877, 0.000, 0.261},
		{0.1, 0.957, 0.876, 0.936, 0.932, 0.000, 0.609},
		{0.3, 0.975, 0.947, 0.950, 0.950, 0.296, 0.870},
		{0.5, 0.959, 0.959, 0.943, 0.943, 0.758, 0.924},
	} {
		near(t, "Ann, n = 20", Coverage(ann, 20, r[0]), r[1], 0.0005)
		near(t, "Bob, n = 20", Coverage(Wald, 20, r[0]), r[2], 0.0005)
		near(t, "Ann, n = 100", Coverage(ann, 100, r[0]), r[3], 0.0005)
		near(t, "Bob, n = 100", Coverage(Wald, 100, r[0]), r[4], 0.0005)
		near(t, "Carl, n = 100", Coverage(carl, 100, r[0]), r[5], 0.0005)
		near(t, "Carl, n = 1000", Coverage(carl, 1000, r[0]), r[6], 0.0005)
	}
	for _, r := range [][5]float64{
		{0.005, 0.974, 0.974, 0.974, 0.222},
		{0.01, 0.911, 0.986, 0.986, 0.395},
		{0.02, 0.922, 0.982, 0.982, 0.635},
		{0.03, 0.937, 0.983, 0.983, 0.781},
		{0.05, 0.962, 0.885, 0.988, 0.920},
	} {
		near(t, "uniform, n = 50", Coverage(ann, 50, r[0]), r[1], 0.0005)
		near(t, "Jeffreys, n = 50", Coverage(jeffreys, 50, r[0]), r[2], 0.0005)
		near(t, "Beta(1, 19), n = 50", Coverage(few, 50, r[0]), r[3], 0.0005)
		near(t, "Bob, n = 50", Coverage(Wald, 50, r[0]), r[4], 0.0005)
	}
	none := math.Pow(0.95, 20)
	near(t, "no heads", none, 0.358, 0.0005)
	near(t, "bound for Bob", 1-none, 0.642, 0.0005)
	if size := (3000*math.Log(0.3) + 7000*math.Log(0.7)) / math.Ln10; size > -2600 {
		t.Errorf("the largest likelihood is 10^%.0f", size)
	}
}

// Example of the two coins in Section 11.9.
func TestTwoCoins(t *testing.T) {
	f := TwoCoins(20, 12, 20, 5)
	mean, sd, positive := Grid(f, 1200)
	near(t, "grid, mean", mean, 1.350, 0.0005)
	near(t, "grid, standard deviation", sd, 0.645, 0.0005)
	near(t, "grid, chance of b > 0", positive, 0.984, 0.0005)
	// at the maximum the coins have the information 20*0.6*0.4 and 20*0.25*0.75
	w1, w2 := 4.8, 3.75
	se := math.Sqrt(1/w1 + 1/w2)
	top := [2]float64{math.Log(5.0 / 15), math.Log(12.0/8) - math.Log(5.0/15)}
	near(t, "estimate of b", top[1], 1.504, 0.0005)
	near(t, "its standard error", se, 0.689, 0.0005)
	near(t, "normal law, chance of b > 0", Phi(top[1]/se), 0.985, 0.0005)
	l0 := 1 / math.Sqrt(w2)
	l := [3]float64{l0, -l0, 1 / math.Sqrt(w1)} // l l^T is the inverse of the information
	for _, r := range [][4]float64{{0.1, 0.947, 1.393, 0.042}, {1.7, 0.337, 1.341, 0.006}, {10, 0.019, 1.332, 0.018}} {
		points, share := Walk(f, top, l, r[0], 1000, 100000, rand.New(rand.NewPCG(11, 9)))
		b, count := make([]float64, len(points)), 0
		for i, x := range points {
			b[i] = x[1]
			if x[1] > 0 {
				count++
			}
		}
		m, blocks := BatchMeans(b, 50)
		near(t, "walk, share", share, r[1], 0.0005)
		near(t, "walk, mean", m, r[2], 0.0005)
		near(t, "walk, standard error", blocks, r[3], 0.0005)
		if r[0] == 1.7 {
			_, naive := BatchMeans(b, len(b)) // the formula for independent values
			near(t, "walk, formula for independent values", naive, 0.002, 0.0005)
			near(t, "walk, chance of b > 0", float64(count)/float64(len(b)), 0.982, 0.0005)
		}
	}
}

// The other numbers of the solutions.
func TestSolutions(t *testing.T) {
	gamma := func(x float64) float64 { return 31*math.Log(x) - 11*x }
	near(t, "gamma law, mean", 32.0/11, 2.909, 0.0005)
	near(t, "gamma law, standard deviation", math.Sqrt(32)/11, 0.514, 0.0005)
	near(t, "normal law, standard deviation", math.Sqrt(0.3), 0.548, 0.0005)
	near(t, "distance of the two", Distance(gamma, 3, math.Sqrt(0.3), 0, 20, 200000), 0.101, 0.0005)
	both(t, "3 of 20, posterior", Credible(1, 1), 20, 3, 0.054, 0.363, 0.0005)
	both(t, "3 of 20, normal", Wald, 20, 3, -0.006, 0.306, 0.0005)
	near(t, "3 of 20, standard error", math.Sqrt(0.15*0.85/20), 0.0798, 0.00005)
	near(t, "f(2) for Stirling", math.Ln2-1, -0.307, 0.0005)
	near(t, "a tenth of a standard deviation", 2*Phi(0.05)-1, 0.0399, 0.00005)
	for _, r := range [][2]float64{{10, 0.367}, {1000, 0.823}, {1e6, 0.993}} {
		n := r[0]
		b := math.Sqrt(1+n) * math.Exp(-1.96*1.96*n/(2*(n+1)))
		near(t, "posterior chance of the point", b/(1+b), r[1], 0.0005)
	}
	near(t, "power for h = 5", Phi(5-1.96)+Phi(-5-1.96), 0.999, 0.0005)
	near(t, "price 1", 2*Phi(-math.Sqrt2), 0.1573, 0.00005)
}
