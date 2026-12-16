package flow

// BipartiteMatching returns a largest matching of the bipartite graph with the left
// vertices 0, ..., nl-1, the right vertices 0, ..., nr-1 and the given edges (left, right).
func BipartiteMatching(nl, nr int, edges [][2]int) [][2]int {
	// region bipartite-matching
	s, t := nl+nr, nl+nr+1
	g := New(nl + nr + 2)
	for u := range nl {
		g.AddArc(s, u, 1)
	}
	for v := range nr {
		g.AddArc(nl+v, t, 1)
	}
	idx := make([]int, len(edges))
	for k, e := range edges {
		idx[k] = g.AddArc(e[0], nl+e[1], 1) // each edge becomes an arc from left to right
	}
	EdmondsKarp(g, s, t)
	var m [][2]int
	for k, e := range edges {
		if g.Arcs[idx[k]].Flow == 1 { // the arcs with flow 1 form the matching
			m = append(m, e)
		}
	}
	return m
	// endregion bipartite-matching
}
