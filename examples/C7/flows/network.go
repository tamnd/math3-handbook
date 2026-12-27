// Package flows has the programs of Chapter 4 of C7: the algorithm of push and relabel and, for comparison, the
// algorithm of Dinitz; two algorithms for flows of minimum cost; the tree of Gomory and Hu; and two algorithms for the
// smallest cut of a graph. The functions of check.go verify the answers. They share only CutValue with the algorithms.
package flows

import "slices"

// Infinite is a capacity that no flow of the examples reaches.
const Infinite = 1 << 40

// Arc is an arc from the vertex From to the vertex To. Loops and parallel arcs are allowed.
type Arc struct {
	From, To  int
	Cap, Cost int
}

// Network has the vertices 0, …, N−1.
type Network struct {
	N    int
	Arcs []Arc
}

// Residual is the residual network of a flow. The arc i of the network gives two residual arcs: 2i runs along the arc,
// and 2i+1 runs against it. Room is what each residual arc can still take.
type Residual struct {
	Net  Network
	Room []int
	Out  [][]int // Out[v] lists the residual arcs that start in v, also those without room
	Seen int     // the number of times that an algorithm looked at a residual arc
}

// NewResidual returns the residual network of the flow 0.
func NewResidual(d Network) *Residual {
	r := &Residual{Net: d, Room: make([]int, 2*len(d.Arcs)), Out: make([][]int, d.N)}
	for i, a := range d.Arcs {
		r.Room[2*i] = a.Cap
		r.Out[a.From] = append(r.Out[a.From], 2*i)
		r.Out[a.To] = append(r.Out[a.To], 2*i+1)
	}
	return r
}

// Ends returns the start and the end of the residual arc e.
func (r *Residual) Ends(e int) (v, w int) {
	a := r.Net.Arcs[e/2]
	if e%2 == 0 {
		return a.From, a.To
	}
	return a.To, a.From
}

// Cost returns the cost of the residual arc e: against an arc it is the negative cost.
func (r *Residual) Cost(e int) int {
	if e%2 == 0 {
		return r.Net.Arcs[e/2].Cost
	}
	return -r.Net.Arcs[e/2].Cost
}

// Push sends the amount x along the residual arc e.
func (r *Residual) Push(e, x int) {
	r.Room[e] -= x
	r.Room[e^1] += x
}

// Flow returns the flow on each arc of the network.
func (r *Residual) Flow() []int {
	f := make([]int, len(r.Net.Arcs))
	for i := range f {
		f[i] = r.Room[2*i+1]
	}
	return f
}

// Reach returns the set of the vertices that s reaches along residual arcs with room.
func (r *Residual) Reach(s int) []bool {
	in := make([]bool, r.Net.N)
	in[s] = true
	for stack := []int{s}; len(stack) > 0; {
		v := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, e := range r.Out[v] {
			if _, w := r.Ends(e); r.Room[e] > 0 && !in[w] {
				in[w] = true
				stack = append(stack, w)
			}
		}
	}
	return in
}

// Edge is an edge between the vertices U and V of a graph.
type Edge struct {
	U, V int
	Cap  int
}

// TwoWays returns the network with two arcs for each edge, one in each direction, each with the capacity of the edge.
func TwoWays(n int, edges []Edge) Network {
	d := Network{N: n}
	for _, e := range edges {
		d.Arcs = append(d.Arcs, Arc{e.U, e.V, e.Cap, 0}, Arc{e.V, e.U, e.Cap, 0})
	}
	return d
}

// Members lists the vertices of a set.
func Members(in []bool) []int {
	var u []int
	for v, yes := range in {
		if yes {
			u = append(u, v)
		}
	}
	return u
}

// set returns the set with the given vertices, as a list of n truth values.
func set(n int, u ...int) []bool {
	in := make([]bool, n)
	for v := range in {
		in[v] = slices.Contains(u, v)
	}
	return in
}
