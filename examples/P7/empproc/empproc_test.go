package empproc

import (
	"math"
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.6f, want %.6f", name, got, want)
	}
}

func value(r *big.Rat) float64 { v, _ := r.Float64(); return v }

func TestExactTails(t *testing.T) {
	for _, c := range []struct {
		n, k           int64
		exact, x, tail float64
	}{{20, 9, 0.0335, 1.4230, 0.0348}, {50, 14, 0.0392, 1.4, 0.0397}, {200, 28, 0.0396, 1.4, 0.0397}} {
		x := float64(c.k) / float64(c.n) * math.Sqrt(float64(c.n)/2)
		near(t, "exact", value(TwoSamples(c.n, c.k)), c.exact, 5e-5)
		near(t, "x", x, c.x, 5e-5)
		near(t, "limit", 1-K(x), c.tail, 5e-5)
	}
	near(t, "x for 80 and 120", 0.2*math.Sqrt(80.0*120/200), 1.3856, 5e-5)
	near(t, "its chance", 1-K(0.2*math.Sqrt(48)), 0.0430, 5e-5)
}

// All orders of two samples of the size n, as words of n steps up and n down.
func TestAllOrders(t *testing.T) {
	for n := int64(2); n <= 7; n++ {
		both, one := make([]int64, n+2), make([]int64, n+2)
		for w := 0; w < 1<<(2*n); w++ {
			s, hi, lo := int64(0), int64(0), int64(0)
			for i := range 2 * n {
				s += int64(2*(w>>i&1) - 1)
				hi, lo = max(hi, s), min(lo, s)
			}
			if s != 0 {
				continue
			}
			for k := int64(1); k <= max(hi, -lo); k++ {
				both[k]++
			}
			for k := int64(1); k <= hi; k++ {
				one[k]++
			}
		}
		all := new(big.Int).Binomial(2*n, n)
		for k := int64(1); k <= n; k++ {
			if TwoSamples(n, k).Cmp(new(big.Rat).SetFrac(big.NewInt(both[k]), all)) != 0 {
				t.Errorf("both sides, n=%d k=%d", n, k)
			}
			if OneSide(n, k).Cmp(new(big.Rat).SetFrac(big.NewInt(one[k]), all)) != 0 {
				t.Errorf("one side, n=%d k=%d", n, k)
			}
		}
	}
	for k, want := range map[int64]float64{1: 1, 2: 0.6, 3: 0.1} {
		near(t, "size 3", value(TwoSamples(3, k)), want, 1e-12)
	}
}

func TestKolmogorov(t *testing.T) {
	for x := 0.05; x < 4; x += 0.01 {
		near(t, "two series", small(x, 40), large(x, 400), 1e-13)
		near(t, "four terms", K(x), small(x, 40), 1e-15)
	}
	near(t, "K(1)", K(1), 0.7300, 5e-5)
	near(t, "10 percent", Point(0.1), 1.2238, 5e-5)
	near(t, "5 percent", Point(0.05), 1.3581, 5e-5)
	near(t, "1 percent", Point(0.01), 1.6276, 5e-5)
	sum, h := 0.0, 0.001
	for x := h / 2; x < 6; x += h {
		sum += (1 - K(x)) * h
	}
	near(t, "mean", sum, 0.8687, 5e-5)
	near(t, "mean", math.Sqrt(math.Pi/2)*math.Ln2, 0.8687, 5e-5)
}

func TestBand(t *testing.T) {
	near(t, "half width", HalfWidth(100, 0.05), 0.1358, 5e-5)
	near(t, "limit", Point(0.05)/10, 0.1358, 5e-5)
}

// The cover of all intervals in [0, 1] with midpoints of cells.
func TestIntervals(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 3))
	for eps, want := range map[float64]int{0.5: 11, 0.2: 326, 0.1: 5051} {
		k := int(math.Floor(1/(eps*eps)+1e-9)) + 1
		if got := k*(k-1)/2 + 1; got != want {
			t.Errorf("eps=%g: %d members", eps, got)
		}
		mid := func(a float64) float64 { return (math.Floor(a*float64(k)) + 0.5) / float64(k) }
		for range 1000 {
			a, b := r.Float64(), r.Float64()
			a, b = min(a, b), max(a, b)
			c, d := mid(a), mid(b)
			both := max(0, min(b, d)-max(a, c))
			if b-a+d-c-2*both >= eps*eps {
				t.Errorf("eps=%g: [%g, %g] is not near its center", eps, a, b)
			}
		}
	}
	near(t, "bound", math.Pow(4/0.5, 14)/1e12, 4.4, 0.05)
}

// The inequality between the distances of functions and of subgraphs.
func TestSubgraphDistance(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 4))
	worst := 0.0
	for range 2000 {
		m := 1 + r.IntN(5)
		var ff, fd, dd float64
		for range m {
			env := r.ExpFloat64()
			f, g := env*(2*r.Float64()-1), env*(2*r.Float64()-1)
			if r.IntN(2) == 0 {
				f, g = env, -env
			}
			ff += env * env
			fd += env * math.Abs(f-g)
			dd += (f - g) * (f - g)
		}
		ratio := math.Sqrt(dd) / (2 * math.Sqrt(ff) * math.Sqrt(fd/(2*ff)))
		worst = max(worst, ratio)
	}
	if worst > 1+1e-12 || worst < 1-1e-9 {
		t.Errorf("largest ratio %.6f", worst)
	}
}

