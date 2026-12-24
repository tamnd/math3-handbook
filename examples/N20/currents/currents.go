// Package currents computes with integral chains on a grid of squares in the
// plane: boundaries, and the flat norm of a 1-chain with a proof that the value
// is the minimum.
package currents

// Chain is a 1-chain on the edges of a grid of W x H squares. X[i][j] is the
// multiplicity of the edge from (i, j) to (i+1, j), and Y[i][j] is that of the
// edge from (i, j) to (i, j+1).
type Chain struct {
	W, H int
	X, Y [][]int
}

// BoundaryOf returns the boundary of the 2-chain with the multiplicity
// b[i][j] on the square (i, j). Each square is oriented counterclockwise.
func BoundaryOf(b [][]int) Chain {
	c := NewChain(len(b), len(b[0]))
	for i := range b {
		for j, z := range b[i] {
			c.X[i][j] += z
			c.Y[i+1][j] += z
			c.X[i][j+1] -= z
			c.Y[i][j] -= z
		}
	}
	return c
}

// NewChain returns the chain 0 on a grid of w x h squares.
func NewChain(w, h int) Chain {
	return Chain{W: w, H: h, X: table(w, h+1), Y: table(w+1, h)}
}

func table(m, n int) [][]int {
	t := make([][]int, m)
	for i := range t {
		t[i] = make([]int, n)
	}
	return t
}

// Boundary returns the multiplicities of the boundary of c at the points
// (i, j) of the grid.
func (c Chain) Boundary() [][]int {
	p := table(c.W+1, c.H+1)
	for i := range c.X {
		for j, z := range c.X[i] {
			p[i+1][j] += z
			p[i][j] -= z
		}
	}
	for i := range c.Y {
		for j, z := range c.Y[i] {
			p[i][j+1] += z
			p[i][j] -= z
		}
	}
	return p
}

// Length is the number of the edges of c, counted with multiplicity.
func (c Chain) Length() int {
	s := 0
	for _, t := range [][][]int{c.X, c.Y} {
		for i := range t {
			for _, z := range t[i] {
				s += abs(z)
			}
		}
	}
	return s
}

func abs(z int) int { return max(z, -z) }

// Arc joins two squares, or a square and the outside. Its flow lies between
// -Cap and Cap, and each unit of the flow earns Gain.
type Arc struct{ From, To, Gain, Cap, Flow int }

// Arcs builds the network for the chain c when each edge has the weight n and
// each square has the weight 1. The first arcs belong to the edges, with the
// square on the left as From. Node W*H is the outside.
func Arcs(c Chain, n int) []Arc {
	square := func(i, j int) int {
		if i < 0 || j < 0 || i >= c.W || j >= c.H {
			return c.W * c.H
		}
		return i*c.H + j
	}
	var a []Arc
	for i := range c.X {
		for j, z := range c.X[i] {
			a = append(a, Arc{From: square(i, j), To: square(i, j-1), Gain: z, Cap: n})
		}
	}
	for i := range c.Y {
		for j, z := range c.Y[i] {
			a = append(a, Arc{From: square(i-1, j), To: square(i, j), Gain: z, Cap: n})
		}
	}
	for k := range c.W * c.H {
		a = append(a, Arc{From: c.W * c.H, To: k, Cap: 1})
	}
	return a
}

// region flat
// Improve looks for a cycle of arcs with room and with positive gain, and
// sends as much flow around it as fits. If there is no such cycle, it returns
// false and potentials p with p[v] >= p[u] + gain for each arc with room.
func Improve(a []Arc, nodes int) (p []int, found bool) {
	p = make([]int, nodes)
	last := make([]int, nodes) // the arc into the node, or its reverse
	for round := 0; ; round++ {
		changed := -1
		for k := range a {
			for _, d := range []int{1, -1} {
				u, v := a[k].From, a[k].To
				if d < 0 {
					u, v = v, u
				}
				if d*a[k].Flow < a[k].Cap && p[u]+d*a[k].Gain > p[v] {
					p[v], last[v], changed = p[u]+d*a[k].Gain, d*(k+1), v
				}
			}
		}
		if changed < 0 {
			return p, false
		}
		if round == nodes {
			push(a, last, changed)
			return nil, true
		}
	}
}

// endregion

// push sends flow around the cycle that is found by going back from node v.
func push(a []Arc, last []int, v int) {
	back := func(v int) (k, d, u int) {
		if last[v] > 0 {
			k = last[v] - 1
			return k, 1, a[k].From
		}
		k = -last[v] - 1
		return k, -1, a[k].To
	}
	for range last {
		_, _, v = back(v)
	}
	room := -1
	for u, first := v, true; first || u != v; first = false {
		k, d, w := back(u)
		if r := a[k].Cap - d*a[k].Flow; room < 0 || r < room {
			room = r
		}
		u = w
	}
	for u, first := v, true; first || u != v; first = false {
		k, d, w := back(u)
		a[k].Flow += d * room
		u = w
	}
}

// Flat returns the minimum of n*Length(c - BoundaryOf(b)) + (sum of |b|) over
// all 2-chains b on the grid of c, a chain b that attains it, and the arcs
// with the flow that proves it. For a grid with the side 1/n the flat norm is
// the value divided by n*n.
func Flat(c Chain, n int) (value int, b [][]int, a []Arc) {
	a = Arcs(c, n)
	nodes := c.W*c.H + 1
	p, found := Improve(a, nodes)
	for found {
		p, found = Improve(a, nodes)
	}
	b = table(c.W, c.H)
	for i := range b {
		for j := range b[i] {
			b[i][j] = p[nodes-1] - p[i*c.H+j]
		}
	}
	for _, e := range a {
		value += e.Gain * e.Flow
	}
	return value, b, a
}

// Minus returns c - d for two chains on the same grid.
func (c Chain) Minus(d Chain) Chain {
	r := NewChain(c.W, c.H)
	for i := range r.X {
		for j := range r.X[i] {
			r.X[i][j] = c.X[i][j] - d.X[i][j]
		}
	}
	for i := range r.Y {
		for j := range r.Y[i] {
			r.Y[i][j] = c.Y[i][j] - d.Y[i][j]
		}
	}
	return r
}
