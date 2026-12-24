package generic

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/P8/chaining"
)

func seeded(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 12)) }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %g", name, got, want, tol)
	}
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

// chain returns the largest sum over m of 2^(m/2) d(t, T_m) with the exact
// distance from the sets.
func chain(n int, dist func(i, j int) float64, centres, sizes []int) float64 {
	best := 0.0
	for t := range n {
		s := 0.0
		for m, size := range sizes {
			d := math.Inf(1)
			for _, c := range centres[:size] {
				d = min(d, dist(t, c))
			}
			s += math.Pow(2, float64(m)/2) * d
		}
		best = max(best, s)
	}
	return best
}

// Each sequence is admissible and increasing, and the value is at least the
// sum with the nearest points.
func TestPartition(t *testing.T) {
	rng := seeded(1)
	for trial := range 20 {
		ps := cloud(rng, 20+15*trial, 1+trial%5)
		ps = append(ps, ps[3]) // a repeated point
		dist := Euclid(ps)
		centres, sizes, value := Partition(len(ps), dist)
		if sizes[0] != 1 || !slices.IsSorted(sizes) || sizes[len(sizes)-1] != len(centres) {
			t.Fatalf("sizes %v", sizes)
		}
		for m, size := range sizes {
			if m > 0 && float64(size) > math.Pow(2, math.Pow(2, float64(m))) {
				t.Errorf("level %d has %d points", m, size)
			}
		}
		if exact := chain(len(ps), dist, centres, sizes); exact > value+1e-9 {
			t.Errorf("value %g is less than the sum %g", value, exact)
		}
		if len(centres) != len(ps)-1 {
			t.Errorf("%d centres for %d points", len(centres), len(ps)-1)
		}
	}
	_, _, value := Partition(3, func(i, j int) float64 { return math.Abs([]float64{0, 1, 3}[i] - []float64{0, 1, 3}[j]) })
	near(t, "points 0, 1, 3", value, 2, 1e-12)
}

// The points of Section 12.1: the sums of the text for n up to 10^5.
func TestGap(t *testing.T) {
	for _, n := range []int{10, 100, 1000, 10_000, 100_000} {
		row, columns := Gap(n)
		t.Logf("n = %d: row %.3f, columns %.3f, without the last point %.3f", n, row, columns, GapWithoutEnd(n))
		if row >= 5.8 {
			t.Errorf("n = %d: sum %g", n, row)
		}
		if columns < row {
			t.Errorf("n = %d: sum of the largest terms %g", n, columns)
		}
	}
	// The algorithm finds the same sets.
	for _, n := range []int{10, 100, 700} {
		ps := make([][]float64, n)
		for k := range ps {
			ps[k] = make([]float64, n)
			ps[k][k] = chaining.GapLength(k + 1)
		}
		centres, sizes, value := Partition(n, Euclid(ps))
		row, _ := Gap(n)
		near(t, "greedy value", value, row, 1e-9)
		for i, c := range centres {
			if want := i - 1; i > 0 && c != want || i == 0 && c != n-1 {
				t.Fatalf("n = %d: centre %d is the point %d", n, i, c+1)
			}
		}
		t.Logf("n = %d: sizes %v, value %.3f", n, sizes, value)
	}
}

func TestTree(t *testing.T) {
	for h := range 4 {
		n, dist := Tree(h)
		_, sizes, value := Partition(n, dist)
		t.Logf("h = %d: %d leaves, sizes %v, value %.3f", h, n, sizes, value)
		if value < 0.5 || value > 2*3.42 {
			t.Errorf("h = %d: value %g", h, value)
		}
	}
}

func TestEqual(t *testing.T) {
	near(t, "two points", Equal(2), 1, 0)
	near(t, "1000 points", math.Sqrt2*Equal(1000), 10.24, 0.005)
	for _, n := range []int{2, 3, 4, 5, 16, 17, 256, 257, 300} {
		_, _, value := Partition(n, func(i, j int) float64 {
			if i == j {
				return 0
			}
			return 1
		})
		near(t, "equal distances", value, Equal(n), 1e-12)
	}
	low, high := math.Inf(1), 0.0
	for n := 2; n < 1_000_000; n++ {
		r := Equal(n) / math.Sqrt(math.Log(float64(n)))
		low, high = min(low, r), max(high, r)
	}
	t.Logf("gamma_2 / sqrt(log N) between %.3f and %.3f", low, high)
}

// The constant of Theorem gnc-upper, by the trapezoidal rule.
func TestConstants(t *testing.T) {
	const step = 1e-4
	s := step / 2
	for i := 1; i < 100_000; i++ {
		u := float64(i) * step
		g := 0.0
		for n := 1; n < 12; n++ {
			g += 2 * math.Exp(min(9, -math.Pow(2, float64(n))*(u*u-1.5*math.Ln2)))
		}
		s += step * min(1, g)
	}
	near(t, "integral", (1+math.Sqrt2)*s, 3.378, 0.001)
	near(t, "first points", 2/(math.Sqrt2-1)/math.Sqrt(math.Ln2), 5.7995, 1e-4)
	if v := (2 + math.Sqrt2) * 16 * math.Sqrt2 / (1 - math.Sqrt2/4); v > 120 {
		t.Errorf("constant of the partition theorem %g", v)
	}
	if v := (2 + 2/(math.Sqrt2-1)) / math.Sqrt(math.Ln2); v > 9 {
		t.Errorf("constant of the entropy bound %g", v)
	}
	if v := math.Sqrt(3) * math.Sqrt(800); math.Hypot(v, 5*math.Sqrt(3)) > 50 {
		t.Errorf("constant of the increments %g", v)
	}
}

// The table of Section 12.9. The mean is at most 5 times the value.
func TestTable(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 10)) // the points of the table of Chapter 10
	for _, dim := range []int{2, 5, 20} {
		ps := cloud(rng, 200, dim)
		_, radii := chaining.Nets(ps)
		entropy := chaining.EntropySum(radii)
		mean, dev := chaining.SupMean(rng, ps, 10_000)
		_, _, value := Partition(len(ps), Euclid(ps))
		t.Logf("dim %d: entropy %.2f, value %.2f, mean %.2f", dim, entropy, value, mean)
		if mean-4*dev > 5*value {
			t.Errorf("mean %g, value %g", mean, value)
		}
	}
	for _, n := range []int{20, 200} {
		ps := make([][]float64, n)
		for k := range ps {
			ps[k] = make([]float64, n)
			ps[k][k] = chaining.GapLength(k + 1)
		}
		_, radii := chaining.Nets(ps)
		_, _, value := Partition(n, Euclid(ps))
		t.Logf("gap %d: entropy %.3f value %.3f mean %.3f", n, chaining.EntropySum(radii), value, chaining.GapMean(n))
	}
}

// The compute exercise: 50 random sets.
func TestRandomSets(t *testing.T) {
	rng := seeded(5)
	low, high := math.Inf(1), 0.0
	for range 50 {
		dim := 1 + rng.IntN(30)
		ps := cloud(rng, 10+rng.IntN(191), dim)
		for _, p := range ps { // a random length for each point
			c := math.Pow(10, -2*rng.Float64())
			for j := range p {
				p[j] *= c
			}
		}
		_, _, value := Partition(len(ps), Euclid(ps))
		mean, _ := chaining.SupMean(rng, ps, 2000)
		low, high = min(low, value/mean), max(high, value/mean)
	}
	t.Logf("value / mean between %.3f and %.3f", low, high)
	if low < 0.2 {
		t.Errorf("a ratio %g below 1/5", low)
	}
}
