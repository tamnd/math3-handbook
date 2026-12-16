// Package digraph computes with the directed graphs and tournaments of D3 Chapter 9: topological orders
// (alg:dig-topological), strong components by Tarjan's algorithm (alg:dig-tarjan), strong orientations, the
// Hamiltonian path of a tournament by binary insertion (alg:dig-tournament-path), kings and Landau's test for score
// sequences, longest paths for the Gallai-Roy theorem, Euler circuits and de Bruijn sequences, kernels of acyclic
// graphs and semi-kernels.
//
// A directed graph on the vertices 0, ..., n-1 is given by its out-lists: out[v] lists the heads of the arcs with the
// tail v. A tournament is a matrix t with t[u][v] true when the arc goes from u to v.
package digraph

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// Topological returns a topological order of the directed graph, and ok = false when the graph has a directed cycle.
// It is Kahn's method: take a vertex with no arc coming in, remove it, and repeat.
func Topological(out [][]int) (order []int, ok bool) {
	n := len(out)
	// region topological
	indeg := make([]int, n)
	for _, heads := range out {
		for _, w := range heads {
			indeg[w]++
		}
	}
	var ready []int // the vertices that no arc enters from the vertices not yet in the order
	for v := range n {
		if indeg[v] == 0 {
			ready = append(ready, v)
		}
	}
	for len(ready) > 0 {
		v := ready[len(ready)-1]
		ready = ready[:len(ready)-1]
		order = append(order, v)
		for _, w := range out[v] { // remove v and its arcs
			indeg[w]--
			if indeg[w] == 0 {
				ready = append(ready, w)
			}
		}
	}
	// endregion
	return order, len(order) == n
}

// Strong returns the strong components by Tarjan's algorithm: comp[v] is the number of the component of v, and k is
// the number of components. The numbers are a reverse topological order of the condensation: every arc between two
// components goes from the larger number to the smaller one.
func Strong(out [][]int) (comp []int, k int) {
	n := len(out)
	index := make([]int, n) // the time at which the search first reaches v, counted from 1; 0 means not yet
	low := make([]int, n)
	comp = make([]int, n)
	onStack := make([]bool, n)
	var stack []int
	t := 0
	// region tarjan
	var visit func(v int)
	visit = func(v int) {
		t++
		index[v], low[v] = t, t
		stack = append(stack, v)
		onStack[v] = true
		for _, w := range out[v] {
			if index[w] == 0 {
				visit(w)
				low[v] = min(low[v], low[w])
			} else if onStack[w] { // w is in a component that is not finished
				low[v] = min(low[v], index[w])
			}
		}
		if low[v] == index[v] { // v is the first vertex of its component: pop the component
			for {
				w := stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				onStack[w] = false
				comp[w] = k
				if w == v {
					break
				}
			}
			k++
		}
	}
	// endregion
	for v := range n {
		if index[v] == 0 {
			visit(v)
		}
	}
	return comp, k
}

// Condensation returns the condensation: one vertex for each strong component, and an arc from component a to
// component b when some arc of the graph goes from a to b.
func Condensation(out [][]int, comp []int, k int) [][]int {
	c := make([][]int, k)
	for v, heads := range out {
		for _, w := range heads {
			a, b := comp[v], comp[w]
			if a != b && !slices.Contains(c[a], b) {
				c[a] = append(c[a], b)
			}
		}
	}
	return c
}

// Reach returns the set of the vertices that a directed path from s reaches, by breadth-first search.
func Reach(out [][]int, s int) []bool {
	seen := make([]bool, len(out))
	seen[s] = true
	queue := []int{s}
	for len(queue) > 0 {
		v := queue[0]
		queue = queue[1:]
		for _, w := range out[v] {
			if !seen[w] {
				seen[w] = true
				queue = append(queue, w)
			}
		}
	}
	return seen
}

