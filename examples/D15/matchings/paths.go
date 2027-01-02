package matchings

import (
	"math/big"
	"math/bits"
	"sort"
)

// comp is a path or a cycle of a symmetric difference D.
type comp struct {
	cycle bool
	edges uint64
	min   int    // the smallest vertex
	ends  [2]int // the two ends of a path, the smaller first
}

// components splits the edge set d, in which each vertex has degree at
// most 2, into paths and cycles, and orders them by their smallest vertex.
// If pathsFirst holds, all paths come before all cycles.
func (g *Graph) components(d uint64, pathsFirst bool) []comp {
	deg := make([]int, g.N)
	for s := d; s != 0; s &= s - 1 {
		e := g.Edges[bits.TrailingZeros64(s)]
		deg[e[0]]++
		deg[e[1]]++
	}
	var out []comp
	left := d
	for left != 0 {
		var c comp
		c.edges = 1 << uint(bits.TrailingZeros64(left))
		for grown := true; grown; {
			grown = false
			cv := g.Cover(c.edges)
			for s := left &^ c.edges; s != 0; s &= s - 1 {
				i := bits.TrailingZeros64(s)
				if g.Cover(1<<uint(i))&cv != 0 {
					c.edges |= 1 << uint(i)
					grown = true
				}
			}
		}
		left &^= c.edges
		cv := g.Cover(c.edges)
		c.min = bits.TrailingZeros64(cv)
		c.cycle = true
		k := 0
		for v := 0; v < g.N; v++ {
			if cv>>uint(v)&1 == 1 && deg[v] == 1 {
				c.cycle = false
				c.ends[k] = v
				k++
			}
		}
		out = append(out, c)
	}
	sort.Slice(out, func(a, b int) bool {
		if pathsFirst && out[a].cycle != out[b].cycle {
			return !out[a].cycle
		}
		return out[a].min < out[b].min
	})
	return out
}

// walk lists the edges of c in order from the vertex start; for a cycle
// the first edge is first.
func (g *Graph) walk(c comp, start, first int) []int {
	var w []int
	used := uint64(0)
	v := start
	if first >= 0 {
		w = append(w, first)
		used |= 1 << uint(first)
		e := g.Edges[first]
		v = e[0] + e[1] - v
	}
	for {
		next := -1
		for _, p := range g.adj[v] {
			if c.edges>>uint(p[1])&1 == 1 && used>>uint(p[1])&1 == 0 {
				next = p[1]
				break
			}
		}
		if next < 0 {
			return w
		}
		w = append(w, next)
		used |= 1 << uint(next)
		e := g.Edges[next]
		v = e[0] + e[1] - v
	}
}

// orient returns the edges of c in the order in which the canonical path
// unwinds them: a path from its smaller end; a cycle from its smallest
// vertex, starting with the edge of I at that vertex.
func (g *Graph) orient(c comp, i uint64) []int {
	if !c.cycle {
		return g.walk(c, c.ends[0], -1)
	}
	for _, p := range g.adj[c.min] {
		if c.edges>>uint(p[1])&1 == 1 && i>>uint(p[1])&1 == 1 {
			return g.walk(c, c.min, p[1])
		}
	}
	panic("matchings: cycle without an edge of I at its start")
}

// Step is one transition (From, To) of a canonical path, with the
// encoding Eta of the pair (I, F) at this transition and the flag Tau,
// which holds when the transition is a slide on a cycle.
type Step struct {
	From, To, Eta uint64
	Tau           bool
}

// region canonical-path

// CanonicalPath returns the transitions of the canonical path from I to F.
// The components of I xor F are taken in the order of their smallest
// vertices, with all the paths first if pathsFirst holds. Each is unwound
// by a down move if its first edge is in I, then slides, then an up move
// if its last edge is in F and no slide has used it. At each transition
// (M, M') the encoding is I xor F xor (M or M'), without the first edge of
// the cycle when the transition is a slide on a cycle.
func (g *Graph) CanonicalPath(i, f uint64, pathsFirst bool) []Step {
	d := i ^ f
	m := i
	var steps []Step
	emit := func(to uint64, cyc bool, first int) {
		eta := d ^ (m | to)
		tau := cyc && Size(m) == Size(to)
		if tau {
			eta &^= 1 << uint(first)
		}
		steps = append(steps, Step{From: m, To: to, Eta: eta, Tau: tau})
		m = to
	}
	for _, c := range g.components(d, pathsFirst) {
		w := g.orient(c, i)
		j := 0
		if i>>uint(w[0])&1 == 1 {
			emit(m&^(1<<uint(w[0])), c.cycle, w[0])
			j = 1
		}
		for ; j < len(w); j += 2 {
			add := m | 1<<uint(w[j])
			if j+1 < len(w) {
				emit(add&^(1<<uint(w[j+1])), c.cycle, w[0])
			} else {
				emit(add, c.cycle, w[0])
			}
		}
	}
	return steps
}

