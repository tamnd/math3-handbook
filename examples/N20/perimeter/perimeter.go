// Package perimeter has the programs of N20, Chapter 6: the length of the
// boundary of a set of pixels, minimum cuts in a network with a maximum flow,
// and sets of least perimeter on a grid.
package perimeter

import "math"

// Pixels returns the number of the pixels of side h whose centers lie in the
// open disc of radius r around a corner of the grid, their area, and the
// length of the boundary of their union.
func Pixels(r, h float64) (count int, area, length float64) {
	columns, m := 0, int(r/h)+2
	for i := -m; i < m; i++ {
		before := count
		for j := -m; j < m; j++ {
			if math.Hypot((float64(i)+0.5)*h, (float64(j)+0.5)*h) < r {
				count++
			}
		}
		if count > before {
			columns++
		}
	}
	return count, float64(count) * h * h, 4 * h * float64(columns)
}

// region mincut

// Pair joins the nodes A and B. A cut between them costs Cap.
type Pair struct{ A, B, Cap int }

// MinCut returns the least cost of a set of nodes that contains all nodes in
// black and none in white, and the smallest set with this cost.
func MinCut(nodes int, pairs []Pair, black, white []bool) (int, []bool) {
	at := make([][]int, nodes) // the pairs at a node: 2k from A to B, 2k+1 back
	free := make([]int, 2*len(pairs))
	for k, p := range pairs {
		at[p.A], at[p.B] = append(at[p.A], 2*k), append(at[p.B], 2*k+1)
		free[2*k], free[2*k+1] = p.Cap, p.Cap
	}
	end := func(e int) int { // the node to which e goes
		if e%2 == 0 {
			return pairs[e/2].B
		}
		return pairs[e/2].A
	}
	for flow := 0; ; {
		seen, from, queue := make([]bool, nodes), make([]int, nodes), []int{}
		for v := range nodes {
			if black[v] {
				seen[v], from[v], queue = true, -1, append(queue, v)
			}
		}
		last := -1
		for i := 0; i < len(queue) && last < 0; i++ {
			for _, e := range at[queue[i]] {
				if w := end(e); free[e] > 0 && !seen[w] {
					seen[w], from[w], queue = true, e, append(queue, w)
					if white[w] {
						last = w
						break
					}
				}
			}
		}
		if last < 0 {
			return flow, seen
		}
		push := math.MaxInt
		for v := last; from[v] >= 0; v = end(from[v] ^ 1) {
			push = min(push, free[from[v]])
		}
		for v := last; from[v] >= 0; v = end(from[v] ^ 1) {
			free[from[v]] -= push
			free[from[v]^1] += push
		}
		flow += push
	}
}

// endregion

// Weights are the costs of a side pair and of a diagonal pair of pixels, for a
// pixel of the side 100000.
type Weights struct{ Side, Diagonal int }

// Four and Eight are the weights for four and for eight neighbors.
var (
	Four  = Weights{100000, 0}
	Eight = Weights{41421, 29289}
)

// Problem is a grid of pixels of the side 1/M that covers the unit disc. The
// pixels with the center in the open disc are free. The data fix the others.
type Problem struct {
	M, N         int // N pixels in a row, M of them on a radius
	Pairs        []Pair
	Black, White []bool
}

// Center returns the center of the pixel v.
func (p *Problem) Center(v int) (x, y float64) {
	f := func(i int) float64 { return (float64(i-p.N/2) + 0.5) / float64(p.M) }
	return f(v % p.N), f(v / p.N)
}

// Disc makes the problem for the unit disc and the data, a set of the plane.
func Disc(m int, w Weights, data func(x, y float64) bool) *Problem {
	n := 2*m + 4
	p := &Problem{M: m, N: n, Black: make([]bool, n*n), White: make([]bool, n*n)}
	for v := range n * n {
		if x, y := p.Center(v); math.Hypot(x, y) >= 1 {
			p.Black[v] = data(x, y)
			p.White[v] = !p.Black[v]
		}
	}
	add := func(v, i, j, cost int) {
		if i < 0 || i >= n || j >= n || cost == 0 {
			return
		}
		u := j*n + i
		if (p.Black[v] || p.White[v]) && (p.Black[u] || p.White[u]) {
			return // both pixels are fixed
		}
		p.Pairs = append(p.Pairs, Pair{v, u, cost})
	}
	for v := range n * n {
		i, j := v%n, v/n
		add(v, i+1, j, w.Side)
		add(v, i, j+1, w.Side)
		add(v, i+1, j+1, w.Diagonal)
		add(v, i-1, j+1, w.Diagonal)
	}
	return p
}

// Solve returns the least length of a cut, the smallest and the largest set
// with this length.
func (p *Problem) Solve() (length float64, small, large []bool) {
	cost, small := MinCut(p.N*p.N, p.Pairs, p.Black, p.White)
	_, large = MinCut(p.N*p.N, p.Pairs, p.White, p.Black)
	for v := range large {
		large[v] = !large[v]
	}
	return float64(cost) / 100000 / float64(p.M), small, large
}