// Orient returns an orientation of g by depth-first search from each unvisited vertex: each edge of the search tree
// points away from the root, and each other edge points from the later vertex to the earlier one. When g is connected
// and has no bridge, the orientation is strongly connected (thm:dig-robbins).
func Orient(g *graphs.Graph) [][]int {
	n := g.N()
	pre := make([]int, n)
	for v := range pre {
		pre[v] = -1
	}
	out := make([][]int, n)
	t := 0
	var visit func(u int)
	visit = func(u int) {
		pre[u] = t
		t++
		for _, v := range g.Neighbors(u) {
			switch {
			case pre[v] == -1:
				out[u] = append(out[u], v) // a tree edge, away from the root
				visit(v)
			case pre[v] < pre[u] && !slices.Contains(out[v], u):
				out[u] = append(out[u], v) // an edge back to an earlier vertex
			}
		}
	}
	for v := range n {
		if pre[v] == -1 {
			visit(v)
		}
	}
	return out
}

// TournamentPath returns a Hamiltonian path p[0] -> p[1] -> ... of the tournament on the vertices 0, ..., n-1 in
// which beats(u, v) reports the arc from u to v. It inserts the vertices one by one, each by binary search, so it
// asks beats at most ceil(log2(i+1)) times for the vertex i.
func TournamentPath(n int, beats func(u, v int) bool) []int {
	var path []int
	// region insertion
	for v := range n {
		// Keep: lo = 0 or path[lo-1] -> v, and hi = len(path) or v -> path[hi].
		lo, hi := 0, len(path)
		for lo < hi {
			mid := (lo + hi) / 2
			if beats(v, path[mid]) {
				hi = mid
			} else {
				lo = mid + 1
			}
		}
		path = slices.Insert(path, lo, v) // now path[lo-1] -> v -> path[lo+1]
	}
	// endregion
	return path
}

// Scores returns the score sequence of the tournament t: the out-degree of each vertex.
func Scores(t [][]bool) []int {
	s := make([]int, len(t))
	for u := range t {
		for v := range t {
			if t[u][v] {
				s[u]++
			}
		}
	}
	return s
}

// Kings returns the kings of the tournament t: the vertices from which every other vertex is reached by a directed
// path with at most two arcs.
func Kings(t [][]bool) []int {
	var kings []int
	for v := range t {
		king := true
		for w := range t {
			if w == v || t[v][w] {
				continue
			}
			two := false
			for x := range t {
				if t[v][x] && t[x][w] {
					two = true
					break
				}
			}
			if !two {
				king = false
				break
			}
		}
		if king {
			kings = append(kings, v)
		}
	}
	return kings
}

// Landau reports whether s is the score sequence of a tournament: after sorting, the first k entries sum to at
// least k(k-1)/2 for each k, and all n entries sum to n(n-1)/2 (thm:dig-landau-scores).
func Landau(s []int) bool {
	// region landau
	s = slices.Sorted(slices.Values(s))
	sum := 0
	for k, x := range s {
		sum += x
		if sum < (k+1)*k/2 { // the k+1 smallest scores
			return false
		}
	}
	n := len(s)
	return sum == n*(n-1)/2
	// endregion
}

// LongestPath returns the largest number of vertices of a directed path in a graph with no directed cycle, and -1
// when the graph has a directed cycle.
func LongestPath(out [][]int) int {
	order, ok := Topological(out)
	if !ok {
		return -1
	}
	best := make([]int, len(out)) // the most vertices of a path that ends at v
	longest := 0
	for _, v := range order {
		best[v] = max(best[v], 1)
		longest = max(longest, best[v])
		for _, w := range out[v] {
			best[w] = max(best[w], best[v]+1)
		}
	}
	return longest
}

// ColorOrientation orients each edge of g from the smaller color to the larger one. For a proper coloring with the
// colors 1, ..., k, every directed path has at most k vertices.
func ColorOrientation(g *graphs.Graph, color []int) [][]int {
	out := make([][]int, g.N())
	for _, e := range g.Edges() {
		u, v := e[0], e[1]
		if color[u] > color[v] {
			u, v = v, u
		}
		out[u] = append(out[u], v)
	}
	return out
}

