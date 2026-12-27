package matching

import "sort"

// Set is a set of vertices with an odd number of elements and its variable Y.
type Set struct {
	V []int
	Y int
}

// Dual is a dual solution: one number for each vertex and one for some odd sets. All numbers are doubled, so that they are
// integers.
type Dual struct {
	Y    []int
	Sets []Set
}

// Value returns the doubled value of the dual solution.
func (d Dual) Value() int {
	sum := 0
	for _, y := range d.Y {
		sum += y
	}
	for _, s := range d.Sets {
		sum += s.Y
	}
	return sum
}

// Event is one round of the algorithm of Edmonds: a change of the dual solution by By (doubled, it can be 0) and the thing
// that happens then. Edge is the edge that became tight, and Set the vertices of the blossom that is shrunk or expanded.
type Event struct {
	Phase int
	Kind  string // "grow", "shrink", "augment", "expand" or "stop"
	By    int
	Edge  int
	Set   []int
}

// The labels of the nodes.
const (
	inner = -1
	away  = 0 // not in the forest
	outer = 1
)

// node is a vertex of the shrunk graph: a vertex of the graph or a blossom.
type node struct {
	y     int   // the variable, doubled
	parts []int // the nodes on the cycle of a blossom
	links []int // links[i] is the edge from parts[i] to parts[i+1]
	label int
	up    int // the edge to the parent in the forest, or -1
	mate  int // the edge of the matching at the node, or -1
}

type solver struct {
	g     Graph
	nodes []node // the vertices 0, ..., n-1 and then the blossoms
	top   []int  // the outermost node that contains a vertex
	slack []int  // 2c(e) minus the sum of the variables at e
	log   []Event
	phase int
}

// Perfect finds a cheapest perfect matching as a list of edges, and an optimal dual solution. If there is no perfect
// matching, then it returns a set of vertices whose removal leaves more odd components than the set has elements, and
// the matching is nil.
func Perfect(g Graph) (m []int, d Dual, barrier []int, log []Event) {
	s := newSolver(g)
	for s.free() > 0 {
		if s.search(None) != "augment" {
			for v := range g.N {
				if s.nodes[s.top[v]].label == inner {
					barrier = append(barrier, v)
				}
			}
			return nil, Dual{}, barrier, s.log
		}
	}
	m, d = s.result()
	return m, d, nil, s.log
}

func newSolver(g Graph) *solver {
	s := &solver{g: g}
	low := 0
	for i, e := range g.Edges {
		if i == 0 || e.Cost < low {
			low = e.Cost
		}
	}
	for v := range g.N {
		s.nodes = append(s.nodes, node{y: low, up: -1, mate: -1})
		s.top = append(s.top, v)
	}
	for _, e := range g.Edges {
		s.slack = append(s.slack, 2*e.Cost-2*low)
	}
	return s
}

// free returns the number of outermost nodes without an edge of the matching.
func (s *solver) free() int {
	k := 0
	for x := range s.nodes {
		if s.outermost(x) && s.nodes[x].mate < 0 {
			k++
		}
	}
	return k
}

// first returns a vertex of the node x.
func (s *solver) first(x int) int {
	for x >= s.g.N {
		x = s.nodes[x].parts[0]
	}
	return x
}

func (s *solver) outermost(x int) bool {
	return (x < s.g.N || s.nodes[x].parts != nil) && s.top[s.first(x)] == x
}

// vertices returns the vertices of the node x in increasing order.
func (s *solver) vertices(x int) []int {
	if x < s.g.N {
		return []int{x}
	}
	var vs []int
	for _, p := range s.nodes[x].parts {
		vs = append(vs, s.vertices(p)...)
	}
	sort.Ints(vs)
	return vs
}

// setTop makes x the outermost node of its vertices.
func (s *solver) setTop(x int) {
	for _, v := range s.vertices(x) {
		s.top[v] = x
	}
}

// ends returns the outermost nodes that contain the ends of the edge e, the node x first if it is one of them.
func (s *solver) ends(e, x int) (int, int) {
	a, b := s.top[s.g.Edges[e].U], s.top[s.g.Edges[e].V]
	if b == x {
		return b, a
	}
	return a, b
}

