package chaining

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func seeded(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 10)) }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %g", name, got, want, tol)
	}
}

// integral is the midpoint rule for f on [a, b].
func integral(f func(float64) float64, a, b float64) float64 {
	const n = 400_000
	s := 0.0
	for i := range n {
		s += f(a + (b-a)*(float64(i)+0.5)/n)
	}
	return s * (b - a) / n
}

func cloud(rng *rand.Rand, count, dim int) [][]float64 {
	ps := make([][]float64, count)
	for i := range ps {
		ps[i] = make([]float64, dim)
		for j := range ps[i] {
			ps[i][j] = rng.NormFloat64()
		}
	}
	return ps
}

// The first j points of the greedy order form a net with the stated radius,
// and they are separated by the radius before.
func TestGreedyNets(t *testing.T) {
	rng := seeded(1)
	for trial := range 20 {
		ps := cloud(rng, 60, 1+trial%4)
		ps = append(ps, ps[7]) // a repeated point
		order, radii := Nets(ps)
		if len(order) != len(radii) || radii[len(radii)-1] != 0 {
			t.Fatalf("%d centres, %d radii, last radius %g", len(order), len(radii), radii[len(radii)-1])
		}
		for j := 1; j <= len(order); j++ {
			far := 0.0
			for _, p := range ps {
				d := math.Inf(1)
				for _, c := range order[:j] {
					d = min(d, Dist(p, ps[c]))
				}
				far = max(far, d)
			}
			near(t, "radius", radii[j-1], far, 1e-12)
			for i := range j - 1 {
				if d := Dist(ps[order[i]], ps[order[j-1]]); d < radii[j-2]-1e-12 {
					t.Fatalf("centres at the distance %g < %g", d, radii[j-2])
				}
			}
		}
	}
}

func TestEntropySum(t *testing.T) {
	_, radii := Nets([][]float64{{0}, {1}, {3}})
	near(t, "points 0, 1, 3", EntropySum(radii), 2*math.Sqrt(math.Log(2))+math.Sqrt(math.Log(3)), 1e-12)
	// The first n points of Section 10.8 have exact covering numbers.
	for _, n := range []int{2, 5, 40, 150} {
		ps := make([][]float64, n)
		for k := range ps {
			ps[k] = make([]float64, n)
			ps[k][k] = GapLength(k + 1)
		}
		_, radii := Nets(ps)
		s, exact := EntropySum(radii), GapIntegral(n)
		if s < exact-1e-12 || s > 2*exact {
			t.Errorf("n = %d: sum %g, integral %g", n, s, exact)
		}
	}
}

// Dudley's inequality with the constant 4 sqrt 2 for 20 random sets.
func TestDudley(t *testing.T) {
	rng := seeded(2)
	for trial := range 20 {
		ps := cloud(rng, 10+10*trial, 1+trial)
		_, radii := Nets(ps)
		mean, dev := SupMean(rng, ps, 1000)
		if bound := 4 * math.Sqrt2 * EntropySum(radii); mean+4*dev > bound {
			t.Errorf("set %d: mean %g, bound %g", trial, mean, bound)
		}
	}
}

// The table of Section 10.9.
func TestTable(t *testing.T) {
	rng := seeded(3)
	for _, row := range []struct {
		dim       int
		sum, mean float64
	}{{2, 5.58, 3.38}, {5, 8.53, 5.64}, {20, 18.15, 12.46}} {
		ps := cloud(rng, 200, row.dim)
		_, radii := Nets(ps)
		s := EntropySum(radii)
		m, _ := SupMean(rng, ps, 10_000)
		near(t, "sum", s, row.sum, 0.0051)
		near(t, "mean", m, row.mean, 0.0051)
		if m < s/2 || m > s {
			t.Errorf("mean %g is not between %g and %g", m, s/2, s)
		}
	}
}

// Section 10.1: the maximum of Brownian motion, from exact grid means and from
// walks with a correction for the grid.
func TestBrownianMaximum(t *testing.T) {
	limit := math.Sqrt(2 / math.Pi)
	near(t, "limit", limit, 0.798, 0.0005)
	near(t, "grid 1000", GridWalkMean(1000)-1/(1000*math.Sqrt(2*math.Pi)), 0.779, 0.0005)
	near(t, "grid 10^6", GridWalkMean(1_000_000)-1/(1e6*math.Sqrt(2*math.Pi)), 0.797, 0.0005)
	near(t, "union bound 1000", math.Sqrt(2*math.Log(1000)), 3.72, 0.005)
	near(t, "union bound 10^6", math.Sqrt(2*math.Log(1e6)), 5.26, 0.005)
	const n, paths, correction = 1000, 20_000, 0.5826 // -zeta(1/2) / sqrt(2 pi)
	near(t, "corrected grid", GridWalkMean(n)+correction/math.Sqrt(n), limit, 3e-4)
	rng, s := seeded(4), 0.0
	for range paths {
		s += WalkMax(rng, n)
	}
	near(t, "corrected walks", s/paths+correction/math.Sqrt(n), limit, 0.015)
	s = 1 / math.Sqrt(2*math.Pi)
	for k := 1; k < 200; k++ {
		s += math.Sqrt(math.Pow(2, float64(1-k)) * math.Log(math.Pow(2, float64(k-1))+1))
	}
	near(t, "dyadic bound", s, 4.90, 0.005)
}

