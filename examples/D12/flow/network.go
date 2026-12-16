// Package flow holds the algorithms of Chapter 9 of D12: the Ford-Fulkerson method,
// the Edmonds-Karp algorithm, the minimum cut, bipartite matching by flows and Dinitz's algorithm.
package flow

// region network
// Arc is an arc of the residual network, with its capacity and its flow.
type Arc struct {
	From, To  int
	Cap, Flow int
}

// Network is a flow network on the vertices 0, ..., n-1. The arcs come in pairs: arc 2k
// is an arc of the network, and arc 2k+1 is its reverse, with capacity 0. A push of d
// along one arc of a pair adds -d to the flow of the other, so the flow of arc 2k+1 is
// always minus the flow of arc 2k. The residual capacity of arc i is Cap - Flow.
type Network struct {
	Arcs []Arc
	Out  [][]int // the indices of the arcs that leave each vertex, reverse arcs included
}

// endregion network

// New returns a network with n vertices and no arcs.
func New(n int) *Network { return &Network{Out: make([][]int, n)} }

// N returns the number of vertices.
func (g *Network) N() int { return len(g.Out) }

// AddArc adds the arc (u, v) with capacity c and returns its index.
func (g *Network) AddArc(u, v, c int) int {
	i := len(g.Arcs)
	g.Arcs = append(g.Arcs, Arc{u, v, c, 0}, Arc{v, u, 0, 0})
	g.Out[u] = append(g.Out[u], i)
	g.Out[v] = append(g.Out[v], i+1)
	return i
}

func (g *Network) residual(i int) int { return g.Arcs[i].Cap - g.Arcs[i].Flow }

func (g *Network) push(i, d int) {
	g.Arcs[i].Flow += d
	g.Arcs[i^1].Flow -= d
}

// Reset sets the flow on all arcs to 0.
func (g *Network) Reset() {
	for i := range g.Arcs {
		g.Arcs[i].Flow = 0
	}
}

// Value returns the flow out of s minus the flow into s, over the arcs of the network.
func (g *Network) Value(s int) int {
	v := 0
	for i := 0; i < len(g.Arcs); i += 2 {
		a := g.Arcs[i]
		if a.From == s {
			v += a.Flow
		}
		if a.To == s {
			v -= a.Flow
		}
	}
	return v
}

// Distances returns the distance from s to each vertex in the residual network,
// by breadth-first search over the arcs with positive residual capacity, and -1
// for the vertices that s does not reach.
func (g *Network) Distances(s int) []int {
	dist := make([]int, g.N())
	for i := range dist {
		dist[i] = -1
	}
	dist[s] = 0
	queue := []int{s}
	for len(queue) > 0 {
		u := queue[0]
		queue = queue[1:]
		for _, i := range g.Out[u] {
			if a := g.Arcs[i]; a.Cap > a.Flow && dist[a.To] < 0 {
				dist[a.To] = dist[u] + 1
				queue = append(queue, a.To)
			}
		}
	}
	return dist
}
