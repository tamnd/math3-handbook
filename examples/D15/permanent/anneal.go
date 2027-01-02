package permanent

import (
	"math"
	"math/rand/v2"
)

// IdealWeights returns w*(u, v) = lambda(M) / lambda(M(u, v)), computed
// with Ryser's formula.
func IdealWeights(lam [][]float64) [][]float64 {
	n := len(lam)
	z := Ryser(lam)
	w := make([][]float64, n)
	for u := range w {
		w[u] = make([]float64, n)
		for v := range w[u] {
			w[u][v] = z / Ryser(Minor(lam, u, v))
		}
	}
	return w
}

// Params sets the sizes of the runs of Estimate. Each run of the chain
// has Steps steps and starts where the run before it stopped.
type Params struct {
	Steps int    // steps in each run
	Seed  uint64 // seed of the generator
}

// HasPerfect reports whether the nonzero entries of a contain a perfect
// matching, by augmenting paths as in D12 Chapter 9.
func HasPerfect(a [][]float64) bool {
	n := len(a)
	col := make([]int, n)
	for v := range col {
		col[v] = -1
	}
	var try func(u int, seen []bool) bool
	try = func(u int, seen []bool) bool {
		for v := 0; v < n; v++ {
			if a[u][v] != 0 && !seen[v] {
				seen[v] = true
				if col[v] < 0 || try(col[v], seen) {
					col[v] = u
					return true
				}
			}
		}
		return false
	}
	for u := 0; u < n; u++ {
		if !try(u, make([]bool, n)) {
			return false
		}
	}
	return true
}

// region anneal
// Estimate returns an estimate of per(a) for a square matrix a with
// entries >= 0, by the annealing of 12.6 and 12.7. It is a Monte Carlo
// algorithm.
func Estimate(a [][]float64, prm Params) float64 {
	n := len(a)
	if !HasPerfect(a) {
		return 0
	}
	amax, amin := 0.0, math.Inf(1)
	for _, row := range a {
		for _, x := range row {
			amax = max(amax, x)
			if x > 0 {
				amin = min(amin, x)
			}
		}
	}
	zeta := math.Pow(amin/amax, float64(n)) / Factorial(n)
	r := math.Pow(2, -1/(2*float64(n)))
	target := Fill(n, zeta)
	lam := Fill(n, 1) // lambda_0 = 1 on every pair
	w := Fill(n, float64(n))
	for u := range a {
		for v, x := range a[u] {
			if x > 0 {
				target[u][v] = x / amax
			}
		}
	}
	rng := rand.New(rand.NewPCG(prm.Seed, 12))
	c := NewChain(lam, w)
	est := Factorial(n) // Z_0 = n!
	for !equal(lam, target) {
		next := Fill(n, 0)
		for u := range next {
			for v := range next[u] {
				next[u][v] = max(r*lam[u][v], target[u][v])
			}
		}
		// the ratio Z_i / Z_{i-1} from the perfect matchings
		est *= mean(c, prm.Steps, rng, func(row []int) float64 {
			x := 1.0
			for u, v := range row {
				x *= next[u][v] / lam[u][v]
			}
			return x
		})
		// new weights from the shares of the classes at next
		c.Lam = next
		refine(c, prm.Steps, rng)
		lam = next
	}
	// the last factor: the share of the matchings inside a
	est *= mean(c, prm.Steps, rng, func(row []int) float64 {
		for u, v := range row {
			if a[u][v] == 0 {
				return 0
			}
		}
		return 1
	})
	return est * math.Pow(amax, float64(n))
}

// endregion

// mean runs the chain for steps steps and returns the mean of g over the
// visits to perfect matchings.
func mean(c *Chain, steps int, rng *rand.Rand,
	g func([]int) float64) float64 {
	s, k := 0.0, 0
	for t := 0; t < steps; t++ {
		c.Step(rng)
		if c.HU < 0 {
			s += g(c.Row)
			k++
		}
	}
	if k == 0 {
		return 1
	}
	return s / float64(k)
}

// region refine
// refine runs the chain for steps steps, counts the visits N0 to perfect
// matchings and Nuv to each class M(u, v), and sets w(u, v) to
// w(u, v) N0 / Nuv, as in prop:jsv-weights-from-samples.
func refine(c *Chain, steps int, rng *rand.Rand) {
	n := c.N
	cnt := make([]int, n*n+1)
	for t := 0; t < steps; t++ {
		c.Step(rng)
		cnt[c.Class()]++
	}
	w := Fill(n, 0)
	for u := 0; u < n; u++ {
		for v := 0; v < n; v++ {
			k := max(cnt[1+n*u+v], 1)
			w[u][v] = c.W[u][v] * float64(cnt[0]) / float64(k)
		}
	}
	c.W = w
}

// endregion

func equal(a, b [][]float64) bool {
	for i := range a {
		for j := range a[i] {
			if a[i][j] != b[i][j] {
				return false
			}
		}
	}
	return true
}
