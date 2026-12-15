package markov

import (
	"math"
	"math/rand/v2"
	"testing"
)

// weather is the chain of the chapter on the states sunny (0), cloudy (1) and
// rainy (2). Its stationary law is (21, 13, 12) / 46.
var weather = [][]float64{
	{0.7, 0.2, 0.1},
	{0.3, 0.4, 0.3},
	{0.2, 0.3, 0.5},
}

var weatherPi = []float64{21.0 / 46, 13.0 / 46, 12.0 / 46}

// web is the small web of the chapter: out[i] lists the pages that page i
// links to. Page 5 has no links.
var web = [][]int{
	{1, 2},
	{2},
	{0},
	{0, 2, 4},
	{3, 5},
	{},
}

func mustChain(t *testing.T, P [][]float64) *Chain {
	t.Helper()
	c, err := NewChain(P)
	if err != nil {
		t.Fatal(err)
	}
	return c
}

func TestNewChainRejects(t *testing.T) {
	bad := [][][]float64{
		{},
		{{0.5, 0.5}},
		{{0.5, 0.6}, {0.5, 0.5}},
		{{1.5, -0.5}, {0.5, 0.5}},
	}
	for _, P := range bad {
		if _, err := NewChain(P); err == nil {
			t.Errorf("NewChain(%v) accepted a bad matrix", P)
		}
	}
}

func TestForwardSteps(t *testing.T) {
	// The law after n steps from a sunny day, as in the figure p1-n-step.
	c := mustChain(t, weather)
	mu := []float64{1, 0, 0}
	want := map[int][]float64{
		1: {0.7, 0.2, 0.1},
		2: {0.57, 0.25, 0.18},
		5: {0.46848, 0.2794, 0.25212},
	}
	for n := 1; n <= 20; n++ {
		mu = c.Forward(mu)
		if w, ok := want[n]; ok {
			for j := range w {
				if math.Abs(mu[j]-w[j]) > 1e-12 {
					t.Errorf("step %d: %v, want %v", n, mu, w)
					break
				}
			}
		}
	}
	d := TV(mu, weatherPi)
	t.Logf("after 20 steps: %.6f %.6f %.6f, distance %.2e", mu[0], mu[1], mu[2], d)
	if d > 1e-6 {
		t.Errorf("after 20 steps the distance to the stationary law is %v", d)
	}
}

func TestTVGeometric(t *testing.T) {
	// The distance to the stationary law falls like the power of the second
	// eigenvalue (3 + sqrt 3) / 10 = 0.4732 (the figure p1-convergence-tv).
	c := mustChain(t, weather)
	mu := []float64{1, 0, 0}
	prev := TV(mu, weatherPi)
	lambda := (3 + math.Sqrt(3)) / 10
	for n := 1; n <= 30; n++ {
		mu = c.Forward(mu)
		d := TV(mu, weatherPi)
		if n%5 == 0 {
			t.Logf("n = %2d: distance %.3e, ratio %.4f", n, d, d/prev)
		}
		if n >= 10 && math.Abs(d/prev-lambda) > 1e-3 {
			t.Errorf("n = %d: ratio %v, want %v", n, d/prev, lambda)
		}
		prev = d
	}
}

func TestOccupationMatchesStationary(t *testing.T) {
	// The ergodic theorem: the fraction of time in each state tends to the
	// stationary probability.
	c := mustChain(t, weather)
	path := c.Simulate(rand.New(rand.NewPCG(2026, 12)), 0, 1_000_000)
	occ := Occupation(path, 3)
	t.Logf("occupation %.4f %.4f %.4f, stationary %.4f %.4f %.4f", occ[0], occ[1], occ[2], weatherPi[0], weatherPi[1], weatherPi[2])
	for i := range occ {
		if math.Abs(occ[i]-weatherPi[i]) > 0.005 {
			t.Errorf("state %d: occupation %v, stationary %v", i, occ[i], weatherPi[i])
		}
	}
}

func TestPowerIteration(t *testing.T) {
	c := mustChain(t, weather)
	pi, k := c.PowerIteration(1e-12, 1000)
	t.Logf("power iteration: %d steps, %.8f %.8f %.8f", k, pi[0], pi[1], pi[2])
	if TV(pi, weatherPi) > 1e-11 {
		t.Errorf("power iteration gave %v, want %v", pi, weatherPi)
	}
}

// solve returns the stationary law of P by Gaussian elimination on the system
// pi (P - I) = 0 with the last equation replaced by sum pi = 1.
func solve(P [][]float64) []float64 {
	n := len(P)
	a := make([][]float64, n)
	for j := 0; j < n; j++ {
		a[j] = make([]float64, n+1)
		for i := 0; i < n; i++ {
			a[j][i] = P[i][j]
		}
		a[j][j]--
	}
	for i := 0; i < n; i++ {
		a[n-1][i] = 1
	}
	a[n-1][n] = 1
	for col := 0; col < n; col++ {
		piv := col
		for r := col + 1; r < n; r++ {
			if math.Abs(a[r][col]) > math.Abs(a[piv][col]) {
				piv = r
			}
		}
		a[col], a[piv] = a[piv], a[col]
		for r := 0; r < n; r++ {
			if r != col {
				f := a[r][col] / a[col][col]
				for k := col; k <= n; k++ {
					a[r][k] -= f * a[col][k]
				}
			}
		}
	}
	x := make([]float64, n)
	for i := range x {
		x[i] = a[i][n] / a[i][i]
	}
	return x
}

