package mcmc

import (
	"math/big"
)

// Allowed returns the colours in 0, ..., q-1 that no neighbour of v has under x. This is the set A_v(x).
func Allowed(g *Graph, q int, x []int, v int) []int {
	used := make([]bool, q)
	for _, u := range g.Adj[v] {
		used[x[u]] = true
	}
	var a []int
	for c := 0; c < q; c++ {
		if !used[c] {
			a = append(a, c)
		}
	}
	return a
}

// Proper reports whether x is a proper colouring of g.
func Proper(g *Graph, x []int) bool {
	for v, a := range g.Adj {
		for _, u := range a {
			if x[u] == x[v] {
				return false
			}
		}
	}
	return true
}

// Code returns the number of the colouring x in base q.
func Code(x []int, q int) int {
	k := 0
	for i := len(x) - 1; i >= 0; i-- {
		k = k*q + x[i]
	}
	return k
}

// Decode is the inverse of Code for colourings of n vertices.
func Decode(k, n, q int) []int {
	x := make([]int, n)
	for i := range x {
		x[i] = k % q
		k /= q
	}
	return x
}

// Colourings returns the colourings of g with q colours in the order of Code; with proper set, only the proper ones.
func Colourings(g *Graph, q int, proper bool) [][]int {
	total := 1
	for i := 0; i < g.N; i++ {
		total *= q
	}
	var out [][]int
	for k := 0; k < total; k++ {
		x := Decode(k, g.N, q)
		if !proper || Proper(g, x) {
			out = append(out, x)
		}
	}
	return out
}

// region glauber-colouring

// GlauberColouring returns Glauber dynamics for the uniform law on the given colourings: pick a vertex v
// uniformly, then a colour uniformly from A_v(x). On all colourings this is the chain of Levin, Peres and Wilmer,
// which needs q > Δ so that A_v(x) is never empty. The states must be closed under the moves.
func GlauberColouring(g *Graph, q int, states [][]int) *Chain {
	index := map[int]int{}
	for i, x := range states {
		index[Code(x, q)] = i
	}
	rows := make([]map[int]*big.Rat, len(states))
	for i, x := range states {
		rows[i] = map[int]*big.Rat{}
		for v := 0; v < g.N; v++ {
			a := Allowed(g, q, x, v)
			p := big.NewRat(1, int64(g.N*len(a)))
			for _, c := range a {
				y := append([]int(nil), x...)
				y[v] = c
				j, ok := index[Code(y, q)]
				if !ok {
					panic("states not closed under the moves")
				}
				if rows[i][j] == nil {
					rows[i][j] = new(big.Rat)
				}
				rows[i][j].Add(rows[i][j], p)
			}
		}
	}
	return NewChain(rows)
}

// endregion

// Winding returns the winding number of a proper 3-colouring of the cycle 0, 1, ..., n-1, 0: each step
// x[i+1] - x[i] is 1 or 2 modulo 3, read as +1 or -1, and the winding number is the sum of the steps over 3.
func Winding(x []int) int {
	n, s := len(x), 0
	for i := 0; i < n; i++ {
		d := ((x[(i+1)%n]-x[i])%3 + 3) % 3
		switch d {
		case 1:
			s++
		case 2:
			s--
		default:
			panic("not proper")
		}
	}
	if s%3 != 0 {
		panic("winding")
	}
	return s / 3
}

// IndependentSets returns the independent sets of g as bit masks, in increasing order.
func IndependentSets(g *Graph) []int {
	var out []int
	for m := 0; m < 1<<g.N; m++ {
		ok := true
		for v := 0; v < g.N && ok; v++ {
			if m>>v&1 == 1 {
				for _, u := range g.Adj[v] {
					if m>>u&1 == 1 {
						ok = false
						break
					}
				}
			}
		}
		if ok {
			out = append(out, m)
		}
	}
	return out
}

func popcount(m int) int {
	k := 0
	for ; m > 0; m &= m - 1 {
		k++
	}
	return k
}

// HardcoreLaw returns the law lambda^|I|/Z on the independent sets, and Z.
func HardcoreLaw(sets []int, lambda *big.Rat) ([]*big.Rat, *big.Rat) {
	z := new(big.Rat)
	w := make([]*big.Rat, len(sets))
	for i, m := range sets {
		w[i] = ratPow(lambda, popcount(m))
		z.Add(z, w[i])
	}
	for i := range w {
		w[i].Quo(w[i], z)
	}
	return w, z
}

func ratPow(a *big.Rat, k int) *big.Rat {
	r := big.NewRat(1, 1)
	for i := 0; i < k; i++ {
		r.Mul(r, a)
	}
	return r
}

