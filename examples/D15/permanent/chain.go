package permanent

import "math/rand/v2"

// Chain is the chain with hole weights on the perfect and near-perfect
// matchings of K_{n,n}. Row[u] is the column matched to the row u, or
// -1, and Col[v] is the row matched to the column v, or -1. A perfect
// matching has HU = HV = -1, and a near-perfect matching has the row
// hole HU and the column hole HV. Lam holds the activities lambda(u, v)
// and W the hole weights w(u, v), all positive.
type Chain struct {
	N      int
	Lam, W [][]float64
	Row    []int
	Col    []int
	HU, HV int
}

// NewChain returns the chain at the matching u -> u.
func NewChain(lam, w [][]float64) *Chain {
	n := len(lam)
	c := &Chain{N: n, Lam: lam, W: w, HU: -1, HV: -1}
	c.Row = make([]int, n)
	c.Col = make([]int, n)
	for u := 0; u < n; u++ {
		c.Row[u], c.Col[u] = u, u
	}
	return c
}

// The kinds of proposal of def:jsv-chain.
const (
	none  = iota
	down  // (i): delete the edge uv of a perfect matching
	up    // (ii): add the edge between the two holes
	slide // (iii): the row hole u takes v from its row y
	twist // (iv): the column hole v takes u from its column z
)

// region step
// propose returns the kind of the proposal for the pair (u, v), the
// vertex y or z that loses its edge, and the ratio Lambda(M')/Lambda(M).
func (c *Chain) propose(u, v int) (kind, x int, r float64) {
	hu, hv := c.HU, c.HV
	switch {
	case hu < 0:
		if c.Row[u] == v {
			return down, -1, c.W[u][v] / c.Lam[u][v]
		}
	case u == hu && v == hv:
		return up, -1, c.Lam[u][v] / c.W[u][v]
	case u == hu:
		y := c.Col[v]
		r = c.Lam[u][v] / c.Lam[y][v] * c.W[y][hv] / c.W[hu][hv]
		return slide, y, r
	case v == hv:
		z := c.Row[u]
		r = c.Lam[u][v] / c.Lam[u][z] * c.W[hu][z] / c.W[hu][hv]
		return twist, z, r
	}
	return none, -1, 1
}

// Step makes one move: stay with probability 1/2, else choose (u, v)
// uniformly among the n^2 pairs and accept the proposal with the
// probability min{1, Lambda(M')/Lambda(M)}.
func (c *Chain) Step(rng *rand.Rand) {
	if rng.IntN(2) == 0 {
		return
	}
	u, v := rng.IntN(c.N), rng.IntN(c.N)
	kind, x, r := c.propose(u, v)
	if kind != none && (r >= 1 || rng.Float64() < r) {
		c.apply(kind, u, v, x)
	}
}

// endregion

func (c *Chain) apply(kind, u, v, x int) {
	switch kind {
	case down:
		c.Row[u], c.Col[v] = -1, -1
		c.HU, c.HV = u, v
	case up:
		c.Row[u], c.Col[v] = v, u
		c.HU, c.HV = -1, -1
	case slide:
		c.Row[x] = -1
		c.Row[u], c.Col[v] = v, u
		c.HU = x
	case twist:
		c.Col[x] = -1
		c.Row[u], c.Col[v] = v, u
		c.HV = x
	}
}

// Class returns 0 for a perfect matching and 1 + n HU + HV else.
func (c *Chain) Class() int {
	if c.HU < 0 {
		return 0
	}
	return 1 + c.N*c.HU + c.HV
}

// Weight returns Lambda of the current state.
func (c *Chain) Weight() float64 {
	x := 1.0
	for u, v := range c.Row {
		if v >= 0 {
			x *= c.Lam[u][v]
		}
	}
	if c.HU >= 0 {
		x *= c.W[c.HU][c.HV]
	}
	return x
}

// set puts the chain at the state s, a row array with -1 at the hole.
func (c *Chain) set(s []int) {
	c.HU, c.HV = -1, -1
	for v := range c.Col {
		c.Col[v] = -1
	}
	for u, v := range s {
		c.Row[u] = v
		if v >= 0 {
			c.Col[v] = u
		} else {
			c.HU = u
		}
	}
	for v := range c.Col {
		if c.Col[v] < 0 {
			c.HV = v
		}
	}
}
