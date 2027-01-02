package counting

import (
	"math"
	"math/big"
	"math/rand/v2"
)

// proper reports whether x is a proper colouring of g.
func proper(g *Graph, x []int) bool {
	for _, e := range g.Edges {
		if x[e[0]] == x[e[1]] {
			return false
		}
	}
	return true
}

// CountColourings returns the number of proper q-colourings of g, by trying
// all q^N maps.
func CountColourings(g *Graph, q int) int64 {
	x := make([]int, g.N)
	var n int64
	for {
		if proper(g, x) {
			n++
		}
		i := 0
		for i < g.N && x[i] == q-1 {
			x[i] = 0
			i++
		}
		if i == g.N {
			return n
		}
		x[i]++
	}
}

// ColouringRatios returns rho_i = |Omega(G_i)|/|Omega(G_{i-1})| for i = 1,
// ..., m, with G_i the first i edges.
func ColouringRatios(g *Graph, q int) []*big.Rat {
	var r []*big.Rat
	prev := CountColourings(g.Prefix(0), q)
	for i := 1; i <= len(g.Edges); i++ {
		cur := CountColourings(g.Prefix(i), q)
		r = append(r, big.NewRat(cur, prev))
		prev = cur
	}
	return r
}

// Greedy returns a proper q-colouring of g found by the greedy method; q must
// exceed the largest degree.
func Greedy(g *Graph, q int) []int {
	x := make([]int, g.N)
	for v := range x {
		x[v] = -1
	}
	for v := range x {
		used := make([]bool, q)
		for _, u := range g.Adj[v] {
			if x[u] >= 0 {
				used[x[u]] = true
			}
		}
		for c := 0; c < q; c++ {
			if !used[c] {
				x[v] = c
				break
			}
		}
	}
	return x
}

// GlauberStep makes one step of Glauber dynamics: a uniform vertex w takes a
// uniform colour that no neighbour has.
func GlauberStep(g *Graph, q int, x []int, rng *rand.Rand) {
	w := rng.IntN(g.N)
	used := make([]bool, q)
	for _, u := range g.Adj[w] {
		used[x[u]] = true
	}
	var free []int
	for c := 0; c < q; c++ {
		if !used[c] {
			free = append(free, c)
		}
	}
	x[w] = free[rng.IntN(len(free))]
}

// MixingBound returns the bound ceil((q - d)/(q - 2d) n (ln n + ln(1/eps)))
// of thm:mcmc-colourings.
func MixingBound(n, d, q int, eps float64) int {
	return int(math.Ceil(float64(q-d) / float64(q-2*d) * float64(n) * (math.Log(float64(n)) + math.Log(1/eps))))
}

// JVVSamples returns the numbers of thm:cntg-jvv-counting: the sampling
// tolerance eps/(6l) and s = ceil(1152 l/eps^2) samples for each ratio.
func JVVSamples(l int, eps float64) (float64, int) {
	return eps / (6 * float64(l)), int(math.Ceil(1152 * float64(l) / (eps * eps)))
}

// region colour-estimate
// ProductColourings estimates the number of proper q-colourings of g as q^N
// times the product of the sample means. For each i it draws s colourings of
// G_{i-1} and counts those that are proper on the edge e_i. If chain is true,
// a sample of G_{i-1} with i >= 2 is the state of Glauber dynamics after T
// steps from the greedy colouring, with T the bound of thm:mcmc-colourings
// for the tolerance tol and the largest degree of g; the sample of G_0 is a
// uniform map. If chain is false, the samples are exactly uniform, by
// rejection from uniform maps.
func ProductColourings(g *Graph, q, s int, tol float64, chain bool,
	rng *rand.Rand) float64 {
	est := math.Pow(float64(q), float64(g.N))
	x := make([]int, g.N)
	for i := 1; i <= len(g.Edges); i++ {
		h := g.Prefix(i - 1)
		e := g.Edges[i-1]
		t := 0
		if chain && i >= 2 {
			t = MixingBound(g.N, g.MaxDegree(), q, tol)
		}
		start := Greedy(h, q)
		hit := 0
		for k := 0; k < s; k++ {
			if chain && i >= 2 {
				copy(x, start)
				for j := 0; j < t; j++ {
					GlauberStep(h, q, x, rng)
				}
			} else {
				for {
					for v := range x {
						x[v] = rng.IntN(q)
					}
					if proper(h, x) {
						break
					}
				}
			}
			if x[e[0]] != x[e[1]] {
				hit++
			}
		}
		est *= float64(hit) / float64(s)
	}
	return est
}

// endregion