// endregion

// Decode recovers the pair (I, F) from a transition (from, to) and an
// encoding eta, and reports false if no pair fits.
func (g *Graph) Decode(from, to, eta uint64, pathsFirst bool) (uint64, uint64, bool) {
	u := from | to
	dp := eta ^ u
	common := eta & from
	var key int // an edge of the transition, with its side
	keyInF := true
	if Size(from) == Size(to) {
		added := to &^ from
		removed := from &^ to
		key = bits.TrailingZeros64(added)
		r := bits.TrailingZeros64(removed)
		// Walk from the removed edge away from the added edge.
		ea, er := g.Edges[key], g.Edges[r]
		shared := ea[0]
		if shared != er[0] && shared != er[1] {
			shared = ea[1]
		}
		v := er[0] + er[1] - shared
		used := uint64(1)<<uint(key) | uint64(1)<<uint(r)
		for {
			next := -1
			for _, p := range g.adj[v] {
				if dp>>uint(p[1])&1 == 1 && used>>uint(p[1])&1 == 0 {
					next = p[1]
					break
				}
			}
			if next < 0 {
				break
			}
			used |= 1 << uint(next)
			e := g.Edges[next]
			v = e[0] + e[1] - v
		}
		var cp comp
		for _, c := range g.components(dp, false) {
			if c.edges>>uint(key)&1 == 1 {
				cp = c
			}
		}
		if cp.cycle {
			return 0, 0, false
		}
		if v == cp.ends[0] {
			e := g.Edge(cp.ends[0], cp.ends[1])
			if e < 0 {
				return 0, 0, false
			}
			dp |= 1 << uint(e)
		}
	} else if Size(to) > Size(from) {
		key = bits.TrailingZeros64(to &^ from)
	} else {
		key = bits.TrailingZeros64(from &^ to)
		keyInF = false
	}
	var iset, fset uint64
	before := true
	for _, c := range g.components(dp, pathsFirst) {
		switch {
		case c.edges>>uint(key)&1 == 1:
			before = false
			start := c.ends[0]
			if c.cycle {
				start = c.min
			}
			w := g.walk(c, start, -1)
			pos := -1
			for k, e := range w {
				if e == key {
					pos = k
				}
			}
			for k, e := range w {
				inF := (k%2 == pos%2) == keyInF
				if inF {
					fset |= 1 << uint(e)
				} else {
					iset |= 1 << uint(e)
				}
			}
		case before:
			fset |= c.edges & from
			iset |= c.edges &^ from
		default:
			iset |= c.edges & from
			fset |= c.edges &^ from
		}
	}
	return iset | common, fset | common, true
}

// Load is the congestion data of a set of canonical paths.
type Load struct {
	Rho    *big.Rat // max over transitions of load / Q
	Length int      // the length of the longest path
	Worst  [2]uint64
}

// region congestion

// Congestion routes each pair (I, F) with I a state of c, F in targets and
// I != F along its canonical path, and returns the maximum over the
// transitions t of (1/Q(t)) sum pi(I)pi(F), the sum over the pairs whose
// path uses t, and the length of the longest path.
func (g *Graph) Congestion(c *Chain, targets []uint64, pathsFirst bool) Load {
	load := map[[2]uint64]*big.Rat{}
	var l Load
	for a, i := range c.States {
		for _, f := range targets {
			if f == i {
				continue
			}
			w := new(big.Rat).Mul(c.Pi[a], c.Pi[c.Index[f]])
			st := g.CanonicalPath(i, f, pathsFirst)
			if len(st) > l.Length {
				l.Length = len(st)
			}
			for _, s := range st {
				k := [2]uint64{s.From, s.To}
				if x, ok := load[k]; ok {
					x.Add(x, w)
				} else {
					load[k] = new(big.Rat).Set(w)
				}
			}
		}
	}
	l.Rho = new(big.Rat)
	for k, x := range load {
		r := new(big.Rat).Quo(x, c.Q(c.Index[k[0]], c.Index[k[1]]))
		if r.Cmp(l.Rho) > 0 {
			l.Rho, l.Worst = r, k
		}
	}
	return l
}

// endregion
