package matchings

import (
	"math/big"
	"math/bits"
)

// RouteCongestion routes each ordered pair of distinct states of c along
// route(x, y), the list of states from x to y, and returns the maximum
// over the transitions t of (1/Q(t)) sum pi(x)pi(y), the sum over the
// pairs whose route uses t, with the length of the longest route.
func RouteCongestion(c *Chain, route func(x, y uint64) []uint64) Load {
	load := map[[2]uint64]*big.Rat{}
	var l Load
	for a, x := range c.States {
		for b, y := range c.States {
			if a == b {
				continue
			}
			w := new(big.Rat).Mul(c.Pi[a], c.Pi[b])
			r := route(x, y)
			if len(r)-1 > l.Length {
				l.Length = len(r) - 1
			}
			for k := 0; k+1 < len(r); k++ {
				t := [2]uint64{r[k], r[k+1]}
				if v, ok := load[t]; ok {
					v.Add(v, w)
				} else {
					load[t] = new(big.Rat).Set(w)
				}
			}
		}
	}
	l.Rho = new(big.Rat)
	for t, v := range load {
		q := c.Q(c.Index[t[0]], c.Index[t[1]])
		if q.Sign() == 0 {
			panic("matchings: a route uses a step that is not a transition")
		}
		r := new(big.Rat).Quo(v, q)
		if r.Cmp(l.Rho) > 0 {
			l.Rho, l.Worst = r, t
		}
	}
	return l
}

// CubeChain returns the lazy walk on {0,1}^d: stay with probability 1/2,
// else flip a uniform coordinate.
func CubeChain(d int) *Chain {
	var st []uint64
	for x := 0; x < 1<<uint(d); x++ {
		st = append(st, uint64(x))
	}
	c := newChain(st)
	for i := range st {
		c.Pi = append(c.Pi, big.NewRat(1, int64(len(st))))
		for b := 0; b < d; b++ {
			c.add(i, i^(1<<uint(b)), big.NewRat(1, int64(2*d)))
		}
	}
	c.fillDiagonal()
	return c
}

// region cube-route

// CubeRoute returns the route from x to y on {0,1}^d that fixes the bits
// from left to right; bit d-1 is the leftmost bit.
func CubeRoute(d int) func(x, y uint64) []uint64 {
	return func(x, y uint64) []uint64 {
		r := []uint64{x}
		for b := d - 1; b >= 0; b-- {
			if (x^y)>>uint(b)&1 == 1 {
				x ^= 1 << uint(b)
				r = append(r, x)
			}
		}
		return r
	}
}

// endregion

// CubeLoads returns the number of ordered pairs whose route uses each
// directed edge of {0,1}^d.
func CubeLoads(d int) map[[2]uint64]int {
	loads := map[[2]uint64]int{}
	route := CubeRoute(d)
	for x := uint64(0); x < 1<<uint(d); x++ {
		for y := uint64(0); y < 1<<uint(d); y++ {
			r := route(x, y)
			for k := 0; k+1 < len(r); k++ {
				loads[[2]uint64{r[k], r[k+1]}]++
			}
		}
	}
	return loads
}

// CycleChain returns the lazy walk on the cycle with n >= 3 states: stay
// with probability 1/2, else move to a uniform neighbour.
func CycleChain(n int) *Chain {
	var st []uint64
	for x := 0; x < n; x++ {
		st = append(st, uint64(x))
	}
	c := newChain(st)
	for i := 0; i < n; i++ {
		c.Pi = append(c.Pi, big.NewRat(1, int64(n)))
		c.add(i, (i+1)%n, big.NewRat(1, 4))
		c.add(i, (i+n-1)%n, big.NewRat(1, 4))
	}
	c.fillDiagonal()
	return c
}

// CycleRoute returns the shortest route on the cycle with n states, in the
// direction of increasing numbers when both directions are as short.
func CycleRoute(n int) func(x, y uint64) []uint64 {
	return func(x, y uint64) []uint64 {
		up := (int(y) - int(x) + n) % n
		step := 1
		if up > n-up {
			step = n - 1
		}
		r := []uint64{x}
		for v := int(x); v != int(y); {
			v = (v + step) % n
			r = append(r, uint64(v))
		}
		return r
	}
}