func TestPageRank(t *testing.T) {
	// PageRank of the small web with d = 0.85: by power iteration, by a
	// linear solve and by a random surfer.
	G := Google(web, 0.85)
	c := mustChain(t, G)
	pr, k := c.PowerIteration(1e-12, 1000)
	exact := solve(G)
	t.Logf("power iteration: %d steps", k)
	path := c.Simulate(rand.New(rand.NewPCG(2026, 13)), 0, 1_000_000)
	occ := Occupation(path, len(web))
	for i := range pr {
		t.Logf("page %d: PageRank %.4f, surfer %.4f", i, pr[i], occ[i])
	}
	if TV(pr, exact) > 1e-10 {
		t.Errorf("power iteration %v differs from the solution %v", pr, exact)
	}
	if TV(pr, occ) > 0.01 {
		t.Errorf("the surfer %v differs from PageRank %v", occ, pr)
	}
	if k > 200 {
		t.Errorf("power iteration took %d steps", k)
	}
}

func TestPageRankDamping(t *testing.T) {
	// The damping d of exr:markov-pagerank-compute: the pages 3, 4 and 5 get
	// no links from the pages 0, 1 and 2, so their rank falls as d grows.
	prev := 1.0
	for _, d := range []float64{0.5, 0.85, 0.99} {
		c := mustChain(t, Google(web, d))
		pr, k := c.PowerIteration(1e-12, 10000)
		t.Logf("d = %.2f: %d steps, %.4f %.4f %.4f %.4f %.4f %.4f", d, k, pr[0], pr[1], pr[2], pr[3], pr[4], pr[5])
		if TV(pr, solve(Google(web, d))) > 1e-10 {
			t.Errorf("d = %v: power iteration differs from the solution", d)
		}
		if low := pr[3] + pr[4] + pr[5]; low >= prev {
			t.Errorf("d = %v: pages 3 to 5 have %v, not less than %v", d, low, prev)
		} else {
			prev = low
		}
	}
}

func TestRuin(t *testing.T) {
	// The gambler's ruin from 5 units with the target 10.
	for i, p := range []float64{0.5, 0.45} {
		got, steps := Ruin(rand.New(rand.NewPCG(2026, uint64(20+i))), 5, 10, p, 100000)
		want := RuinProbability(5, 10, p)
		t.Logf("p = %.2f: ruin %.4f, exact %.4f, mean duration %.2f", p, got, want, steps)
		if math.Abs(got-want) > 0.01 {
			t.Errorf("p = %v: ruin fraction %v, want %v", p, got, want)
		}
	}
	if d := RuinProbability(5, 10, 0.5); d != 0.5 {
		t.Errorf("fair game from the middle: %v, want 0.5", d)
	}
}

func TestCoupling(t *testing.T) {
	// Two copies of the weather chain from sunny and rainy meet after a few
	// steps; the tail P(T > n) bounds the distance between the laws at time n.
	c := mustChain(t, weather)
	rng := rand.New(rand.NewPCG(2026, 30))
	const runs = 100000
	total, late := 0, 0
	for r := 0; r < runs; r++ {
		T := c.CouplingTime(rng, 0, 2, 1000)
		if T < 0 {
			t.Fatal("the copies did not meet in 1000 steps")
		}
		total += T
		if T > 5 {
			late++
		}
	}
	mean := float64(total) / runs
	tail := float64(late) / runs
	mu, nu := []float64{1, 0, 0}, []float64{0, 0, 1}
	for n := 0; n < 5; n++ {
		mu, nu = c.Forward(mu), c.Forward(nu)
	}
	d := TV(mu, nu)
	t.Logf("mean meeting time %.3f, P(T > 5) = %.4f, distance at time 5 %.5f", mean, tail, d)
	if d > tail+0.005 {
		t.Errorf("the distance %v is above the coupling bound %v", d, tail)
	}
}

func TestReturnFraction(t *testing.T) {
	// Polya: the walk comes back with probability 1 in one and two dimensions
	// and with probability 0.3405 in three. In 10000 steps the fractions are
	// near 0.99, near 0.7 and near 0.34.
	want := []struct{ lo, hi float64 }{{0.98, 1}, {0.6, 0.8}, {0.31, 0.36}}
	for d := 1; d <= 3; d++ {
		f := ReturnFraction(rand.New(rand.NewPCG(2026, uint64(40+d))), d, 10000, 10000)
		t.Logf("d = %d: %.4f of the walks returned within 10000 steps", d, f)
		if f < want[d-1].lo || f > want[d-1].hi {
			t.Errorf("d = %d: return fraction %v", d, f)
		}
	}
}
