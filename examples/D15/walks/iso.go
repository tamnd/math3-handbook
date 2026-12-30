package walks

import "sort"

// small is a graph on at most 8 vertices, stored as bit rows: bit j of adj[i] is set when ij is an edge.
type small struct {
	n   int
	adj [8]uint16
}

func pairBit(i, j int) uint64 {
	if i > j {
		i, j = j, i
	}
	return 1 << uint(j*(j-1)/2+i)
}

// code returns the edge set of s after the relabelling v -> p[v], as a bit word.
func (s small) code(p []int) uint64 {
	var c uint64
	for i := 0; i < s.n; i++ {
		for j := i + 1; j < s.n; j++ {
			if s.adj[i]>>uint(j)&1 == 1 {
				c |= pairBit(p[i], p[j])
			}
		}
	}
	return c
}

// cells sorts the vertices by colour refinement: the colour starts as the degree and is then refined by the
// multiset of the colours of the neighbours, until the number of colours stops growing. The order of the colours
// depends only on the graph up to isomorphism.
func (s small) cells() [][]int {
	col := make([]int, s.n)
	for i := 0; i < s.n; i++ {
		for j := 0; j < s.n; j++ {
			col[i] += int(s.adj[i] >> uint(j) & 1)
		}
	}
	count := -1
	for {
		sig := make([][]int, s.n)
		for i := 0; i < s.n; i++ {
			var nb []int
			for j := 0; j < s.n; j++ {
				if s.adj[i]>>uint(j)&1 == 1 {
					nb = append(nb, col[j])
				}
			}
			sort.Ints(nb)
			sig[i] = append([]int{col[i]}, nb...)
		}
		keys := make([]string, s.n)
		for i := range sig {
			b := make([]byte, len(sig[i]))
			for k, x := range sig[i] {
				b[k] = byte(x)
			}
			keys[i] = string(b)
		}
		uniq := append([]string(nil), keys...)
		sort.Strings(uniq)
		rank := map[string]int{}
		for _, k := range uniq {
			if _, ok := rank[k]; !ok {
				rank[k] = len(rank)
			}
		}
		for i := range col {
			col[i] = rank[keys[i]]
		}
		if len(rank) == count {
			break
		}
		count = len(rank)
	}
	cs := make([][]int, count)
	for v, c := range col {
		cs[c] = append(cs[c], v)
	}
	return cs
}

// canon returns the least code over the relabellings that put the cells, in their order, on consecutive labels.
func (s small) canon() uint64 {
	cs := s.cells()
	p := make([]int, s.n)
	best := ^uint64(0)
	var rec func(c, k, base int, used []bool)
	rec = func(c, k, base int, used []bool) {
		if c == len(cs) {
			if x := s.code(p); x < best {
				best = x
			}
			return
		}
		if k == len(cs[c]) {
			var fresh []bool
			if c+1 < len(cs) {
				fresh = make([]bool, len(cs[c+1]))
			}
			rec(c+1, 0, base+len(cs[c]), fresh)
			return
		}
		for i, v := range cs[c] {
			if !used[i] {
				used[i] = true
				p[v] = base + k
				rec(c, k+1, base, used)
				used[i] = false
			}
		}
	}
	rec(0, 0, 0, make([]bool, len(cs[0])))
	return best
}

func fromCode(n int, c uint64) small {
	s := small{n: n}
	for j := 1; j < n; j++ {
		for i := 0; i < j; i++ {
			if c&pairBit(i, j) != 0 {
				s.adj[i] |= 1 << uint(j)
				s.adj[j] |= 1 << uint(i)
			}
		}
	}
	return s
}

func (s small) graph() *Graph {
	g := NewGraph(s.n, nil)
	for i := 0; i < s.n; i++ {
		for j := i + 1; j < s.n; j++ {
			if s.adj[i]>>uint(j)&1 == 1 {
				g.AddEdge(i, j)
			}
		}
	}
	return g
}

// Canon returns a code of g that two graphs on at most 8 vertices share exactly when they are isomorphic.
func Canon(g *Graph) uint64 {
	s := small{n: g.N}
	for _, e := range g.Edges() {
		s.adj[e[0]] |= 1 << uint(e[1])
		s.adj[e[1]] |= 1 << uint(e[0])
	}
	return s.canon()
}

// Graphs returns one graph from each isomorphism class of graphs on n vertices, 1 <= n <= 8. Each graph on k
// vertices comes from a graph on k - 1 vertices and a new vertex with any set of neighbours, so the classes on k
// vertices are the codes of these graphs.
func Graphs(n int) []*Graph {
	level := []uint64{0}
	for k := 2; k <= n; k++ {
		seen := map[uint64]bool{}
		var next []uint64
		for _, c := range level {
			s := fromCode(k-1, c)
			s.n = k
			for nb := 0; nb < 1<<(k-1); nb++ {
				t := s
				t.adj[k-1] = uint16(nb)
				for i := 0; i < k-1; i++ {
					if nb>>uint(i)&1 == 1 {
						t.adj[i] |= 1 << uint(k-1)
					}
				}
				x := t.canon()
				if !seen[x] {
					seen[x] = true
					next = append(next, x)
				}
			}
		}
		sort.Slice(next, func(i, j int) bool { return next[i] < next[j] })
		level = next
	}
	out := make([]*Graph, len(level))
	for i, c := range level {
		out[i] = fromCode(n, c).graph()
	}
	return out
}

// ConnectedGraphs returns the connected graphs of Graphs(n).
func ConnectedGraphs(n int) []*Graph {
	var out []*Graph
	for _, g := range Graphs(n) {
		if g.Connected() {
			out = append(out, g)
		}
	}
	return out
}