// search runs one phase. It ends with "augment", or with "stop" when the sum of all changes reaches limit or when
// nothing bounds the change.
func (s *solver) search(limit int) string {
	s.phase++
	for x := range s.nodes {
		s.nodes[x].label, s.nodes[x].up = away, -1
		if s.outermost(x) && s.nodes[x].mate < 0 {
			s.nodes[x].label = outer
		}
	}
	for {
		// region round
		by, event, at := limit, "stop", -1
		for e, edge := range s.g.Edges { // the bounds of the edges
			a, b := s.top[edge.U], s.top[edge.V]
			if a == b {
				continue
			}
			switch s.nodes[a].label + s.nodes[b].label {
			case outer + away:
				if s.slack[e] < by {
					by, event, at = s.slack[e], "grow", e
				}
			case outer + outer:
				if s.slack[e]/2 < by {
					by, event, at = s.slack[e]/2, "meet", e
				}
			}
		}
		for x := s.g.N; x < len(s.nodes); x++ { // the bounds of the inner blossoms
			if s.outermost(x) && s.nodes[x].label == inner && s.nodes[x].y < by {
				by, event, at = s.nodes[x].y, "expand", x
			}
		}
		if by == None {
			return s.note(event, 0, -1, nil) // nothing bounds the change
		}
		if limit != None {
			limit -= by
		}
		for e, edge := range s.g.Edges {
			if a, b := s.top[edge.U], s.top[edge.V]; a != b {
				s.slack[e] -= by * (s.nodes[a].label + s.nodes[b].label)
			}
		}
		for x := range s.nodes {
			if s.outermost(x) {
				s.nodes[x].y += by * s.nodes[x].label
			}
		}
		// endregion
		switch event {
		case "stop":
			return s.note(event, by, -1, nil)
		case "grow":
			s.grow(at)
			s.note(event, by, at, nil)
		case "expand":
			s.note(event, by, -1, s.vertices(at))
			s.expand(at)
		case "meet":
			a, b := s.ends(at, -1)
			p, q := s.path(a), s.path(b)
			if p[len(p)-1] != q[len(q)-1] {
				s.augment(at)
				return s.note("augment", by, at, nil)
			}
			x := s.shrink(at, p, q)
			s.note("shrink", by, at, s.vertices(x))
		}
	}
}

func (s *solver) note(kind string, by, edge int, set []int) string {
	s.log = append(s.log, Event{s.phase, kind, by, edge, set})
	return kind
}

// grow takes a node outside the forest and its partner into the forest, over the edge e.
func (s *solver) grow(e int) {
	a, b := s.ends(e, -1)
	if s.nodes[a].label == away {
		a, b = b, a
	}
	f := s.nodes[b].mate
	_, c := s.ends(f, b)
	s.nodes[b].label, s.nodes[b].up = inner, e
	s.nodes[c].label, s.nodes[c].up = outer, f
}

// path returns the nodes from x to the root of its tree.
func (s *solver) path(x int) []int {
	p := []int{x}
	for s.nodes[x].up >= 0 {
		_, x = s.ends(s.nodes[x].up, x)
		p = append(p, x)
	}
	return p
}

// augment exchanges the edges on the paths from the two ends of e to the two roots, and takes e.
func (s *solver) augment(e int) {
	a, b := s.ends(e, -1)
	for _, x := range []int{a, b} {
		for f := e; ; {
			s.nodes[x].mate = f
			if s.nodes[x].up < 0 {
				break
			}
			_, z := s.ends(s.nodes[x].up, x) // z is inner
			f = s.nodes[z].up
			s.nodes[z].mate = f
			_, x = s.ends(f, z)
		}
	}
}

// shrink makes one node of the cycle that the edge e closes. The paths p and q lead from its ends to the root.
func (s *solver) shrink(e int, p, q []int) int {
	i, j := len(p)-1, len(q)-1
	for i > 0 && j > 0 && p[i-1] == q[j-1] {
		i, j = i-1, j-1
	}
	low := s.nodes[p[i]] // the lowest common node: the base of the blossom
	b := node{label: outer, up: low.up, mate: low.mate, parts: []int{p[i]}}
	for k := i - 1; k >= 0; k-- { // from the base to one end of e
		b.parts, b.links = append(b.parts, p[k]), append(b.links, s.nodes[p[k]].up)
	}
	b.links = append(b.links, e)
	for k := range j { // from the other end back to the base
		b.parts, b.links = append(b.parts, q[k]), append(b.links, s.nodes[q[k]].up)
	}
	s.nodes = append(s.nodes, b)
	s.setTop(len(s.nodes) - 1)
	return len(s.nodes) - 1
}

