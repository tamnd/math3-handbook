package paths

import "fmt"

// CheckPath returns an error unless p is a walk from s to t, pi is a feasible potential, and the cost of p is
// pi[t] − pi[s]. Then p is a shortest path.
func CheckPath(d Digraph, s, t int, p, pi []int) error {
	// region check-path
	for _, a := range d.Arcs {
		if pi[a.To]-pi[a.From] > a.Cost {
			return fmt.Errorf("the arc %v is shorter than the difference of the potential", a)
		}
	}
	at, cost := s, 0
	for _, i := range p {
		if d.Arcs[i].From != at {
			return fmt.Errorf("the arc %v does not start at %d", d.Arcs[i], at)
		}
		at, cost = d.Arcs[i].To, cost+d.Arcs[i].Cost
	}
	if at != t || cost != pi[t]-pi[s] {
		return fmt.Errorf("the path ends at %d with the cost %d, the bound is %d", at, cost, pi[t]-pi[s])
	}
	return nil
	// endregion
}

// CheckMean returns an error unless m.Arcs is a cycle with the cost m.Cost and the length m.Len, and m.Pi is a feasible
// potential for the costs Len·c(a) − Cost.
func CheckMean(d Digraph, m Mean) error {
	cost := 0
	for j, i := range m.Arcs {
		next := d.Arcs[m.Arcs[(j+1)%len(m.Arcs)]]
		if d.Arcs[i].To != next.From {
			return fmt.Errorf("the arcs %v do not form a cycle", m.Arcs)
		}
		cost += d.Arcs[i].Cost
	}
	if len(m.Arcs) == 0 || cost != m.Cost || len(m.Arcs) != m.Len {
		return fmt.Errorf("the cycle has the cost %d and the length %d", cost, len(m.Arcs))
	}
	for _, a := range d.Arcs {
		if m.Pi[a.To]-m.Pi[a.From] > m.Len*a.Cost-m.Cost {
			return fmt.Errorf("the potential is not feasible at the arc %v", a)
		}
	}
	return nil
}

// CheckTree returns an error unless the tree has n−1 edges and no cycle, the numbers of all sets except the full one are
// at most 0, the numbers of the sets around each edge have a sum of at most its cost, and the two values are equal.
func CheckTree(n int, edges []Edge, t Tree) error {
	cost, bound := 0, 0
	root := make([]int, n)
	for v := range root {
		root[v] = v
	}
	for _, i := range t.Edges {
		u, v := root[edges[i].U], root[edges[i].V]
		if u == v {
			return fmt.Errorf("the edge %v closes a cycle", edges[i])
		}
		for w := range root {
			if root[w] == u {
				root[w] = v
			}
		}
		cost += edges[i].Cost
	}
	if len(t.Edges) != n-1 {
		return fmt.Errorf("the tree has %d edges", len(t.Edges))
	}
	sum := make([]int, len(edges))
	for _, s := range t.Sets {
		if s.Times > 0 && len(s.Set) < n {
			return fmt.Errorf("the set %v has the positive number %d", s.Set, s.Times)
		}
		bound += s.Times * (len(s.Set) - 1)
		in := map[int]bool{}
		for _, v := range s.Set {
			in[v] = true
		}
		for i, e := range edges {
			if in[e.U] && in[e.V] {
				sum[i] += s.Times
			}
		}
	}
	for i, e := range edges {
		if sum[i] > e.Cost {
			return fmt.Errorf("the sum %d at the edge %v is too large", sum[i], e)
		}
	}
	if cost != bound {
		return fmt.Errorf("the tree costs %d, the bound is %d", cost, bound)
	}
	return nil
}

// CheckArborescence returns an error unless b.Arcs is an arborescence with the root r, each set of b.Cuts is a
// nonempty set without r whose number is positive or belongs to one vertex, the numbers of the sets that an arc enters
// have a sum of at most its cost, and the two values are equal.
func CheckArborescence(d Digraph, r int, b Branch) error {
	in := make([]int, d.N) // the arc of b that enters the vertex, plus 1
	cost, bound := 0, 0
	for _, i := range b.Arcs {
		a := d.Arcs[i]
		if a.To == r || in[a.To] != 0 {
			return fmt.Errorf("the arc %v is one too many", a)
		}
		in[a.To] = i + 1
		cost += a.Cost
	}
	for v := range d.N { // go back from v to the root
		for u, steps := v, 0; u != r; steps++ {
			if in[u] == 0 || steps == d.N {
				return fmt.Errorf("the vertex %d is not reached from the root", v)
			}
			u = d.Arcs[in[u]-1].From
		}
	}
	sum := make([]int, len(d.Arcs))
	for _, c := range b.Cuts {
		set := map[int]bool{}
		for _, v := range c.Set {
			set[v] = true
		}
		if len(set) == 0 || set[r] || c.Times < 0 && len(set) > 1 {
			return fmt.Errorf("the set %v with the number %d is not allowed", c.Set, c.Times)
		}
		bound += c.Times
		for i, a := range d.Arcs {
			if !set[a.From] && set[a.To] {
				sum[i] += c.Times
			}
		}
	}
	for i, a := range d.Arcs {
		if a.To != r && a.From != a.To && sum[i] > a.Cost {
			return fmt.Errorf("the arc %v is used %d times", a, sum[i])
		}
	}
	if cost != bound {
		return fmt.Errorf("the arborescence costs %d, the bound is %d", cost, bound)
	}
	return nil
}
