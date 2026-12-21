package gnp

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestSampleEdges(t *testing.T) {
	// Each edge is a pair {U, V} with 0 <= U < V < n, and no pair comes twice.
	rng := rand.New(rand.NewPCG(1, 2))
	for _, p := range []float64{0, 0.01, 0.3, 0.9, 1} {
		n := 60
		seen := map[Edge]bool{}
		edges := Sample(n, p, rng)
		for _, e := range edges {
			if e.U < 0 || e.U >= e.V || e.V >= n {
				t.Fatalf("p = %v: bad edge %v", p, e)
			}
			if seen[e] {
				t.Fatalf("p = %v: edge %v twice", p, e)
			}
			seen[e] = true
		}
		if p == 1 && len(edges) != n*(n-1)/2 {
			t.Fatalf("p = 1 gives %d edges, not %d", len(edges), n*(n-1)/2)
		}
		if p == 0 && len(edges) != 0 {
			t.Fatalf("p = 0 gives %d edges", len(edges))
		}
	}
}

func TestSampleMeanEdges(t *testing.T) {
	// The number of edges of G(n, p) is binomial with N = C(n, 2) trials. The mean of 400 samples lies within
	// 3 standard deviations, 3 sqrt(N p (1 - p) / 400), of p N.
	rng := rand.New(rand.NewPCG(2026, 2))
	for _, c := range []struct {
		n int
		p float64
	}{{200, 0.05}, {1000, 0.002}, {50, 0.5}} {
		const trials = 400
		big := float64(c.n * (c.n - 1) / 2)
		sum := 0
		for i := 0; i < trials; i++ {
			sum += len(Sample(c.n, c.p, rng))
		}
		mean := float64(sum) / trials
		sd := math.Sqrt(big * c.p * (1 - c.p) / trials)
		if math.Abs(mean-c.p*big) > 3*sd {
			t.Fatalf("n = %d, p = %v: mean %v, expected %v within %v", c.n, c.p, mean, c.p*big, 3*sd)
		}
	}
}

func TestSamplePairs(t *testing.T) {
	// Each of the 10 pairs of 5 vertices is an edge with probability 0.3. In 20000 samples each frequency lies
	// within 4 standard deviations of 0.3, and so does the frequency of the slow sampler.
	rng := rand.New(rand.NewPCG(7, 2))
	const trials = 20000
	for _, f := range []func(int, float64, *rand.Rand) []Edge{Sample, SampleSlow} {
		count := map[Edge]int{}
		for i := 0; i < trials; i++ {
			for _, e := range f(5, 0.3, rng) {
				count[e]++
			}
		}
		sd := math.Sqrt(0.3 * 0.7 / trials)
		for v := 1; v < 5; v++ {
			for w := 0; w < v; w++ {
				fr := float64(count[Edge{w, v}]) / trials
				if math.Abs(fr-0.3) > 4*sd {
					t.Fatalf("pair {%d,%d}: frequency %v", w, v, fr)
				}
			}
		}
	}
}

func TestComponentsSum(t *testing.T) {
	// The sizes of the components add up to n, for sparse and dense graphs.
	rng := rand.New(rand.NewPCG(3, 2))
	for _, c := range []float64{0.5, 1, 2, 5} {
		n := 2000
		sizes := Components(n, Sample(n, c/float64(n), rng))
		total := 0
		for i, s := range sizes {
			total += s
			if i > 0 && s > sizes[i-1] {
				t.Fatalf("c = %v: sizes not in decreasing order", c)
			}
		}
		if total != n {
			t.Fatalf("c = %v: the sizes add up to %d, not %d", c, total, n)
		}
	}
	if s := Components(4, []Edge{{0, 1}, {2, 3}}); len(s) != 2 || s[0] != 2 || s[1] != 2 {
		t.Fatalf("two edges: sizes %v", s)
	}
}

func TestGiantFraction(t *testing.T) {
	// beta(2) = 0.7968 to four places, beta(c) = 0 for c <= 1, and each root solves its equation.
	if b := GiantFraction(2); math.Abs(b-0.7968) > 5e-5 {
		t.Fatalf("beta(2) = %v", b)
	}
	if GiantFraction(1) != 0 || GiantFraction(0.5) != 0 {
		t.Fatal("beta(c) is not 0 for c <= 1")
	}
	for _, c := range []float64{1.1, 1.5, 3, 5} {
		b := GiantFraction(c)
		if b <= 0 || math.Abs(1-b-math.Exp(-c*b)) > 1e-9 {
			t.Fatalf("c = %v: beta = %v does not solve the equation", c, b)
		}
	}
}

func TestGiantSize(t *testing.T) {
	// For n = 20000 and c = 2 the largest component has about 0.7968 n vertices, and the second has fewer than
	// 20 ln n, about 198.
	rng := rand.New(rand.NewPCG(5, 2))
	n := 20000
	sizes := Components(n, Sample(n, 2/float64(n), rng))
	if f := float64(sizes[0]) / float64(n); math.Abs(f-GiantFraction(2)) > 0.02 {
		t.Fatalf("largest fraction %v", f)
	}
	if float64(sizes[1]) > 20*math.Log(float64(n)) {
		t.Fatalf("second component has %d vertices", sizes[1])
	}
}

func TestIsolatedMean(t *testing.T) {
	// At p = ln n / n the mean number of isolated vertices is n (1 - p)^(n - 1), about 0.98 for n = 1000. The mean of
	// 400 samples lies within 0.2 of it.
	rng := rand.New(rand.NewPCG(11, 2))
	n := 1000
	p := math.Log(float64(n)) / float64(n)
	want := float64(n) * math.Pow(1-p, float64(n-1))
	sum := 0
	for i := 0; i < 400; i++ {
		sum += Isolated(n, Sample(n, p, rng))
	}
	if got := float64(sum) / 400; math.Abs(got-want) > 0.2 {
		t.Fatalf("mean %v, expected %v", got, want)
	}
}

func TestConnectedScan(t *testing.T) {
	// At p = (ln n + c)/n with n = 1000 and 1000 trials, the fraction of connected graphs lies within 0.05 of
	// exp(-exp(-c)) for c = -1, 0, 1. The fractions are the answer of the compute exercise.
	rng := rand.New(rand.NewPCG(2026, 2))
	n := 1000
	cs := []float64{-1, 0, 1}
	ps := make([]float64, len(cs))
	for i, c := range cs {
		ps[i] = (math.Log(float64(n)) + c) / float64(n)
	}
	got := Scan(n, ps, 1000, Connected, rng)
	for i, c := range cs {
		want := math.Exp(-math.Exp(-c))
		t.Logf("c = %v: connected fraction %.3f, limit %.3f", c, got[i], want)
		if math.Abs(got[i]-want) > 0.05 {
			t.Fatalf("c = %v: fraction %v, limit %v", c, got[i], want)
		}
	}
}

func TestTriangleScan(t *testing.T) {
	// The fraction of graphs of G(200, p) with a triangle grows with p: below 0.05 at p = 0.001, above 0.95 at
	// p = 0.05.
	rng := rand.New(rand.NewPCG(9, 2))
	got := Scan(200, []float64{0.001, 0.01, 0.05}, 200, HasTriangle, rng)
	if got[0] > 0.05 || got[2] < 0.95 || got[1] < got[0] || got[2] < got[1] {
		t.Fatalf("triangle fractions %v", got)
	}
}
