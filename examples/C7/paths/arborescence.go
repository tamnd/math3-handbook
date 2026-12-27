package paths

import "sort"

// Branch is an arborescence with a dual solution: sets without the root, each with the number of times that the arcs
// entering it are counted.
type Branch struct {
	Arcs []int
	Cuts []Cut
}

// Arborescence returns a cheapest arborescence with the root r, or false if some vertex is not reachable from r. The
// numbers of sets with one vertex can be negative if a cost is negative, all others are positive.
func Arborescence(d Digraph, r int) (Branch, bool) {
	sets := make([][]int, d.N) // sets[v] has the vertices of the given digraph that were contracted to v
	for v := range sets {
		sets[v] = []int{v}
	}
	var b Branch
	arcs, ok := branch(d.N, d.Arcs, r, sets, &b.Cuts)
	sort.Ints(arcs)
	b.Arcs = arcs
	return b, ok
}

// branch works on a digraph whose vertex v stands for the set sets[v] of vertices of the given digraph. It adds the sets
// with their numbers to cuts, and it returns the positions of the chosen arcs in the list arcs.
func branch(n int, arcs []Arc, r int, sets [][]int, cuts *[]Cut) ([]int, bool) {
	// region reduce
	in := make([]int, n) // in[v] is the cheapest arc that enters v
	for v := range in {
		in[v] = -1
	}
	for i, a := range arcs {
		if a.To != r && a.From != a.To && (in[a.To] < 0 || a.Cost < arcs[in[a.To]].Cost) {
			in[a.To] = i
		}
	}
	for v := range n {
		if v == r {
			continue
		}
		if in[v] < 0 {
			return nil, false // no arc enters the set of v
		}
		if c := arcs[in[v]].Cost; c != 0 {
			*cuts = append(*cuts, Cut{sets[v], c})
		}
	}
	// endregion
	cycle := findCycle(n, arcs, in, r)
	if cycle == nil {
		var out []int
		for v := range n {
			if v != r {
				out = append(out, in[v])
			}
		}
		return out, true
	}
	// Contract the cycle to its smallest vertex w. The other vertices keep their numbers, up to a shift.
	to := make([]int, n) // the new number of each vertex
	var newSets [][]int
	w := -1
	for v := range n {
		if cycle[v] && w >= 0 {
			to[v] = w
			newSets[w] = append(newSets[w], sets[v]...)
			continue
		}
		to[v] = len(newSets)
		if cycle[v] {
			w = to[v]
		}
		newSets = append(newSets, append([]int{}, sets[v]...))
	}
	sort.Ints(newSets[w])
	var newArcs []Arc
	var pos []int // the position in arcs of each new arc
	for i, a := range arcs {
		if a.To == r || cycle[a.From] && cycle[a.To] || a.From == a.To {
			continue
		}
		newArcs = append(newArcs, Arc{to[a.From], to[a.To], a.Cost - arcs[in[a.To]].Cost})
		pos = append(pos, i)
	}
	sub, ok := branch(len(newSets), newArcs, to[r], newSets, cuts)
	if !ok {
		return nil, false
	}
	// region expand
	var out []int
	entry := -1 // the vertex of the cycle that the arborescence of the contracted digraph enters
	for _, j := range sub {
		out = append(out, pos[j])
		if v := arcs[pos[j]].To; cycle[v] {
			entry = v
		}
	}
	for v := range n {
		if cycle[v] && v != entry {
			out = append(out, in[v])
		}
	}
	// endregion
	return out, true
}

// findCycle returns the vertices of a cycle of the chosen arcs, or nil.
func findCycle(n int, arcs []Arc, in []int, r int) []bool {
	state := make([]int, n) // 0 is new, and a positive number is the start of the walk that found the vertex
	state[r] = n + 1
	for s := range n {
		v := s
		for state[v] == 0 {
			state[v] = s + 1
			v = arcs[in[v]].From
		}
		if state[v] != s+1 || v == r {
			continue
		}
		cycle := make([]bool, n)
		for !cycle[v] {
			cycle[v] = true
			v = arcs[in[v]].From
		}
		return cycle
	}
	return nil
}
