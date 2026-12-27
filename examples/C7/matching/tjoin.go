package matching

import "fmt"

// OddVertices returns the vertices of odd degree in the graph with the edges js.
func OddVertices(g Graph, js []int) []int {
	degree := make([]int, g.N)
	for _, j := range js {
		degree[g.Edges[j].U]++
		degree[g.Edges[j].V]++
	}
	var odd []int
	for v, k := range degree {
		if k%2 == 1 {
			odd = append(odd, v)
		}
	}
	return odd
}

// TJoin finds a cheapest set of edges such that exactly the vertices of t have odd degree. Costs can be negative. It also
// returns the pairs of t that are connected. There is no such set if ok is false.
func TJoin(g Graph, t []int) (join []int, pairs [][2]int, ok bool) {
	// region tjoin
	in := make([]bool, len(g.Edges)) // the edges of the answer
	want := make([]bool, g.N)
	for _, v := range t {
		want[v] = true
	}
	h := Graph{N: g.N}
	for i, e := range g.Edges {
		if e.Cost < 0 { // take all edges of negative cost, and correct the set t
			in[i], want[e.U], want[e.V] = true, !want[e.U], !want[e.V]
		}
		h.Edges = append(h.Edges, Edge{e.U, e.V, max(e.Cost, -e.Cost)})
	}
	var odd []int
	for v := range want {
		if want[v] {
			odd = append(odd, v)
		}
	}
	d, via := Distances(h)
	c := make([][]int, len(odd))
	for i, u := range odd {
		for _, v := range odd {
			c[i] = append(c[i], d[u][v])
		}
	}
	k := Complete(c)
	m, _, _, _ := Perfect(k)
	if 2*len(m) != len(odd) {
		return nil, nil, false
	}
	for _, i := range m {
		u, v := odd[k.Edges[i].U], odd[k.Edges[i].V]
		pairs = append(pairs, [2]int{u, v})
		for v != u { // exchange the edges on a shortest path
			e := g.Edges[via[u][v]]
			in[via[u][v]] = !in[via[u][v]]
			v = e.U + e.V - v
		}
	}
	// endregion
	for i := range in {
		if in[i] {
			join = append(join, i)
		}
	}
	return join, pairs, true
}

// Postman returns a shortest closed walk from the vertex start that uses each edge at least once, as a list of edges, and
// its length. The graph is connected, and no cost is negative.
func Postman(g Graph, start int) (walk []int, length int) {
	var all []int
	for i := range g.Edges {
		all = append(all, i)
	}
	twice, _, _ := TJoin(g, OddVertices(g, all))
	list := append(all, twice...)
	at := make([][]int, g.N) // the places in list of the edges at each vertex
	for k, i := range list {
		e := g.Edges[i]
		at[e.U], at[e.V] = append(at[e.U], k), append(at[e.V], k)
		length += e.Cost
	}
	used := make([]bool, len(list))
	// region euler
	var tour func(v int)
	tour = func(v int) {
		for len(at[v]) > 0 {
			k := at[v][0]
			at[v] = at[v][1:]
			if !used[k] {
				used[k] = true
				e := g.Edges[list[k]]
				tour(e.U + e.V - v)
				walk = append(walk, list[k]) // the walk arises from its end to its start
			}
		}
	}
	tour(start)
	// endregion
	return walk, length
}

// CheckWalk returns an error unless walk is a closed walk from start that uses each edge once or twice.
func CheckWalk(g Graph, start int, walk []int) error {
	times, v := make([]int, len(g.Edges)), start
	for _, i := range walk {
		e := g.Edges[i]
		if e.U != v && e.V != v {
			return fmt.Errorf("the edge %v does not start at %d", e, v)
		}
		v = e.U + e.V - v
		times[i]++
	}
	if v != start {
		return fmt.Errorf("the walk ends at %d", v)
	}
	for i, k := range times {
		if k < 1 || k > 2 {
			return fmt.Errorf("the edge %v is used %d times", g.Edges[i], k)
		}
	}
	return nil
}

// CheapestCover finds a cheapest set of edges that covers all vertices. The graph has no isolated vertex.
func CheapestCover(g Graph) []int {
	// region cover
	in := make([]bool, len(g.Edges))
	h := Graph{N: g.N}
	best := make([]int, g.N) // a cheapest edge at each vertex, for the costs max(c, 0)
	for v := range best {
		best[v] = -1
	}
	cost := func(i int) int { return max(g.Edges[i].Cost, 0) }
	for i, e := range g.Edges {
		in[i] = e.Cost < 0
		for _, v := range []int{e.U, e.V} {
			if best[v] < 0 || cost(i) < cost(best[v]) {
				best[v] = i
			}
		}
	}
	for i, e := range g.Edges { // the gain when one edge covers both ends
		h.Edges = append(h.Edges, Edge{e.U, e.V, cost(best[e.U]) + cost(best[e.V]) - cost(i)})
	}
	m, _ := Heaviest(h)
	covered := make([]bool, g.N)
	for _, i := range m {
		in[i], covered[g.Edges[i].U], covered[g.Edges[i].V] = true, true, true
	}
	for v := range covered {
		if !covered[v] {
			in[best[v]] = true
		}
	}
	// endregion
	var f []int
	for i := range in {
		if in[i] {
			f = append(f, i)
		}
	}
	return f
}