// The integrals and constants of Sections 10.3 to 10.7.
func TestConstants(t *testing.T) {
	root := func(f func(float64) float64) func(float64) float64 {
		return func(x float64) float64 { return math.Sqrt(f(x)) }
	}
	line := LineIntegral()
	half := line - (1/math.Sqrt2-0.5)*math.Sqrt(math.Log(2)) // two balls for 1/2 < e <= 1/sqrt 2
	near(t, "line", line, 0.966, 0.0005)
	near(t, "line to 1/2", half, 0.794, 0.0005)
	near(t, "Brownian bound", 4*math.Sqrt2*half, 4.49, 0.005)
	if CoverLine(0.75) != 1 || CoverLine(0.6) != 2 || CoverLine(0.5) != 3 || CoverLine(0.11) != 42 {
		t.Error("covering numbers of the line")
	}
	near(t, "sphere", 4*math.Sqrt2*integral(root(func(e float64) float64 { return math.Log(1 + 2/e) }), 0, 1), 7.65, 0.005)
	levels := 0.0
	for k := 1; k < 200; k++ {
		levels += math.Pow(2, float64(-k)) * math.Sqrt(float64(k))
	}
	near(t, "sum of the levels", levels, 1.3473, 0.0001)
	if 2*(1+levels) > 4.7 || 18.8 < 4*4.7 || 26*math.Sqrt2 > 37 || 8*math.Sqrt(6) > 20 {
		t.Error("a constant of Sections 10.4 to 10.6 is too small")
	}
	vc := integral(root(func(e float64) float64 { return math.Log(2 / e) }), 0, 0.5)
	near(t, "VC integral", vc, 0.7587, 0.0001)
	if 4*math.Sqrt(14)*vc > 11.4 || 2*(1+2*11.4) > 48 {
		t.Error("the constant of Section 10.7 is too small")
	}
	near(t, "half-planes", 48*math.Sqrt(3), 83.1, 0.05)
	if v := 2 + math.Pi*math.Pi/6*math.Sqrt(2*math.Pi)*upper(2); v > 2.1 {
		t.Errorf("bound of Section 10.8 is %g", v)
	}
}

// The table of Section 10.8.
func TestGap(t *testing.T) {
	for _, row := range []struct {
		n              int
		mean, integral float64
	}{{10, 1.043, 1.547}, {1000, 1.376, 2.037}, {1_000_000, 1.460, 2.360}} {
		near(t, "mean", GapMean(row.n), row.mean, 0.0006)
		near(t, "integral", GapIntegral(row.n), row.integral, 0.0006)
	}
	near(t, "two points", GapMean(2), math.Hypot(1, GapLength(2))/math.Sqrt(2*math.Pi), 1e-4)
	// The blocks of GapMean against the sum over all k.
	const n = 5000
	s := 0.0
	for i := range 351 {
		u := float64(i) * 0.02
		below, negative := 0.0, 0.0
		for k := 1; k <= n; k++ {
			p := upper(u / GapLength(k))
			below += math.Log1p(-p)
			negative += math.Log(max(p, 1e-300))
		}
		w := 0.02
		if i == 0 {
			w = 0.01
		}
		s += w * (-math.Expm1(below) - math.Exp(negative))
	}
	near(t, "blocks", GapMean(n), s, 1e-5)
}

func TestPathCount(t *testing.T) {
	// All sequences with m + 1 values, tried one by one.
	for m := 1; m <= 5; m++ {
		total, count := 1, int64(0)
		for range m + 1 {
			total *= m + 1
		}
		for code := range total {
			ok, last := true, -1
			for c, i := code, 0; i <= m; i++ {
				v := c % (m + 1)
				c /= m + 1
				if last >= 0 && (v > last+1 || v < last-1) {
					ok = false
				}
				last = v
			}
			if ok {
				count++
			}
		}
		if PathCount(m).Cmp(big.NewInt(count)) != 0 {
			t.Errorf("m = %d: %v paths, want %d", m, PathCount(m), count)
		}
	}
	if PathCount(8).Int64() != 40_503 {
		t.Errorf("m = 8: %v paths", PathCount(8))
	}
}