// GlauberHardcore returns Glauber dynamics for the hardcore model with activity lambda: pick v uniformly; if a
// neighbour of v is occupied, make v empty; else make v occupied with probability lambda/(1 + lambda).
func GlauberHardcore(g *Graph, sets []int, lambda *big.Rat) *Chain {
	index := map[int]int{}
	for i, m := range sets {
		index[m] = i
	}
	one := big.NewRat(1, 1)
	pOcc := new(big.Rat).Quo(lambda, new(big.Rat).Add(one, lambda))
	pEmp := new(big.Rat).Sub(one, pOcc)
	n := big.NewRat(1, int64(g.N))
	rows := make([]map[int]*big.Rat, len(sets))
	add := func(i, m int, p *big.Rat) {
		j := index[m]
		if rows[i][j] == nil {
			rows[i][j] = new(big.Rat)
		}
		rows[i][j].Add(rows[i][j], p)
	}
	for i, m := range sets {
		rows[i] = map[int]*big.Rat{}
		for v := 0; v < g.N; v++ {
			blocked := false
			for _, u := range g.Adj[v] {
				if m>>u&1 == 1 {
					blocked = true
				}
			}
			empty := m &^ (1 << v)
			if blocked {
				add(i, empty, n)
				continue
			}
			add(i, empty, new(big.Rat).Mul(n, pEmp))
			add(i, m|1<<v, new(big.Rat).Mul(n, pOcc))
		}
	}
	return NewChain(rows)
}

// IsingLaw returns the Ising law with e^{2 beta} = r on the spin vectors of g, given as masks (bit 1 for +1):
// pi(sigma) is proportional to r^{-d(sigma)}, where d(sigma) is the number of edges whose ends disagree.
func IsingLaw(g *Graph, r *big.Rat) []*big.Rat {
	n := 1 << g.N
	w := make([]*big.Rat, n)
	z := new(big.Rat)
	inv := new(big.Rat).Inv(r)
	for m := 0; m < n; m++ {
		d := 0
		for v := 0; v < g.N; v++ {
			for _, u := range g.Adj[v] {
				if u > v && (m>>u&1) != (m>>v&1) {
					d++
				}
			}
		}
		w[m] = ratPow(inv, d)
		z.Add(z, w[m])
	}
	for m := range w {
		w[m].Quo(w[m], z)
	}
	return w
}

// IsingPlus returns the heat-bath probability that v becomes +1, r^S/(r^S + 1), where S is the sum of the spins of
// the neighbours of v and r = e^{2 beta}.
func IsingPlus(g *Graph, m, v int, r *big.Rat) *big.Rat {
	s := 0
	for _, u := range g.Adj[v] {
		if m>>u&1 == 1 {
			s++
		} else {
			s--
		}
	}
	var rs *big.Rat
	if s >= 0 {
		rs = ratPow(r, s)
	} else {
		rs = ratPow(new(big.Rat).Inv(r), -s)
	}
	return new(big.Rat).Quo(rs, new(big.Rat).Add(rs, big.NewRat(1, 1)))
}

// GlauberIsing returns the heat bath for the Ising law with e^{2 beta} = r on all 2^n spin vectors.
func GlauberIsing(g *Graph, r *big.Rat) *Chain {
	n := 1 << g.N
	inv := big.NewRat(1, int64(g.N))
	rows := make([]map[int]*big.Rat, n)
	for m := 0; m < n; m++ {
		rows[m] = map[int]*big.Rat{}
		for v := 0; v < g.N; v++ {
			p := IsingPlus(g, m, v, r)
			q := new(big.Rat).Sub(big.NewRat(1, 1), p)
			for _, t := range []struct {
				to int
				p  *big.Rat
			}{{m | 1<<v, p}, {m &^ (1 << v), q}} {
				if rows[m][t.to] == nil {
					rows[m][t.to] = new(big.Rat)
				}
				rows[m][t.to].Add(rows[m][t.to], new(big.Rat).Mul(inv, t.p))
			}
		}
	}
	return NewChain(rows)
}

// region metropolis

// Metropolis returns the Metropolis chain for the weights w on the vertices of g: from x propose each neighbour y
// with probability 1/M, where M is at least the largest degree, and accept with probability min(1, w(y)/w(x)).
// The rest of the mass stays at x.
func Metropolis(g *Graph, m int, w []*big.Rat) *Chain {
	rows := make([]map[int]*big.Rat, g.N)
	one := big.NewRat(1, 1)
	for x := 0; x < g.N; x++ {
		rows[x] = map[int]*big.Rat{}
		stay := new(big.Rat).Set(one)
		for _, y := range g.Adj[x] {
			a := new(big.Rat).Quo(w[y], w[x])
			if a.Cmp(one) > 0 {
				a.Set(one)
			}
			p := a.Mul(a, big.NewRat(1, int64(m)))
			rows[x][y] = p
			stay.Sub(stay, p)
		}
		rows[x][x] = stay
	}
	return NewChain(rows)
}

// endregion
