package paths

// Result is what a search from s to t returns.
type Result struct {
	Dist     []int // Dist[v] is the cost of the best path from s to v that the search has found, or None
	Last     []int // Last[v] is the last arc of this path, or −1
	Finished []int // the finished vertices, in the order in which the search chose them
}

// Search looks for a shortest path from s to t with a guess of the remaining distance. It needs guess[t] = 0 and
// guess[v] ≤ cost(a) + guess[w] for each arc a from v to w. With the guess 0 it is the algorithm of Dijkstra that stops
// at t. Among vertices with the same smallest sum it takes one with the largest distance, and then the one with the
// smallest number.
func Search(d Digraph, s, t int, guess []int) Result {
	out := make([][]int, d.N) // the numbers of the arcs that leave each vertex
	for i, a := range d.Arcs {
		out[a.From] = append(out[a.From], i)
	}
	r := Result{Dist: make([]int, d.N), Last: make([]int, d.N)}
	for v := range d.N {
		r.Dist[v], r.Last[v] = None, -1
	}
	r.Dist[s] = 0
	done := make([]bool, d.N)
	// region search
	for !done[t] {
		u := -1
		for v := range d.N { // the open vertex with the smallest sum of distance and guess
			if done[v] || r.Dist[v] == None {
				continue
			}
			if u < 0 || r.Dist[v]+guess[v] < r.Dist[u]+guess[u] ||
				r.Dist[v]+guess[v] == r.Dist[u]+guess[u] && r.Dist[v] > r.Dist[u] {
				u = v
			}
		}
		if u < 0 {
			return r // t is not reachable from s
		}
		done[u] = true
		r.Finished = append(r.Finished, u)
		for _, i := range out[u] {
			if a := d.Arcs[i]; !done[a.To] && r.Dist[u]+a.Cost < r.Dist[a.To] {
				r.Dist[a.To], r.Last[a.To] = r.Dist[u]+a.Cost, i
			}
		}
	}
	// endregion
	return r
}

// Path returns the arcs of the path to t that the search has found.
func (r Result) Path(d Digraph, t int) []int {
	var p []int
	for i := r.Last[t]; i >= 0; i = r.Last[d.Arcs[i].From] {
		p = append([]int{i}, p...)
	}
	return p
}

// Potential returns a feasible potential with the value 0 at s and the value Dist[t] at t. It is the dual solution.
func (r Result) Potential(t int, guess []int) []int {
	pi := make([]int, len(guess))
	for v := range pi {
		pi[v] = min(r.Dist[v]+guess[v], r.Dist[t]) - guess[v]
	}
	return pi
}

// Cut is a set of vertices with the number of times that it is used.
type Cut struct {
	Set   []int
	Times int
}

// Layers returns the sets {v : pi[v] < i} for i = 1, …, pi[t] − pi[s], where pi[s] = 0. Equal sets are counted once
// with their number.
func Layers(pi []int, t int) []Cut {
	var cuts []Cut
	for i := 1; i <= pi[t]; i++ {
		var set []int
		for v := range pi {
			if min(max(pi[v], 0), pi[t]) < i {
				set = append(set, v)
			}
		}
		if k := len(cuts); k > 0 && len(cuts[k-1].Set) == len(set) {
			cuts[k-1].Times++
		} else {
			cuts = append(cuts, Cut{set, 1})
		}
	}
	return cuts
}
