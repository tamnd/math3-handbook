package morse

import "slices"

// Face is a cell on the boundary of another cell, with its incidence number.
type Face struct{ Cell, Sign int }

// Complex is a cell complex of dimension 2 made of vertices, edges and
// squares. Dim holds the dimension of each cell, and Bd its boundary. The
// vertices are the first cells.
type Complex struct {
	Dim []int
	Bd  [][]Face
}

// FromSquares builds the complex of n vertices and the given squares. Each
// square lists its corners in cyclic order.
func FromSquares(n int, squares [][4]int) *Complex {
	k := &Complex{Dim: make([]int, n), Bd: make([][]Face, n)}
	edge := map[[2]int]int{}
	for _, q := range squares {
		var bd []Face
		for i, a := range q {
			b, sign := q[(i+1)%4], 1
			if a > b {
				a, b, sign = b, a, -1
			}
			e, ok := edge[[2]int{a, b}]
			if !ok {
				e = len(k.Dim)
				edge[[2]int{a, b}] = e
				k.Dim = append(k.Dim, 1)
				k.Bd = append(k.Bd, []Face{{b, 1}, {a, -1}})
			}
			bd = append(bd, Face{e, sign})
		}
		k.Dim = append(k.Dim, 2)
		k.Bd = append(k.Bd, bd)
	}
	return k
}

// Torus returns the grid of m times n squares on the torus, for m, n >= 3.
// If flip is true, the last row is glued with a reflection, and the surface
// is a Klein bottle.
func Torus(m, n int, flip bool) *Complex {
	at := func(i, j int) int {
		if i == m {
			i = 0
			if flip {
				j = 2*n - j
			}
		}
		return i*n + j%n
	}
	var squares [][4]int
	for i := range m {
		for j := range n {
			squares = append(squares, [4]int{at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1)})
		}
	}
	return FromSquares(m*n, squares)
}

// Box returns the surface of a box of a*b*c unit cubes, a sphere, and the
// coordinates of its vertices.
func Box(size [3]int) (*Complex, [][3]int) {
	id := map[[3]int]int{}
	var points [][3]int
	at := func(p [3]int) int {
		v, ok := id[p]
		if !ok {
			v = len(points)
			id[p] = v
			points = append(points, p)
		}
		return v
	}
	var squares [][4]int
	for d := range 3 {
		s, t := (d+1)%3, (d+2)%3
		for _, side := range [2]int{0, size[d]} {
			for i := range size[s] {
				for j := range size[t] {
					var q [4]int
					for c, o := range [4][2]int{{0, 0}, {1, 0}, {1, 1}, {0, 1}} {
						var p [3]int
						p[d], p[s], p[t] = side, i+o[0], j+o[1]
						q[c] = at(p)
					}
					squares = append(squares, q)
				}
			}
		}
	}
	return FromSquares(len(points), squares), points
}

// region gradient

// Gradient returns a discrete gradient for the values h of the vertices,
// which must be different. The entry pair[s] is the partner of the cell s,
// or -1 if s is critical.
func (k *Complex) Gradient(h []float64) (pair []int) {
	top := make([]int, len(k.Dim)) // the highest vertex of each cell
	edges := make([][]int, len(h)) // the edges and squares by highest vertex
	squares := make([][]int, len(h))
	for s, d := range k.Dim {
		pair = append(pair, -1)
		if d == 0 {
			top[s] = s
			continue
		}
		top[s] = top[k.Bd[s][0].Cell]
		for _, f := range k.Bd[s] {
			if v := top[f.Cell]; h[v] > h[top[s]] {
				top[s] = v
			}
		}
		if d == 1 {
			edges[top[s]] = append(edges[top[s]], s)
		} else {
			squares[top[s]] = append(squares[top[s]], s)
		}
	}
	low := func(e int) float64 { return min(h[k.Bd[e][0].Cell], h[k.Bd[e][1].Cell]) }
	for v, star := range edges {
		slices.SortFunc(star, func(d, e int) int {
			if low(d) < low(e) {
				return -1
			}
			return 1
		})
		done := map[int]bool{}
		for i, e := range star {
			if done[e] {
				continue
			}
			done[e] = true
			if i == 0 { // the steepest edge; the others are critical
				pair[v], pair[e] = e, v
			}
			for again := true; again; {
				again = false
				for _, s := range squares[v] {
					if pair[s] >= 0 {
						continue
					}
					var free []int
					for _, f := range k.Bd[s] {
						if top[f.Cell] == v && !done[f.Cell] {
							free = append(free, f.Cell)
						}
					}
					if len(free) == 1 {
						done[free[0]], again = true, true
						pair[s], pair[free[0]] = free[0], s
					}
				}
			}
		}
	}
	return pair
}

