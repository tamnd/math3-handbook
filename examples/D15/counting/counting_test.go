package counting

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

// randomGraph returns a graph on n vertices where each pair is an edge with
// the chance p, in a random order.
func randomGraph(n int, p float64, rng *rand.Rand) *Graph {
	var e [][2]int
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if rng.Float64() < p {
				e = append(e, [2]int{u, v})
			}
		}
	}
	rng.Shuffle(len(e), func(i, j int) { e[i], e[j] = e[j], e[i] })
	return NewGraph(n, e)
}

// TestMatchingRatios checks prop:cntg-matching-ratios: each ratio lies in
// [1/2, 1], on 200 random graphs.
func TestMatchingRatios(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	half, one := big.NewRat(1, 2), big.NewRat(1, 1)
	for k := 0; k < 200; k++ {
		g := randomGraph(2+rng.IntN(9), rng.Float64(), rng)
		for i, r := range MatchingRatios(g) {
			if r.Cmp(half) < 0 || r.Cmp(one) > 0 {
				t.Fatalf("graph %d, ratio %d: %v", k, i+1, r)
			}
		}
	}
}

// TestColouringRatios checks prop:cntg-colouring-ratios: for q > Delta each
// ratio is at least (q - Delta)/(q - Delta + 1), on random graphs, and the
// last ratio of K_{Delta+1} attains the bound.
func TestColouringRatios(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 4))
	for k := 0; k < 100; k++ {
		g := randomGraph(2+rng.IntN(5), rng.Float64(), rng)
		d := g.MaxDegree()
		for q := d + 1; q <= d+3; q++ {
			low := big.NewRat(int64(q-d), int64(q-d+1))
			for i, r := range ColouringRatios(g, q) {
				if r.Cmp(low) < 0 {
					t.Fatalf("graph %d, q = %d, ratio %d: %v", k, q, i+1, r)
				}
			}
		}
	}
	for d := 1; d <= 4; d++ {
		for q := d + 1; q <= d+3; q++ {
			r := ColouringRatios(Complete(d+1), q)
			if r[len(r)-1].Cmp(big.NewRat(int64(q-d), int64(q-d+1))) != 0 {
				t.Fatalf("K_%d with q = %d: last ratio %v", d+1, q, r[len(r)-1])
			}
		}
	}
}

// TestSampleUniform draws 36000 exact samples of the matchings of C_6 and
// checks the chi-squared statistic against the 99.9% point 40.79 of the law
// with 17 degrees of freedom.
func TestSampleUniform(t *testing.T) {
	c := NewCounter(Cycle(6))
	rng := rand.New(rand.NewPCG(5, 6))
	counts := map[uint64]int{}
	for i := 0; i < 36000; i++ {
		counts[matchingKey(c.Sample(c.All(), rng))]++
	}
	if x := chiSquareUniform(counts, 18, 36000); len(counts) != 18 || x > 40.79 {
		t.Fatalf("%d cells, statistic %v", len(counts), x)
	}
}

// TestExactCounterSampler checks the exercise on exact counters: with exact
// counts the walk of alg:cntg-jvv-sampler reaches each matching with the
// chance 1/f, so the product p of the shares is 1/f.
func TestExactCounterSampler(t *testing.T) {
	c := NewCounter(Grid(3, 3))
	f, _ := new(big.Float).SetInt(c.Count(c.All())).Float64()
	rng := rand.New(rand.NewPCG(7, 8))
	for i := 0; i < 2000; i++ {
		_, p, ok := JVVWalk(c, ExactCounter(c), rng)
		if !ok || math.Abs(p*f-1) > 1e-12 {
			t.Fatalf("walk %d: p = %v, 1/f = %v", i, p, 1/f)
		}
	}
}

// TestVarianceBound checks with exact fractions that s = ceil(16 c l/eps^2)
// gives (1 + c/s)^l - 1 <= eps^2/8, as in the proof of
// thm:cntg-product-estimator, for c in {1, 2}, l up to 40 and eps in {1, 1/2,
// 1/4, 1/10}.
func TestVarianceBound(t *testing.T) {
	for _, c := range []int64{1, 2} {
		for l := 1; l <= 40; l++ {
			for _, inv := range []int64{1, 2, 4, 10} {
				s := 16 * c * int64(l) * inv * inv
				p := big.NewRat(1, 1)
				step := new(big.Rat).Add(big.NewRat(1, 1), big.NewRat(c, s))
				for i := 0; i < l; i++ {
					p.Mul(p, step)
				}
				p.Sub(p, big.NewRat(1, 1))
				if p.Cmp(big.NewRat(1, 8*inv*inv)) > 0 {
					t.Fatalf("c = %d, l = %d, eps = 1/%d", c, l, inv)
				}
			}
		}
	}
}

// TestKarpLubyUnbiased checks that the chance of a hit in one trial of
// thm:cntg-karp-luby is |U|/sum |S_j|, on a formula with 8 variables, by
// 200000 trials.
func TestKarpLubyUnbiased(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 10))
	f := RandomDNF(8, 6, 3, rng)
	_, tot := f.Sizes()
	p := float64(f.Count()) / float64(tot)
	k := newKL(f)
	hit := 0
	n := 200000
	for i := 0; i < n; i++ {
		if k.trial(rng) {
			hit++
		}
	}
	if math.Abs(float64(hit)/float64(n)-p) > 4*math.Sqrt(p*(1-p)/float64(n)) {
		t.Fatalf("hit rate %v, want %v", float64(hit)/float64(n), p)
	}
}
