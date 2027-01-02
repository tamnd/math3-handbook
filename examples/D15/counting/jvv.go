package counting

import (
	"math"
	"math/big"
	"math/bits"
	"math/rand/v2"
)

// NoisyCounter returns an approximate counter for the matchings of the
// induced subgraphs of g: the exact count times e^(eta (2U - 1)) with U
// uniform on [0, 1), and the exact count 1 for the empty graph, which is a
// leaf of the tree. Its answers are always within the factor e^eta of the
// truth.
func NoisyCounter(c *Counter, eta float64, rng *rand.Rand) func(uint64) float64 {
	return func(s uint64) float64 {
		if s == 0 {
			return 1
		}
		x, _ := new(big.Float).SetInt(c.Count(s)).Float64()
		return x * math.Exp(eta*(2*rng.Float64()-1))
	}
}

// ExactCounter returns the exact counter for the matchings of the induced
// subgraphs of g.
func ExactCounter(c *Counter) func(uint64) float64 {
	return func(s uint64) float64 {
		x, _ := new(big.Float).SetInt(c.Count(s)).Float64()
		return x
	}
}

// JVVWalk runs the walk of alg:cntg-jvv-sampler down the tree of
// self-reducibility of the matchings of g. The children of the induced
// subgraph H are H - v and H - v - u for the lowest vertex v of H and its
// neighbours u. At each node the walk asks est for the counts of the children
// and moves to a child with the chance of its share. It stops at the empty
// graph, a leaf with one matching. It returns the matching, the product p of
// the shares that it used, and false if all shares at some node were 0.
func JVVWalk(c *Counter, est func(uint64) float64, rng *rand.Rand) (Matching, float64, bool) {
	p := 1.0
	var m Matching
	s := c.All()
	for s != 0 {
		v := bits.TrailingZeros64(s)
		rest := s &^ (1 << uint(v))
		kids := []uint64{rest}
		partner := []int{-1}
		for t := c.nb[v] & rest; t != 0; t &= t - 1 {
			u := bits.TrailingZeros64(t)
			kids = append(kids, rest&^(1<<uint(u)))
			partner = append(partner, u)
		}
		w := make([]float64, len(kids))
		tot := 0.0
		for j, k := range kids {
			w[j] = est(k)
			tot += w[j]
		}
		if tot <= 0 {
			return nil, 0, false
		}
		x := rng.Float64() * tot
		j := 0
		for j < len(w)-1 && x >= w[j] {
			x -= w[j]
			j++
		}
		p *= w[j] / tot
		if partner[j] >= 0 {
			m = append(m, [2]int{v, partner[j]})
		}
		s = kids[j]
	}
	return m, p, true
}

// region jvv-sample
// JVVSample runs alg:cntg-jvv-sampler for the matchings of g with the
// approximate counter est, whose answers should be within the factor e^eta of
// the truth, and the depth bound d of the tree. It computes the estimate C of
// the root once and beta = e^(-(2d+1) eta)/C. Then it runs at most r trials.
// A trial runs the walk and accepts the matching with the chance min(1,
// beta/p). The leaf has one matching, so p is the estimated chance of the
// matching. JVVSample returns the first accepted matching, the number of
// trials it used, and false if none is accepted.
func JVVSample(c *Counter, est func(uint64) float64, eta float64, d, r int,
	rng *rand.Rand) (Matching, int, bool) {
	cRoot := est(c.All())
	if cRoot <= 0 {
		return nil, 0, false
	}
	beta := math.Exp(-float64(2*d+1)*eta) / cRoot
	for i := 1; i <= r; i++ {
		m, p, ok := JVVWalk(c, est, rng)
		if ok && rng.Float64() < math.Min(1, beta/p) {
			return m, i, true
		}
	}
	return nil, r, false
}

// endregion
