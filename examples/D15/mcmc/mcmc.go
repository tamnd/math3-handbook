// Package mcmc has the programs of D15 Chapter 9. It builds the exact transition matrices of the Metropolis chain
// and of Glauber dynamics for proper colourings, for the hardcore model and for the Ising model on small graphs,
// with rational entries. It finds the closed classes of a chain, checks stationary laws and detailed balance, and
// computes the distance d(t) and the mixing time in exact rationals. It checks the one-step couplings of path
// coupling by their exact joint laws, and it runs coupling from the past, for monotone chains and for small chains
// given by a random map.
package mcmc

import (
	"math/big"
	"sort"
)

// Graph is a simple graph on the vertices 0, ..., N-1.
type Graph struct {
	N   int
	Adj [][]int
}

// NewGraph returns the graph on n vertices with the given edges.
func NewGraph(n int, edges [][2]int) *Graph {
	g := &Graph{N: n, Adj: make([][]int, n)}
	for _, e := range edges {
		g.Adj[e[0]] = append(g.Adj[e[0]], e[1])
		g.Adj[e[1]] = append(g.Adj[e[1]], e[0])
	}
	return g
}

// Cycle returns the cycle C_n.
func Cycle(n int) *Graph {
	var e [][2]int
	for i := 0; i < n; i++ {
		e = append(e, [2]int{i, (i + 1) % n})
	}
	return NewGraph(n, e)
}

// Path returns the path with n vertices.
func Path(n int) *Graph {
	var e [][2]int
	for i := 0; i+1 < n; i++ {
		e = append(e, [2]int{i, i + 1})
	}
	return NewGraph(n, e)
}

// CompleteBipartite returns K_{a,b}, with the sides 0, ..., a-1 and a, ..., a+b-1.
func CompleteBipartite(a, b int) *Graph {
	var e [][2]int
	for i := 0; i < a; i++ {
		for j := 0; j < b; j++ {
			e = append(e, [2]int{i, a + j})
		}
	}
	return NewGraph(a+b, e)
}

// Star returns K_{1,n}, with the centre 0.
func Star(n int) *Graph {
	var e [][2]int
	for i := 1; i <= n; i++ {
		e = append(e, [2]int{0, i})
	}
	return NewGraph(n+1, e)
}

// MaxDegree returns the largest degree of g.
func (g *Graph) MaxDegree() int {
	d := 0
	for _, a := range g.Adj {
		if len(a) > d {
			d = len(a)
		}
	}
	return d
}

// Adjacent reports whether u and v are neighbours.
func (g *Graph) Adjacent(u, v int) bool {
	for _, w := range g.Adj[u] {
		if w == v {
			return true
		}
	}
	return false
}

// Entry is an entry Num/Den of a row of a chain, where Den is the common denominator of the chain.
type Entry struct {
	To  int
	Num *big.Int
}

// Chain is a Markov chain on the states 0, ..., N-1 with P(i, j) = Num/Den for the entries of row i.
type Chain struct {
	N    int
	Den  *big.Int
	Rows [][]Entry
}

// NewChain builds a chain from rows of rational entries. Entries to the same state are added.
func NewChain(rows []map[int]*big.Rat) *Chain {
	den := big.NewInt(1)
	for _, r := range rows {
		for _, p := range r {
			d := p.Denom()
			g := new(big.Int).GCD(nil, nil, den, d)
			den.Mul(den, new(big.Int).Quo(d, g))
		}
	}
	c := &Chain{N: len(rows), Den: den, Rows: make([][]Entry, len(rows))}
	for i, r := range rows {
		keys := make([]int, 0, len(r))
		for j := range r {
			keys = append(keys, j)
		}
		sort.Ints(keys)
		for _, j := range keys {
			p := r[j]
			if p.Sign() == 0 {
				continue
			}
			num := new(big.Int).Mul(p.Num(), new(big.Int).Quo(den, p.Denom()))
			c.Rows[i] = append(c.Rows[i], Entry{j, num})
		}
	}
	return c
}

// P returns the entry P(i, j).
func (c *Chain) P(i, j int) *big.Rat {
	for _, e := range c.Rows[i] {
		if e.To == j {
			return new(big.Rat).SetFrac(e.Num, c.Den)
		}
	}
	return new(big.Rat)
}

// Stochastic reports whether each row has nonnegative entries with sum 1.
func (c *Chain) Stochastic() bool {
	for _, r := range c.Rows {
		s := new(big.Int)
		for _, e := range r {
			if e.Num.Sign() < 0 {
				return false
			}
			s.Add(s, e.Num)
		}
		if s.Cmp(c.Den) != 0 {
			return false
		}
	}
	return true
}

// Stationary reports whether pi P = pi.
func (c *Chain) Stationary(pi []*big.Rat) bool {
	out := make([]*big.Rat, c.N)
	for j := range out {
		out[j] = new(big.Rat)
	}
	for i, r := range c.Rows {
		for _, e := range r {
			t := new(big.Rat).SetFrac(e.Num, c.Den)
			out[e.To].Add(out[e.To], t.Mul(t, pi[i]))
		}
	}
	for j := range out {
		if out[j].Cmp(pi[j]) != 0 {
			return false
		}
	}
	return true
}

// DetailedBalance reports whether pi(i) P(i, j) = pi(j) P(j, i) for all i and j.
func (c *Chain) DetailedBalance(pi []*big.Rat) bool {
	for i, r := range c.Rows {
		for _, e := range r {
			a := new(big.Rat).Mul(pi[i], new(big.Rat).SetFrac(e.Num, c.Den))
			b := new(big.Rat).Mul(pi[e.To], c.P(e.To, i))
			if a.Cmp(b) != 0 {
				return false
			}
		}
	}
	return true
}