// SpanningTrees returns the spanning trees of a connected graph g, as sets
// of N-1 edges without a cycle.
func SpanningTrees(g *Graph) []uint64 {
	var out []uint64
	m := g.M()
	for s := uint64(0); s < 1<<uint(m); s++ {
		if bits.OnesCount64(s) == g.N-1 && g.acyclic(s) {
			out = append(out, s)
		}
	}
	return out
}

func (g *Graph) acyclic(s uint64) bool {
	parent := make([]int, g.N)
	for i := range parent {
		parent[i] = i
	}
	var find func(int) int
	find = func(v int) int {
		for parent[v] != v {
			v = parent[v]
		}
		return v
	}
	for ; s != 0; s &= s - 1 {
		e := g.Edges[bits.TrailingZeros64(s)]
		a, b := find(e[0]), find(e[1])
		if a == b {
			return false
		}
		parent[a] = b
	}
	return true
}

// TreeChain returns the lazy exchange walk on the spanning trees of g:
// stay with probability 1/2, else pick an edge e of g and an edge f of the
// tree T uniformly, and move to T + e - f if that is a spanning tree
// other than T. Each move has probability 1/(2m(N-1)).
func TreeChain(g *Graph) *Chain {
	c := newChain(SpanningTrees(g))
	p := big.NewRat(1, int64(2*g.M()*(g.N-1)))
	for i, t := range c.States {
		c.Pi = append(c.Pi, big.NewRat(1, int64(len(c.States))))
		for j, u := range c.States {
			if bits.OnesCount64(t^u) == 2 {
				c.add(i, j, p)
			}
		}
	}
	c.fillDiagonal()
	return c
}

// TreeRoute returns the route from T to U that adds the edges of U - T in
// increasing order; each added edge e closes a cycle, and the route
// removes the lowest edge of that cycle that is not in U.
func (g *Graph) TreeRoute(t, u uint64) []uint64 {
	r := []uint64{t}
	for add := u &^ t; add != 0; add &= add - 1 {
		e := bits.TrailingZeros64(add)
		cur := t | 1<<uint(e)
		found := false
		for f := cur &^ u; f != 0 && !found; f &= f - 1 {
			j := bits.TrailingZeros64(f)
			if g.acyclic(cur &^ (1 << uint(j))) {
				t = cur &^ (1 << uint(j))
				found = true
			}
		}
		if !found {
			panic("matchings: no edge to remove")
		}
		r = append(r, t)
	}
	return r
}

// JohnsonBases returns the r-subsets of {0, ..., n-1}, the bases of the
// uniform matroid of rank r on n elements.
func JohnsonBases(n, r int) []uint64 {
	var out []uint64
	for s := uint64(0); s < 1<<uint(n); s++ {
		if bits.OnesCount64(s) == r {
			out = append(out, s)
		}
	}
	return out
}

// MinExpansion returns the minimum of e(S, S^c)/|S| over the nonempty sets
// S of at most half of the bases, where two bases are joined when they
// differ in two elements. It tries all sets, so it needs at most 24 bases.
func MinExpansion(bases []uint64) *big.Rat {
	n := len(bases)
	if n > 24 {
		panic("matchings: too many bases")
	}
	adj := make([]uint32, n)
	for i := range bases {
		for j := range bases {
			if bits.OnesCount64(bases[i]^bases[j]) == 2 {
				adj[i] |= 1 << uint(j)
			}
		}
	}
	best := big.NewRat(int64(n), 1)
	for s := uint32(1); s < 1<<uint(n); s++ {
		k := bits.OnesCount32(s)
		if 2*k > n {
			continue
		}
		cut := 0
		for i := 0; i < n; i++ {
			if s>>uint(i)&1 == 1 {
				cut += bits.OnesCount32(adj[i] &^ s)
			}
		}
		if r := big.NewRat(int64(cut), int64(k)); r.Cmp(best) < 0 {
			best = r
		}
	}
	return best
}