// EulerCircuit returns a closed directed walk that uses each arc once, as a list of vertices that starts and ends at
// start, or nil when there is none. It is Hierholzer's method: walk on unused arcs, and splice in the walks that
// start at the vertices passed.
func EulerCircuit(out [][]int, start int) []int {
	n, m := len(out), 0
	indeg := make([]int, n)
	for _, heads := range out {
		m += len(heads)
		for _, w := range heads {
			indeg[w]++
		}
	}
	for v := range n {
		if indeg[v] != len(out[v]) {
			return nil
		}
	}
	// region euler
	next := make([]int, n) // out[v][next[v]] is the first arc at v not used yet
	stack := []int{start}
	var circuit []int
	for len(stack) > 0 {
		v := stack[len(stack)-1]
		if next[v] < len(out[v]) { // go on along an unused arc
			stack = append(stack, out[v][next[v]])
			next[v]++
		} else { // v is stuck: it is the next vertex of the circuit, read backwards
			circuit = append(circuit, v)
			stack = stack[:len(stack)-1]
		}
	}
	slices.Reverse(circuit)
	// endregion
	if len(circuit) != m+1 {
		return nil // some arcs lie away from start
	}
	return circuit
}

// DeBruijnGraph returns the de Bruijn graph B(k, n) with n >= 2: its vertices are the words of length n-1 over the
// alphabet 0, ..., k-1, read as numbers in base k, and the word a_1 ... a_{n-1} has an arc to a_2 ... a_{n-1} b for
// each letter b. The arc stands for the word a_1 ... a_{n-1} b of length n.
func DeBruijnGraph(k, n int) [][]int {
	size := 1
	for range n - 1 {
		size *= k
	}
	out := make([][]int, size)
	for v := range size {
		for b := range k {
			out[v] = append(out[v], (v*k)%size+b) // drop the first letter, add b at the end
		}
	}
	return out
}

// DeBruijn returns a de Bruijn sequence for the alphabet 0, ..., k-1 and the length n >= 2: a cyclic sequence of k^n
// letters in which each word of length n appears exactly once. It reads the last letters along an Euler circuit of
// B(k, n).
func DeBruijn(k, n int) []int {
	// region debruijn
	circuit := EulerCircuit(DeBruijnGraph(k, n), 0)
	seq := make([]int, 0, len(circuit)-1)
	for _, v := range circuit[1:] {
		seq = append(seq, v%k) // the letter that the arc into v adds
	}
	// endregion
	return seq
}

// AcyclicKernel returns the kernel of a graph with no directed cycle: an independent set K such that every vertex
// outside K has an arc into K. It goes through a topological order backwards and puts a vertex into K when no arc
// goes from it into K.
func AcyclicKernel(out [][]int) []bool {
	order, ok := Topological(out)
	if !ok {
		panic("digraph: the graph has a directed cycle")
	}
	in := make([]bool, len(out))
	for i := len(order) - 1; i >= 0; i-- {
		v := order[i]
		in[v] = !slices.ContainsFunc(out[v], func(w int) bool { return in[w] })
	}
	return in
}

// SemiKernel returns a semi-kernel: an independent set S such that every vertex outside S reaches S by a directed
// path with at most two arcs. It follows the proof of thm:dig-semi-kernel: take the least vertex x left, remove x
// and the vertices with an arc into x, and repeat; then decide the vertices taken, the last one first.
func SemiKernel(out [][]int) []bool {
	n := len(out)
	into := make([][]int, n)
	for v, heads := range out {
		for _, w := range heads {
			into[w] = append(into[w], v)
		}
	}
	// region semikernel
	gone := make([]bool, n)
	var taken []int
	for x := range n {
		if gone[x] {
			continue
		}
		taken = append(taken, x)
		gone[x] = true
		for _, u := range into[x] { // the vertices with an arc into x
			gone[u] = true
		}
	}
	in := make([]bool, n)
	for i := len(taken) - 1; i >= 0; i-- {
		x := taken[i]
		// x joins S unless x has an arc into S; no arc of S enters x, since those tails were removed with x
		in[x] = !slices.ContainsFunc(out[x], func(w int) bool { return in[w] })
	}
	// endregion
	return in
}
