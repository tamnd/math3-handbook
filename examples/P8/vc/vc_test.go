package vc

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
	"testing"
)

func seeded(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 2026)) }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

// Half-planes cut 14 subsets out of 4 points and 92 out of 10 points in general
// position, against the bounds 15 and 176 with d = 3.
func TestHalfPlaneCounts(t *testing.T) {
	for n := 2; n <= 14; n++ {
		for s := range uint64(5) {
			got := len(HalfPlanes(Gaussian(seeded(s), n)))
			if want := HalfPlaneCount(int64(n)).Int64(); int64(got) != want {
				t.Errorf("n = %d: %d subsets, want %d", n, got, want)
			}
		}
	}
	for _, c := range []struct{ n, count, bound int64 }{{3, 8, 8}, {4, 14, 15}, {10, 92, 176}} {
		if got := HalfPlaneCount(c.n).Int64(); got != c.count {
			t.Errorf("count(%d) = %d, want %d", c.n, got, c.count)
		}
		if got := Sauer(c.n, 3).Int64(); got != c.bound {
			t.Errorf("Sauer(%d, 3) = %d, want %d", c.n, got, c.bound)
		}
	}
}

// The numbers of the text for ten points: all subsets of at most three points
// are shattered.
func TestTenPoints(t *testing.T) {
	growth, dim, shattered := HalfPlanes(Gaussian(seeded(1), 10)).Growth(10)
	if dim != 3 || growth[4] != 14 || growth[10] != 92 || shattered != 176 {
		t.Errorf("dimension %d, growth %v, %d shattered sets", dim, growth, shattered)
	}
}

// Both positions of four points: a convex quadrilateral and a triangle with a
// point inside.
func TestFourPoints(t *testing.T) {
	for _, ps := range [][]Point{
		{{0, 0}, {4, 0}, {5, 4}, {0, 3}},
		{{0, 0}, {6, 0}, {2, 5}, {2.5, 1.5}},
	} {
		growth, dim, _ := HalfPlanes(ps).Growth(4)
		if growth[4] != 14 || growth[3] != 8 || dim != 3 {
			t.Errorf("growth %v, dimension %d", growth, dim)
		}
	}
}

func TestGrowthSmall(t *testing.T) {
	const n = 10
	var lines, intervals, all Class
	for i := 0; i <= n; i++ {
		lines = append(lines, 1<<i-1)
		for j := i; j <= n; j++ {
			intervals = append(intervals, (1<<j-1)&^(1<<i-1))
		}
	}
	for a := range uint64(16) {
		all = append(all, a)
	}
	for _, c := range []struct {
		name       string
		c          Class
		dim, count int
	}{
		{"empty class", Class{}, -1, 0},
		{"one set", Class{5}, 0, 1},
		{"half-lines", lines, 1, n + 1},
		{"intervals", intervals, 2, n*(n+1)/2 + 1},
		{"all subsets of four points", all, 4, 16},
	} {
		growth, dim, _ := c.c.Growth(n)
		if dim != c.dim || growth[n] != c.count {
			t.Errorf("%s: dimension %d, growth %d", c.name, dim, growth[n])
		}
	}
}

// Pajor's lemma and the lemma of Sauer and Shelah for random classes on 8
// points.
func TestPajor(t *testing.T) {
	rng := seeded(3)
	for trial := range 400 {
		seen := map[uint64]bool{}
		var c Class
		for range 1 + rng.IntN(200) {
			a := rng.Uint64N(256)
			if trial%2 == 1 {
				a &= rng.Uint64N(256) // sparse sets
			}
			if !seen[a] {
				seen[a] = true
				c = append(c, a)
			}
		}
		growth, dim, shattered := c.Growth(8)
		if shattered < len(c) {
			t.Fatalf("%d sets shatter only %d", len(c), shattered)
		}
		for k, g := range growth {
			if int64(g) > Sauer(int64(k), int64(dim)).Int64() {
				t.Fatalf("growth %d at %d, dimension %d", g, k, dim)
			}
			if k >= dim && dim > 0 && float64(g) > math.Pow(math.E*float64(k)/float64(dim), float64(dim)) {
				t.Fatalf("power bound fails at %d", k)
			}
		}
	}
}

func TestHalfLineError(t *testing.T) {
	rng := seeded(4)
	for range 50 {
		xs := make([]float64, 20)
		for i := range xs {
			xs[i] = rng.Float64()
		}
		direct := 0.0
		for k := range 200001 {
			u, c := float64(k)/200000, 0
			for _, x := range xs {
				if x <= u {
					c++
				}
			}
			direct = max(direct, math.Abs(float64(c)/20-u))
		}
		got := HalfLineError(xs)
		if direct > got+1e-12 || direct < got-1e-5 {
			t.Errorf("error %v, direct search %v", got, direct)
		}
	}
}

