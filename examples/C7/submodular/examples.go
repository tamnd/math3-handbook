package submodular

import (
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C7/flows"
)

// Plan has projects with gains, and machines with costs. Needs[p] has the machines of the project p.
type Plan struct {
	Gain, Cost []int
	Needs      [][]int
}

// Workshop is the plan of Section 9.1.
func Workshop() Plan {
	return Plan{Gain: []int{8, 5, 4}, Cost: []int{6, 4, 5}, Needs: [][]int{{0, 1}, {0}, {1, 2}}}
}

// Machines is the cost of the machines of a set of projects.
func (p Plan) Machines() Function {
	return Function{len(p.Gain), func(in []bool) (cost int) {
		bought := make([]bool, len(p.Cost))
		for project, yes := range in {
			if !yes {
				continue
			}
			for _, m := range p.Needs[project] {
				if !bought[m] {
					bought[m], cost = true, cost+p.Cost[m]
				}
			}
		}
		return cost
	}}
}

// Loss is the cost of the machines minus the gains.
func (p Plan) Loss() Function {
	gain := make([]int, len(p.Gain))
	for e, g := range p.Gain {
		gain[e] = -g
	}
	return Plus(p.Machines(), gain)
}

// Network is the network of Section 9.1: s is 0, then the projects, then the machines, then t.
func (p Plan) Network() flows.Network {
	n := len(p.Gain)
	d := flows.Network{N: n + len(p.Cost) + 2}
	t := d.N - 1
	for i, g := range p.Gain {
		d.Arcs = append(d.Arcs, flows.Arc{From: 0, To: 1 + i, Cap: g})
		for _, m := range p.Needs[i] {
			d.Arcs = append(d.Arcs, flows.Arc{From: 1 + i, To: 1 + n + m, Cap: flows.Infinite})
		}
	}
	for m, c := range p.Cost {
		d.Arcs = append(d.Arcs, flows.Arc{From: 1 + n + m, To: t, Cap: c})
	}
	return d
}

// Plus is the function f(S) + m(S).
func Plus(f Function, m []int) Function {
	return Function{f.N, func(in []bool) int { return f.Value(in) + sum(m, in) }}
}

// Cut is the value of the cut of a set of vertices.
func Cut(n int, edges []Edge) Function {
	return Function{n, func(in []bool) int { return flows.CutValue(edges, in) }}
}

// Size is the function g(|S|), with g(0), ..., g(n) in the list.
func Size(g ...int) Function {
	return Function{len(g) - 1, func(in []bool) int { return g[len(flows.Members(in))] }}
}

// Cover is the number of blocks that a set of places covers. Reach[p] has the blocks of the place p.
func Cover(reach [][]int) Function {
	return Function{len(reach), func(in []bool) int {
		covered := map[int]bool{}
		for p, yes := range in {
			if yes {
				for _, b := range reach[p] {
					covered[b] = true
				}
			}
		}
		return len(covered)
	}}
}

// Places has the ten possible places of Section 9.9, as column and row of a block in a town of ten by ten blocks.
var Places = [][2]int{{0, 4}, {1, 4}, {4, 0}, {4, 4}, {4, 7}, {5, 0}, {6, 2}, {7, 9}, {8, 5}, {9, 3}}

// Town returns the blocks of the places: a place covers the square of five by five blocks around it.
func Town() [][]int {
	reach := make([][]int, len(Places))
	for p, at := range Places {
		for b := range 100 {
			if dx, dy := b%10-at[0], b/10-at[1]; max(dx, -dx, dy, -dy) <= 2 {
				reach[p] = append(reach[p], b)
			}
		}
	}
	return reach
}

// ByFlow finds the smallest value of the cut of S plus m(S) with one flow.
func ByFlow(n int, edges []Edge, m []int) (value int, set []bool) {
	d := flows.Network{N: n + 2}
	d.Arcs = append(d.Arcs, flows.TwoWays(n, edges).Arcs...)
	s, t := n, n+1
	for v, mv := range m {
		if mv < 0 {
			d.Arcs = append(d.Arcs, flows.Arc{From: s, To: v, Cap: -mv})
		} else {
			d.Arcs = append(d.Arcs, flows.Arc{From: v, To: t, Cap: mv})
		}
	}
	r, _, _ := flows.Dinitz(d, s, t)
	set = r.Reach(s)[:n]
	return flows.CutValue(edges, set) + sum(m, set), set
}

// RandomModular returns n random integers from -top to top.
func RandomModular(n, top int, rng *rand.Rand) []int {
	m := make([]int, n)
	for v := range m {
		m[v] = rng.IntN(2*top+1) - top
	}
	return m
}