func TestLipschitzError(t *testing.T) {
	rng := seeded(5)
	near(t, "one point", LipschitzError([]float64{0.25}), (0.0625+0.5625)/2, 1e-12)
	xs := make([]float64, 30)
	for i := range xs {
		xs[i] = rng.Float64()
	}
	direct := integral(func(x float64) float64 {
		c := 0.0
		for _, v := range xs {
			if v <= x {
				c++
			}
		}
		return math.Abs(c/30 - x)
	}, 0, 1)
	near(t, "direct integral", LipschitzError(xs), direct, 1e-4)
	// The limit of sqrt(N) times the mean for the uniform law.
	near(t, "limit", math.Sqrt(2/math.Pi)*math.Pi/8, 0.313, 0.0005)
	const n, samples = 400, 4000
	s, ys := 0.0, make([]float64, n)
	for range samples {
		for i := range ys {
			ys[i] = rng.Float64()
		}
		s += LipschitzError(ys) * math.Sqrt(n)
	}
	near(t, "mean", s/samples, math.Sqrt(2/math.Pi)*math.Pi/8, 0.01)
}

// The example of Section 10.6 with 1,000 functions and one sample.
func TestThousandFunctions(t *testing.T) {
	rng := seeded(6)
	xs := make([]float64, 10_000)
	for i := range xs {
		xs[i] = rng.Float64()
	}
	all, largest := LipschitzError(xs), 0.0
	for range 1000 {
		z, s := NewZigzag(rng, 50), 0.0
		for _, x := range xs {
			s += z.At(x)
		}
		largest = max(largest, math.Abs(s/10_000-z.Mean()))
	}
	near(t, "largest error", largest, 0.0013, 0.00005)
	near(t, "supremum", all, 0.0025, 0.00005)
	if largest > all {
		t.Errorf("largest error %g is above the supremum %g", largest, all)
	}
	near(t, "union bound", math.Sqrt(math.Log(2000)/20_000), 0.0195, 0.00005)
}

// The numbers of the solutions.
func TestSolutions(t *testing.T) {
	log2 := math.Log(2)
	if n := int(math.Floor(4.90*4.90/(2*log2))) + 1; n != 18 || 1<<18+1 != 262_145 {
		t.Errorf("grid of the first answer: m = %d", n)
	}
	near(t, "exception 0.001", math.Sqrt(math.Log(2000)), 2.757, 0.0005)
	near(t, "root of log 2", math.Sqrt(log2), 0.833, 0.0005)
	near(t, "distance", math.Hypot(1, GapLength(2)), 1.261, 0.0005)
	near(t, "two points of 10.8", GapIntegral(2), 1.050, 0.0005)
	near(t, "entropy sum", 2*math.Sqrt(log2)+math.Sqrt(math.Log(3)), 2.713, 0.0005)
	near(t, "mean for two points", 1/math.Sqrt(2*math.Pi), 0.399, 0.0005)
	near(t, "short bound", 2*math.Sqrt2*math.Sqrt(log2), 2.355, 0.0005)
	near(t, "long bound", 4*math.Sqrt2*math.Sqrt(log2), 4.71, 0.005)
	near(t, "ratio", 2*math.Sqrt2*math.Sqrt(log2)*math.Sqrt(2*math.Pi), 5.9, 0.05)
	for n := 2; n < 100; n++ {
		if math.Sqrt((math.Log(3*float64(n))+1)/float64(n)) > 1.2 {
			t.Errorf("n = %d: volume part is above 1.2", n)
		}
	}
	if 2/math.Sqrt(log2) > 2.41 || 1.2*2.41 > 3 || math.Sqrt(math.Pi/2) > 1.26 {
		t.Error("a constant of the solutions is too small")
	}
	r := math.Cbrt(3 / (8 * math.Pi))
	near(t, "radius", r, 0.492, 0.0005)
	if r/2 < 0.24 || math.Sqrt(log2/8)/2 < 0.147 {
		t.Error("a constant of the solutions is too large")
	}
	for _, row := range []struct {
		n              int
		mean, integral float64
	}{{100, 1.287, 1.852}, {10_000, 1.419, 2.169}, {100_000, 1.444, 2.274}} {
		near(t, "mean", GapMean(row.n), row.mean, 0.0006)
		near(t, "integral", GapIntegral(row.n), row.integral, 0.0006)
	}
}
