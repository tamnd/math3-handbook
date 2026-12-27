package approx

import (
	"errors"
	"math/big"
	"sort"
)

// ErrApart says that an active component has no edge that leaves it, so that some pair cannot be joined.
var ErrApart = errors.New("approx: no solution, a pair is not connected in the graph")

// Moat is a set of vertices with its dual value, which is not negative.
type Moat struct {
	Set  []int
	Time *big.Rat
}

// Event is the time at which an edge was bought.
type Event struct {
	Time *big.Rat
	Edge int
}

// Growth is the result of the primal-dual method. The edges of Kept are those of Bought that the last step keeps.
type Growth struct {
	Events       []Event
	Bought, Kept []int
	Moats        []Moat
	Dual         *big.Rat // the sum of the dual values
}

// Grow is the primal-dual method for cuts, with costs that are not negative. The function active tells which components
// grow. In a tie Grow buys the edge that is first in the list.
func Grow(g Graph, active func(set []int) bool) (Growth, error) {
	r := Growth{Dual: new(big.Rat)}
	comp, moat := make([]int, g.N), make([]int, g.N) // the component of a vertex, and the moat of a component
	members := make([][]int, g.N)
	for v := range g.N {
		comp[v], moat[v], members[v] = v, v, []int{v}
		r.Moats = append(r.Moats, Moat{[]int{v}, new(big.Rat)})
	}
	open := make([]*big.Rat, len(g.Edges)) // what is still to be paid for each edge
	for i, e := range g.Edges {
		open[i] = rat(e.Cost)
	}
	now := new(big.Rat)
	for {
		on, count := make([]int, g.N), 0
		for c, set := range members {
			if len(set) > 0 && active(set) {
				on[c], count = 1, count+1
			}
		}
		if count == 0 {
			return r, nil
		}
		// region wait
		next, wait := -1, new(big.Rat) // the first edge that will be paid, and the time until then
		for i, e := range g.Edges {
			u, v := comp[e.U], comp[e.V]
			if speed := on[u] + on[v]; u != v && speed > 0 {
				if t := new(big.Rat).Quo(open[i], rat(speed)); next < 0 || t.Cmp(wait) < 0 {
					next, wait = i, t
				}
			}
		}
		if next < 0 {
			return r, ErrApart
		}
		for i, e := range g.Edges {
			if u, v := comp[e.U], comp[e.V]; u != v {
				open[i].Sub(open[i], new(big.Rat).Mul(wait, rat(on[u]+on[v])))
			}
		}
		// endregion wait
		for c := range members {
			if on[c] == 1 {
				r.Moats[moat[c]].Time.Add(r.Moats[moat[c]].Time, wait)
				r.Dual.Add(r.Dual, wait)
			}
		}
		now = new(big.Rat).Add(now, wait)
		r.Events, r.Bought = append(r.Events, Event{now, next}), append(r.Bought, next)
		u, v := comp[g.Edges[next].U], comp[g.Edges[next].V] // the two components become one
		members[u], members[v] = append(members[u], members[v]...), nil
		sort.Ints(members[u])
		for _, w := range members[u] {
			comp[w] = u
		}
		moat[u] = len(r.Moats)
		r.Moats = append(r.Moats, Moat{append([]int(nil), members[u]...), new(big.Rat)})
	}
}

// SteinerForest joins the two vertices of each pair. Its cost is at most 2 − 2/k times the dual value, if the pairs
// have k ends.
func SteinerForest(g Graph, pairs [][2]int) (Growth, error) {
	r, err := Grow(g, func(set []int) bool {
		in := map[int]bool{}
		for _, v := range set {
			in[v] = true
		}
		for _, p := range pairs {
			if in[p[0]] != in[p[1]] {
				return true
			}
		}
		return false
	})
	if err == nil {
		r.Kept = keep(g, r.Bought, pairs)
	}
	return r, err
}

// ShortestPath lets only the component of s grow, until it contains t. This is the algorithm of Dijkstra.
func ShortestPath(g Graph, s, t int) (Growth, error) {
	r, err := Grow(g, func(set []int) bool {
		hasS, hasT := false, false
		for _, v := range set {
			hasS, hasT = hasS || v == s, hasT || v == t
		}
		return hasS && !hasT
	})
	if err == nil {
		r.Kept = keep(g, r.Bought, [][2]int{{s, t}})
	}
	return r, err
}

// keep returns the edges of the forest F that are on the path in F between the two vertices of some pair.
func keep(g Graph, F []int, pairs [][2]int) []int {
	var kept []int
	for _, i := range F {
		// The edge i is on such a path if some pair falls apart without it.
		side := reach(g, F, g.Edges[i].U, i)
		other := reach(g, F, g.Edges[i].V, i)
		for _, p := range pairs {
			if side[p[0]] && other[p[1]] || side[p[1]] && other[p[0]] {
				kept = append(kept, i)
				break
			}
		}
	}
	return kept
}

// reach returns the vertices that the edges of F, without the edge skip, connect to v.
func reach(g Graph, F []int, v, skip int) map[int]bool {
	seen := map[int]bool{v: true}
	for grown := true; grown; {
		grown = false
		for _, i := range F {
			if e := g.Edges[i]; i != skip && seen[e.U] != seen[e.V] {
				seen[e.U], seen[e.V], grown = true, true, true
			}
		}
	}
	return seen
}

// Joins reports whether the edges of F connect the two vertices of each pair.
func Joins(g Graph, F []int, pairs [][2]int) bool {
	for _, p := range pairs {
		if !reach(g, F, p[0], -1)[p[1]] {
			return false
		}
	}
	return true
}

// CostOf returns the cost of the edges in F.
func CostOf(g Graph, F []int) int {
	sum := 0
	for _, i := range F {
		sum += g.Edges[i].Cost
	}
	return sum
}
