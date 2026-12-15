// Package markov simulates finite Markov chains and computes their stationary
// laws, an example of P1 Chapter 12.
//
// A chain on the states 0, ..., n-1 is given by its transition matrix P, a
// square table of numbers at least 0 whose rows add up to 1: P[i][j] is the
// probability of a step from i to j. The package draws paths of a chain,
// counts the time spent in each state, moves a distribution forward by one
// step, finds the stationary law by power iteration, ranks the pages of a
// small web by PageRank, and simulates the gambler's ruin, the coupling of two
// copies of a chain and the returns of a simple random walk.
package markov

import (
	"errors"
	"math"
	"math/rand/v2"
)

// Chain is a finite Markov chain, given by its transition matrix.
type Chain struct {
	P [][]float64
}

// NewChain checks that P is a square matrix with entries at least 0 and row
// sums 1, up to a rounding error of 1e-9, and returns the chain.
func NewChain(P [][]float64) (*Chain, error) {
	n := len(P)
	if n == 0 {
		return nil, errors.New("markov: the matrix has no rows")
	}
	for _, row := range P {
		if len(row) != n {
			return nil, errors.New("markov: the matrix is not square")
		}
		s := 0.0
		for _, p := range row {
			if p < 0 {
				return nil, errors.New("markov: a transition probability is negative")
			}
			s += p
		}
		if math.Abs(s-1) > 1e-9 {
			return nil, errors.New("markov: a row does not add up to 1")
		}
	}
	return &Chain{P: P}, nil
}

// N returns the number of states.
func (c *Chain) N() int { return len(c.P) }

// Step draws the next state from the state i: it compares one uniform number
// with the running sums of row i.
func (c *Chain) Step(rng *rand.Rand, i int) int {
	u := rng.Float64()
	row := c.P[i]
	for j, p := range row {
		u -= p
		if u < 0 {
			return j
		}
	}
	// Rounding can leave u slightly above 0; return the last state with a
	// positive probability.
	for j := len(row) - 1; j >= 0; j-- {
		if row[j] > 0 {
			return j
		}
	}
	return i
}

// Simulate returns a path X_0, X_1, ..., X_steps of the chain that starts at
// the state start.
func (c *Chain) Simulate(rng *rand.Rand, start, steps int) []int {
	// region simulate
	path := make([]int, steps+1)
	path[0] = start
	for t := 1; t <= steps; t++ {
		path[t] = c.Step(rng, path[t-1]) // depends only on the present state
	}
	return path
	// endregion
}

// Occupation returns the fraction of the times 0, ..., len(path)-1 that the
// path spends in each of the n states.
func Occupation(path []int, n int) []float64 {
	occ := make([]float64, n)
	for _, s := range path {
		occ[s]++
	}
	for i := range occ {
		occ[i] /= float64(len(path))
	}
	return occ
}

// Forward returns the law of X_{t+1} when mu is the law of X_t: the row
// vector mu times P, with the entries sum_i mu_i P[i][j].
func (c *Chain) Forward(mu []float64) []float64 {
	// region forward
	n := c.N()
	next := make([]float64, n)
	for i := 0; i < n; i++ {
		if mu[i] == 0 {
			continue
		}
		for j := 0; j < n; j++ {
			next[j] += mu[i] * c.P[i][j] // P(X_t = i) P(i -> j)
		}
	}
	return next
	// endregion
}

// TV returns the total variation distance between two laws on the same
// states, half the sum of the absolute differences.
func TV(mu, nu []float64) float64 {
	d := 0.0
	for i := range mu {
		d += math.Abs(mu[i] - nu[i])
	}
	return d / 2
}

// PowerIteration starts from the uniform law and applies Forward until two
// successive laws differ by less than tol in total variation, or until
// maxIter steps. It returns the last law and the number of steps.
func (c *Chain) PowerIteration(tol float64, maxIter int) ([]float64, int) {
	// region power
	n := c.N()
	mu := make([]float64, n)
	for i := range mu {
		mu[i] = 1 / float64(n)
	}
	for k := 1; k <= maxIter; k++ {
		next := c.Forward(mu)
		if TV(next, mu) < tol {
			return next, k
		}
		mu = next
	}
	return mu, maxIter
	// endregion
}

// Google returns the transition matrix of the random surfer on a web with the
// links out[i] from page i: with probability d the surfer follows a link of
// the page, chosen uniformly, and with probability 1 - d jumps to a page
// chosen uniformly. A page with no links sends the surfer to a uniform page.
func Google(out [][]int, d float64) [][]float64 {
	// region google
	n := len(out)
	P := make([][]float64, n)
	for i := range P {
		P[i] = make([]float64, n)
		if len(out[i]) == 0 { // a dead end: jump anywhere
			for j := range P[i] {
				P[i][j] = 1 / float64(n)
			}
			continue
		}
		for j := range P[i] {
			P[i][j] = (1 - d) / float64(n)
		}
		for _, j := range out[i] {
			P[i][j] += d / float64(len(out[i]))
		}
	}
	return P
	// endregion
}

// RuinProbability returns the probability that a gambler who starts with i
// units, wins one unit with probability p and loses one with probability
// 1 - p in each game, reaches 0 before N.
func RuinProbability(i, N int, p float64) float64 {
	if p == 0.5 {
		return 1 - float64(i)/float64(N)
	}
	r := (1 - p) / p
	return (math.Pow(r, float64(i)) - math.Pow(r, float64(N))) / (1 - math.Pow(r, float64(N)))
}

// Ruin plays the gambler's ruin runs times from i and returns the fraction of
// the games that end at 0 and the mean number of steps.
func Ruin(rng *rand.Rand, i, N int, p float64, runs int) (float64, float64) {
	ruined, steps := 0, 0
	for r := 0; r < runs; r++ {
		x := i
		for x > 0 && x < N {
			if rng.Float64() < p {
				x++
			} else {
				x--
			}
			steps++
		}
		if x == 0 {
			ruined++
		}
	}
	return float64(ruined) / float64(runs), float64(steps) / float64(runs)
}

// CouplingTime runs two copies of the chain from x and y, independently until
// they meet, and returns the first time at which they are in the same state.
// After that time the copies can move together. It gives up after maxSteps
// steps and then returns -1.
func (c *Chain) CouplingTime(rng *rand.Rand, x, y, maxSteps int) int {
	// region coupling
	for t := 0; t <= maxSteps; t++ {
		if x == y {
			return t // from now on the two copies move together
		}
		x, y = c.Step(rng, x), c.Step(rng, y)
	}
	return -1
	// endregion
}

// ReturnFraction runs walks simple random walks on the lattice Z^d from the
// origin, each for at most steps steps, and returns the fraction that come
// back to the origin.
func ReturnFraction(rng *rand.Rand, d, steps, walks int) float64 {
	back := 0
	pos := make([]int, d)
	for w := 0; w < walks; w++ {
		clear(pos)
		for t := 1; t <= steps; t++ {
			k := rng.IntN(2 * d) // the axis k/2 and the direction k%2
			if k%2 == 0 {
				pos[k/2]++
			} else {
				pos[k/2]--
			}
			home := true
			for _, x := range pos {
				if x != 0 {
					home = false
					break
				}
			}
			if home {
				back++
				break
			}
		}
	}
	return float64(back) / float64(walks)
}