// The error over half-planes against a direct search over many half-planes.
func TestHalfPlaneError(t *testing.T) {
	for s := range uint64(2) {
		ps := Gaussian(seeded(s), 12)
		got, direct := HalfPlaneError(ps), 0.0
		for k := range 1200 {
			a := 2 * math.Pi * float64(k) / 1200
			for h := -300; h <= 300; h++ {
				u, c := float64(h)/100, 0
				for _, p := range ps {
					if math.Cos(a)*p.X+math.Sin(a)*p.Y > u {
						c++
					}
				}
				direct = max(direct, math.Abs(float64(c)/12-math.Erfc(u/math.Sqrt2)/2))
			}
		}
		if direct > got+1e-12 || direct < got-0.01 {
			t.Errorf("seed %d: error %v, direct search %v", s, got, direct)
		}
	}
}

// The largest signed average from the sweep against the list of all subsets.
func TestHalfPlaneSum(t *testing.T) {
	for s := range uint64(20) {
		ps := Gaussian(seeded(s), 11)
		got := HalfPlaneSum(seeded(s+100), ps)
		rng, plus := seeded(s+100), uint64(0)
		for i := range ps {
			if rng.IntN(2) == 1 {
				plus |= 1 << i
			}
		}
		want := 0
		for _, a := range HalfPlanes(ps) {
			want = max(want, bits.OnesCount64(a&plus)-bits.OnesCount64(a&^plus))
		}
		near(t, "largest signed average", got, float64(want)/11, 1e-12)
	}
}

func TestBounds(t *testing.T) {
	const n = 10000
	if got := Sauer(n, 3).String(); got != "166666675001" {
		t.Errorf("Sauer(%d, 3) = %s", n, got)
	}
	if got := HalfPlaneCount(n).String(); got != "99990002" {
		t.Errorf("count(%d) = %s", n, got)
	}
	near(t, "bound with d = 3", UniformBound(n, Sauer(n, 3)), 0.146, 5e-4)
	near(t, "bound with the count", UniformBound(n, HalfPlaneCount(n)), 0.124, 5e-4)
	near(t, "bound for costs", 2*math.Sqrt(2*math.Log(99990002)/n), 0.1214, 5e-5)
	near(t, "half-lines, N = 100", UniformBound(100, big.NewInt(101)), 0.652, 5e-4)
	near(t, "half-lines with the best constant", math.Sqrt(math.Pi/200), 0.125, 5e-4)
	near(t, "last term of the data bound", 3*math.Sqrt(2*math.Log(40)/n), 0.0815, 5e-5)
	near(t, "error for three points", HalfLineError([]float64{0.9, 0.2, 0.5}), 0.9-2.0/3, 1e-12)
}

// The mean of the largest error over half-planes, with the bound. The table is
// in the solution of the exercise.
func TestHalfPlaneTable(t *testing.T) {
	for _, c := range []struct {
		n, draws    int
		mean, bound float64
	}{{10, 1000, 0.3734, 2.043}, {30, 500, 0.2251, 1.411}, {100, 200, 0.1231, 0.890}, {300, 50, 0.0716, 0.568}, {1000, 20, 0.0425, 0.341}} {
		rng := seeded(uint64(c.n))
		m, sd := Mean(c.draws, func() float64 { return HalfPlaneError(Gaussian(rng, c.n)) })
		t.Logf("N = %d: mean %.4f (standard error %.4f)", c.n, m, sd/math.Sqrt(float64(c.draws)))
		near(t, "mean", m, c.mean, 6e-5)
		near(t, "bound", UniformBound(int64(c.n), HalfPlaneCount(int64(c.n))), c.bound, 6e-4)
	}
}

// walkMax returns the mean of max(0, S_1, ..., S_n)/n for a fair walk, from
// the exact law of the pair (maximum, distance of the walk below it).
func walkMax(n int) float64 {
	mean, gap := 0.0, make([]float64, n+2)
	gap[0] = 1
	for range n {
		next := make([]float64, n+2)
		mean += gap[0] / 2 // a step up at the maximum
		next[0] = gap[0]/2 + gap[1]/2
		for k := 1; k <= n; k++ {
			next[k] = gap[k-1]/2 + gap[k+1]/2
		}
		gap = next
	}
	return mean / float64(n)
}

func TestRademacher(t *testing.T) {
	near(t, "half-lines, N = 100", walkMax(100), 0.0750, 5e-5)
	rng := seeded(7)
	m, _ := Mean(5000, func() float64 { return HalfLineSum(rng, 100) })
	near(t, "half-lines by draws", m, walkMax(100), 0.004)
	ps := Gaussian(rng, 100)
	m, sd := Mean(1000, func() float64 { return HalfPlaneSum(rng, ps) })
	t.Logf("half-planes N = 100: %.4f sd %.4f", m, sd)
	near(t, "half-planes by draws", m, 0.130, 5e-4)
	near(t, "bound", math.Sqrt(2*math.Log(9902)/100), 0.429, 5e-4)
}