func TestMedianMove(t *testing.T) {
	near(t, "linear", 0.1*math.Sqrt(math.Pi/2), 0.1253, 5e-5)
	near(t, "exact", Phi(0.1397), 0.5/0.9, 5e-5)
}

func TestCutCriterion(t *testing.T) {
	s, v := 2*Phi(2)-1, 2*(Density(0)-Density(2))
	near(t, "mass", s, 0.9545, 5e-5)
	near(t, "V", v, 0.6899, 5e-5)
	near(t, "variance", s/(v*v), 2.005, 5e-4)
	r, sum := rand.New(rand.NewPCG(7, 5)), 0.0
	const runs, n = 1000, 200
	for range runs {
		c := Cut(Normal(r, n), 2)
		sum += n * c * c
	}
near(t, "10 percent", fit[runs*90/100], 0.1765, 6e-5)
	near(t, "5 percent", fit[runs*95/100], 0.1920, 6e-5)
	near(t, "1 percent", fit[runs*99/100], 0.2225, 6e-5)
	near(t, "exponential", float64(reject)/runs, 0.5826, 6e-5)
	near(t, "simulated variance", sum/runs, 2.0, 0.35)
}

func TestNormalityTable(t *testing.T) {
	r := rand.New(rand.NewPCG(20, 7))
	const runs, n = 100000, 20
	known, fit := make([]float64, runs), make([]float64, runs)
	over := 0
	for i := range runs {
		x := Normal(r, n)
		known[i], fit[i] = Distance(x, Phi), Fitted(x)
		if fit[i] > 0.2946 {
			over++
		}
	}
	slices.Sort(known)
	slices.Sort(fit)
	at := runs * 95 / 100
	h := runs / 100
	se := math.Sqrt(0.05*0.95/runs) * (fit[at+h] - fit[at-h]) / 0.02
	near(t, "known mean and variance", known[at], 0.2946, 5e-5)
	near(t, "fitted", fit[at], 0.1918, 5e-5)
	near(t, "standard error", se, 0.0003, 5e-5)
	if over != 11 {
		t.Errorf("%d fitted distances above 0.2946", over)
	}
}

func TestCenter(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 7))
	const runs = 500
	for _, c := range []struct {
		n              int
		center, median float64
	}{{100, 0.2246, 0.1241}, {300, 0.1547, 0.0715}, {1000, 0.1068, 0.0374}, {3000, 0.0722, 0.0237}, {10000, 0.0492, 0.0128}} {
		a, b := 0.0, 0.0
		for range runs {
			x := Normal(r, c.n)
			e, m := Center(x), (x[c.n/2-1]+x[c.n/2])/2
			a += e * e / runs
			b += m * m / runs
		}
		near(t, "center", math.Sqrt(a), c.center, 6e-5)
		near(t, "median", math.Sqrt(b), c.median, 6e-5)
	}
}

func TestCenterByHand(t *testing.T) {
	x := []float64{-3, -0.4, 0.1, 0.9, 1.5, 4}
	// All of -0.4, ..., 1.5 fit into one interval, for 0.5 <= c < 0.6.
	near(t, "center", Center(x), 0.55, 1e-12)
}

func TestNormalityExercise(t *testing.T) {
	r := rand.New(rand.NewPCG(20, 7))
	const runs, n = 100000, 20
	fit, reject := make([]float64, runs), 0
	for i := range runs {
		fit[i] = Fitted(Normal(r, n))
		x := make([]float64, n)
		for j := range x {
			x[j] = r.ExpFloat64()
		}
		slices.Sort(x)
		if Fitted(x) > 0.1918 {
			reject++
		}
	}
	slices.Sort(fit)
	t.Logf("%.4f %.4f %.4f reject %.4f", fit[runs*90/100], fit[runs*95/100], fit[runs*99/100], float64(reject)/runs)
}

// The variance of the trimmed mean, and the chances of the law with one jump.
func TestExerciseNumbers(t *testing.T) {
	q, a := 1.2815515655446004, 0.1
	near(t, "quantile", Phi(q), 0.9, 1e-12)
	near(t, "trimmed mean", (1-2*a-2*q*Density(q)+2*a*q*q)/((1-2*a)*(1-2*a)), 1.0604, 5e-5)
	x := math.Sqrt(math.Log(20) / 2)
	near(t, "x", x, 1.2239, 5e-5)
	near(t, "jump", 1-Phi(2*x)+math.Exp(-2*x*x)/2, 0.0322, 5e-5)
	r := rand.New(rand.NewPCG(7, 6))
	const runs, n = 4000, 1000
	over := 0
	for range runs {
		x1 := make([]float64, n)
		for j := range x1 {
			x1[j] = max(0, 2*r.Float64()-1)
		}
		slices.Sort(x1)
		s := 0.0
		for i, v := range x1 {
			if i+1 == n || x1[i+1] > v {
				s = max(s, float64(i+1)/n-(1+v)/2)
			}
		}
		if s*math.Sqrt(n) > x {
			over++
		}
	}
	near(t, "jump, simulated", float64(over)/runs, 0.0322, 0.009)
}