// Lazy reports whether some state has P(i, i) > 0, which with irreducibility gives aperiodicity.
func (c *Chain) Lazy() bool {
	for i := range c.Rows {
		if c.P(i, i).Sign() > 0 {
			return true
		}
	}
	return false
}

// ClosedClasses returns the closed communicating classes of the chain, each sorted, in the order of their
// smallest states. It uses the reachability sets, which is fine for the small chains of the chapter.
func (c *Chain) ClosedClasses() [][]int {
	reach := make([][]bool, c.N)
	for i := 0; i < c.N; i++ {
		seen := make([]bool, c.N)
		stack := []int{i}
		seen[i] = true
		for len(stack) > 0 {
			x := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for _, e := range c.Rows[x] {
				if !seen[e.To] {
					seen[e.To] = true
					stack = append(stack, e.To)
				}
			}
		}
		reach[i] = seen
	}
	done := make([]bool, c.N)
	var out [][]int
	for i := 0; i < c.N; i++ {
		if done[i] {
			continue
		}
		closed := true
		var cls []int
		for j := 0; j < c.N; j++ {
			if reach[i][j] {
				if !reach[j][i] {
					closed = false
				} else {
					cls = append(cls, j)
				}
			}
		}
		for _, j := range cls {
			done[j] = true
		}
		if closed {
			out = append(out, cls)
		}
	}
	return out
}

// Irreducible reports whether every state reaches every state: the state 0 reaches all states, and all states
// reach the state 0.
func (c *Chain) Irreducible() bool {
	back := make([][]int, c.N)
	fwd := make([][]int, c.N)
	for i, r := range c.Rows {
		for _, e := range r {
			fwd[i] = append(fwd[i], e.To)
			back[e.To] = append(back[e.To], i)
		}
	}
	for _, adj := range [][][]int{fwd, back} {
		seen := make([]bool, c.N)
		seen[0] = true
		stack, k := []int{0}, 1
		for len(stack) > 0 {
			x := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for _, y := range adj[x] {
				if !seen[y] {
					seen[y] = true
					k++
					stack = append(stack, y)
				}
			}
		}
		if k != c.N {
			return false
		}
	}
	return true
}

// Law returns the law P^t(start, .) in exact rationals.
func (c *Chain) Law(start, t int) []*big.Rat {
	w := make([]*big.Rat, c.N)
	for j := range w {
		w[j] = new(big.Rat)
	}
	w[start].SetInt64(1)
	for s := 0; s < t; s++ {
		nw := make([]*big.Rat, c.N)
		for j := range nw {
			nw[j] = new(big.Rat)
		}
		for i, r := range c.Rows {
			if w[i].Sign() == 0 {
				continue
			}
			for _, e := range r {
				p := new(big.Rat).SetFrac(e.Num, c.Den)
				nw[e.To].Add(nw[e.To], p.Mul(p, w[i]))
			}
		}
		w = nw
	}
	return w
}

// region distance

// Distances returns d_TV(P^t(start, .), pi) for t = 0, ..., tmax, in exact rationals. The law at time t is kept
// as integers over the denominator Den^t.
func (c *Chain) Distances(start int, pi []*big.Rat, tmax int) []*big.Rat {
	w := make([]*big.Int, c.N)
	for j := range w {
		w[j] = new(big.Int)
	}
	w[start].SetInt64(1)
	scale := big.NewInt(1)
	out := make([]*big.Rat, 0, tmax+1)
	tmp := new(big.Int)
	for t := 0; ; t++ {
		s := new(big.Rat)
		den := new(big.Rat).SetInt(scale)
		for j := 0; j < c.N; j++ {
			d := new(big.Rat).SetInt(w[j])
			d.Quo(d, den)
			d.Sub(d, pi[j])
			s.Add(s, d.Abs(d))
		}
		out = append(out, s.Mul(s, big.NewRat(1, 2)))
		if t == tmax {
			return out
		}
		nw := make([]*big.Int, c.N)
		for j := range nw {
			nw[j] = new(big.Int)
		}
		for i, r := range c.Rows {
			if w[i].Sign() == 0 {
				continue
			}
			for _, e := range r {
				nw[e.To].Add(nw[e.To], tmp.Mul(w[i], e.Num))
			}
		}
		w = nw
		scale.Mul(scale, c.Den)
	}
}

// MixingTime returns the least t <= tmax with max over the starts of d_TV(P^t(x, .), pi) <= eps, and the largest
// distance at that t and at t - 1. It returns -1 if there is no such t. The distance does not grow with t, so the
// first t with all distances at most eps is the mixing time when the starts cover all states up to symmetry.
func (c *Chain) MixingTime(starts []int, pi []*big.Rat, eps *big.Rat, tmax int) (int, *big.Rat, *big.Rat) {
	worst := make([]*big.Rat, tmax+1)
	for t := range worst {
		worst[t] = new(big.Rat)
	}
	for _, x := range starts {
		d := c.Distances(x, pi, tmax)
		for t, v := range d {
			if v.Cmp(worst[t]) > 0 {
				worst[t] = v
			}
		}
	}
	for t, v := range worst {
		if v.Cmp(eps) <= 0 {
			prev := new(big.Rat).SetInt64(1)
			if t > 0 {
				prev = worst[t-1]
			}
			return t, v, prev
		}
	}
	return -1, nil, nil
}

// endregion

// Uniform returns the uniform law on n states.
func Uniform(n int) []*big.Rat {
	pi := make([]*big.Rat, n)
	for i := range pi {
		pi[i] = big.NewRat(1, int64(n))
	}
	return pi
}
