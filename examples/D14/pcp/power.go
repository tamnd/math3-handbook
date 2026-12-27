package pcp

import "slices"

// step is one edge of a walk, read in the direction from -> to.
type step struct {
	from, to int
	ok       func(a, b int) bool
}

// steps lists for each vertex the steps that start there. A loop gives one step.
func (g Graph) steps() [][]step {
	out := make([][]step, g.N)
	for _, e := range g.Edges {
		out[e.U] = append(out[e.U], step{e.U, e.V, e.OK})
		if e.U != e.V {
			out[e.V] = append(out[e.V], step{e.V, e.U, func(a, b int) bool { return e.OK(b, a) }})
		}
	}
	return out
}

// balls lists for each vertex the vertices within the distance t, in increasing order.
func (g Graph) balls(t int) [][]int {
	from := g.steps()
	out := make([][]int, g.N)
	for v := range out {
		ball := []int{v}
		for range t {
			for _, u := range slices.Clone(ball) {
				for _, s := range from[u] {
					if !slices.Contains(ball, s.to) {
						ball = append(ball, s.to)
					}
				}
			}
		}
		slices.Sort(ball)
		out[v] = ball
	}
	return out
}

// Opinion is the letter for the vertex with the number i in a ball that is written in the letter a of
// the power: the digit i of a in base k.
func Opinion(a, i, k int) int {
	for range i {
		a /= k
	}
	return a % k
}

// region power

// Power returns the graph G^t. It has one edge for each walk with t steps, from its first vertex to its
// last one. A letter of G^t is a list of letters of G, one for each vertex of the ball with radius t.
func (g Graph) Power(t int) Graph {
	from, ball := g.steps(), g.balls(t)
	p := Graph{N: g.N, K: 1}
	for range slices.MaxFunc(ball, func(b, c []int) int { return len(b) - len(c) }) {
		p.K *= g.K
	}
	says := func(v, a, u int) int { return Opinion(a, slices.Index(ball[v], u), g.K) }
	var extend func(walk []step)
	extend = func(walk []step) {
		first, last := walk[0].from, walk[len(walk)-1].to
		if len(walk) == t {
			walk = slices.Clone(walk)
			p.Edges = append(p.Edges, Edge{first, last, func(a, b int) bool {
				for _, s := range walk {
					if !s.ok(says(first, a, s.from), says(last, b, s.to)) {
						return false
					}
				}
				return true
			}})
			return
		}
		for _, s := range from[last] {
			extend(append(walk, s))
		}
	}
	for v := range g.N {
		for _, s := range from[v] {
			extend([]step{s})
		}
	}
	return p
}

// endregion power