// open replaces the blossom x by the nodes on its cycle. The first one, parts[0], gets the edge of the matching at x,
// and the others are matched along the cycle.
func (s *solver) open(x int) []int {
	// region open
	b := s.nodes[x]
	for _, p := range b.parts {
		s.setTop(p)
	}
	i := s.find(b, b.mate)
	parts := append(append([]int{}, b.parts[i:]...), b.parts[:i]...)
	links := append(append([]int{}, b.links[i:]...), b.links[:i]...)
	s.nodes[parts[0]].mate = b.mate
	for k := 1; k < len(parts); k += 2 {
		s.nodes[parts[k]].mate, s.nodes[parts[k+1]].mate = links[k], links[k]
	}
	s.nodes[x] = node{mate: -1, up: -1}
	// endregion
	return append(parts, links...)
}

// find returns the place on the cycle of b where the edge e ends. Without an edge it is the place 0.
func (s *solver) find(b node, e int) int {
	if e >= 0 {
		for i, p := range b.parts {
			if a, _ := s.ends(e, p); a == p {
				return i
			}
		}
	}
	return 0
}

// expand opens an inner blossom with the variable 0. The part of its cycle between the edge to the parent and the edge
// of the matching stays in the tree.
func (s *solver) expand(x int) {
	up, k := s.nodes[x].up, len(s.nodes[x].parts)
	cycle := s.open(x)
	parts, links := cycle[:k], cycle[k:]
	for _, p := range parts {
		s.nodes[p].label, s.nodes[p].up = away, -1
	}
	i, step := s.find(node{parts: parts}, up), 1
	if i%2 == 0 { // the edge of the matching at parts[i] is links[i-1]
		step = k - 1
	}
	for label := inner; ; label = -label {
		s.nodes[parts[i]].label, s.nodes[parts[i]].up = label, up
		if i == 0 {
			return
		}
		up = links[i]
		if step != 1 {
			up = links[i-1]
		}
		i = (i + step) % k
	}
}

// result opens all blossoms from the outside to the inside and returns the matching and the dual solution.
func (s *solver) result() ([]int, Dual) {
	var d Dual
	for x := s.g.N; x < len(s.nodes); x++ {
		if s.nodes[x].parts != nil && s.nodes[x].y > 0 {
			d.Sets = append(d.Sets, Set{s.vertices(x), s.nodes[x].y})
		}
	}
	for x := len(s.nodes) - 1; x >= s.g.N; x-- { // a blossom has a larger number than its parts
		if s.nodes[x].parts != nil {
			s.open(x)
		}
	}
	var m []int
	for v := range s.g.N {
		d.Y = append(d.Y, s.nodes[v].y)
		if e := s.nodes[v].mate; e >= 0 && s.g.Edges[e].U == v {
			m = append(m, e)
		}
	}
	sort.Ints(m)
	return m, d
}

// Heaviest finds a matching with the largest weight, where the Cost of an edge is its weight. The dual solution has the
// variables of the corollary in Section 5.7, doubled: they are not negative, and a set S counts (|S|−1)/2 times.
func Heaviest(g Graph) ([]int, Dual) {
	// region heaviest
	h := Graph{N: g.N}
	for _, e := range g.Edges {
		if e.Cost > 0 {
			h.Edges = append(h.Edges, Edge{e.U, e.V, -e.Cost})
		}
	}
	s := newSolver(h)
	left := 0 // minus the doubled number at the free vertices
	if g.N > 0 {
		left = -s.nodes[0].y
	}
	for s.free() > 0 && left > 0 {
		before := len(s.log)
		s.search(left)
		for _, ev := range s.log[before:] {
			left -= ev.By
		}
	}
	m, d := s.result()
	// endregion
	sums := make([]int, g.N) // the sum of the variables at a vertex and of all sets around it
	copy(sums, d.Y)
	for i, set := range d.Sets {
		for _, v := range set.V {
			sums[v] += set.Y
		}
		d.Sets[i].Y = 2 * set.Y
	}
	for v := range sums {
		d.Y[v] = -sums[v]
	}
	for i, j := 0, 0; i < len(g.Edges); i++ { // back to the numbers of the edges of g
		if g.Edges[i].Cost > 0 {
			for k := range m {
				if m[k] == j {
					m[k] = -1 - i
				}
			}
			j++
		}
	}
	for k := range m {
		m[k] = -1 - m[k]
	}
	sort.Ints(m)
	return m, d
}
