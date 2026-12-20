package spectral

import (
	"math"
	"sort"
)

// Volume returns vol S, the sum of the degrees of the vertices in S.
func (g *Graph) Volume(S []bool) float64 {
	v := 0.0
	for i, in := range S {
		if in {
			for _, w := range g.Wt[i] {
				v += w
			}
		}
	}
	return v
}

// Cut returns w(S, S-bar), the total weight of the edges with one end in S and one end outside.
func (g *Graph) Cut(S []bool) float64 {
	c := 0.0
	for i := range g.Nbr {
		if !S[i] {
			continue
		}
		for t, j := range g.Nbr[i] {
			if !S[j] {
				c += g.Wt[i][t]
			}
		}
	}
	return c
}

func size(S []bool) int {
	m := 0
	for _, in := range S {
		if in {
			m++
		}
	}
	return m
}

// Conductance returns phi(S) = w(S, S-bar) / min(vol S, vol S-bar).
func (g *Graph) Conductance(S []bool) float64 {
	a := g.Volume(S)
	total := 0.0
	for _, d := range g.Degrees() {
		total += d
	}
	return g.Cut(S) / math.Min(a, total-a)
}

// RatioCut returns w(S, S-bar)/|S| + w(S, S-bar)/|S-bar|.
func (g *Graph) RatioCut(S []bool) float64 {
	c, m := g.Cut(S), float64(size(S))
	return c/m + c/(float64(g.N)-m)
}

// NCut returns w(S, S-bar)/vol S + w(S, S-bar)/vol S-bar.
func (g *Graph) NCut(S []bool) float64 {
	c, a := g.Cut(S), g.Volume(S)
	total := 0.0
	for _, d := range g.Degrees() {
		total += d
	}
	return c/a + c/(total-a)
}

// MinConductance returns the conductance phi(G) of the graph, the least phi(S) over the nonempty proper sets S,
// and a set that attains it, by trying all 2^(n-1) - 1 sets that leave out vertex n-1. It suits n up to about 20.
func (g *Graph) MinConductance() (float64, []bool) {
	best, arg := math.Inf(1), []bool(nil)
	for mask := 1; mask < 1<<(g.N-1); mask++ {
		S := make([]bool, g.N)
		for i := range S {
			S[i] = mask>>i&1 == 1
		}
		if phi := g.Conductance(S); phi < best {
			best, arg = phi, S
		}
	}
	return best, arg
}

// Sweep sorts the vertices by y_i = f_i / sqrt(d_i) and returns the order, the conductance phi[j] of the set of
// the first j+1 vertices in that order for j = 0, ..., n-2, and the j of least conductance. Each step moves one
// vertex v into S and updates the cut by d_v - 2 w(v, S), so the whole sweep costs one sort and one pass over
// the edges.
func (g *Graph) Sweep(f []float64) (order []int, phi []float64, best int) {
	d := g.Degrees()
	order = make([]int, g.N)
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(a, b int) bool {
		return f[order[a]]/math.Sqrt(d[order[a]]) < f[order[b]]/math.Sqrt(d[order[b]])
	})
	total := 0.0
	for _, x := range d {
		total += x
	}
	// region spc-sweep
	in := make([]bool, g.N)
	cut, vol := 0.0, 0.0
	phi = make([]float64, g.N-1)
	for j, v := range order[:g.N-1] {
		inside := 0.0
		for t, u := range g.Nbr[v] {
			if in[u] {
				inside += g.Wt[v][t]
			}
		}
		in[v] = true
		cut += d[v] - 2*inside
		vol += d[v]
		phi[j] = cut / math.Min(vol, total-vol)
		if phi[j] < phi[best] {
			best = j
		}
	}
	// endregion
	return order, phi, best
}