// endregion

// Critical returns the critical cells of each dimension.
func (k *Complex) Critical(pair []int) (c [3][]int) {
	for s, d := range k.Dim {
		if pair[s] < 0 {
			c[d] = append(c[d], s)
		}
	}
	return
}

// Acyclic reports whether the matching has no closed path.
func (k *Complex) Acyclic(pair []int) bool {
	state := make([]int, len(k.Dim)) // 1: on the present path, 2: finished
	var visit func(t int) bool
	visit = func(t int) bool {
		state[t] = 1
		for _, f := range k.Bd[pair[t]] {
			u := f.Cell
			if u == t || pair[u] < 0 || k.Dim[pair[u]] < k.Dim[u] {
				continue
			}
			if state[u] == 1 || state[u] == 0 && !visit(u) {
				return false
			}
		}
		state[t] = 2
		return true
	}
	for t, s := range pair {
		if s >= 0 && k.Dim[s] > k.Dim[t] && state[t] == 0 && !visit(t) {
			return false
		}
	}
	return true
}

// region boundary

// Boundary returns the boundary of the critical cell s in the complex of the
// critical cells: the signed numbers of paths to each critical cell.
func (k *Complex) Boundary(pair []int, s int) map[int]int {
	chain := map[int]int{} // the coefficients that wait
	var queue []int
	push := func(cell, times int) {
		for _, f := range k.Bd[cell] {
			chain[f.Cell] += times * f.Sign
			queue = append(queue, f.Cell)
		}
	}
	push(s, 1)
	for len(queue) > 0 {
		t := queue[0]
		queue = queue[1:]
		c, up := chain[t], pair[t]
		if c == 0 || up < 0 {
			continue
		}
		if k.Dim[up] < k.Dim[t] {
			delete(chain, t) // t is the upper cell of a pair
			continue
		}
		for _, f := range k.Bd[up] {
			if f.Cell == t {
				push(up, -c*f.Sign) // now the coefficient of t is 0
				break
			}
		}
	}
	for t, c := range chain {
		if c == 0 {
			delete(chain, t)
		}
	}
	return chain
}

// endregion

// Betti returns the dimensions of the homology over the field with p
// elements, computed from the critical cells.
func (k *Complex) Betti(pair []int, p int) (b [3]int) {
	c := k.Critical(pair)
	var rank [4]int
	for d := 1; d <= 2; d++ {
		var rows [][]int
		for _, s := range c[d] {
			bd := k.Boundary(pair, s)
			row := make([]int, len(c[d-1]))
			for i, t := range c[d-1] {
				row[i] = ((bd[t] % p) + p) % p
			}
			rows = append(rows, row)
		}
		rank[d] = rankMod(rows, p)
	}
	for d := range 3 {
		b[d] = len(c[d]) - rank[d] - rank[d+1]
	}
	return
}

// rankMod returns the rank of a matrix over the field with p elements.
func rankMod(m [][]int, p int) int {
	r := 0
	for col := 0; len(m) > 0 && col < len(m[0]) && r < len(m); col++ {
		i := r
		for i < len(m) && m[i][col] == 0 {
			i++
		}
		if i == len(m) {
			continue
		}
		m[r], m[i] = m[i], m[r]
		inv := 1
		for e, x := p-2, m[r][col]; e > 0; e >>= 1 {
			if e&1 == 1 {
				inv = inv * x % p
			}
			x = x * x % p
		}
		for i := r + 1; i < len(m); i++ {
			q := m[i][col] * inv % p
			for j := range m[i] {
				m[i][j] = ((m[i][j]-q*m[r][j])%p + p) % p
			}
		}
		r++
	}
	return r
}
