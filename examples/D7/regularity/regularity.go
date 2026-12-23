// Package regularity has the programs of D7 Chapter 4. It computes densities and energies, tests a pair of vertex sets
// for regularity with the numbers of common neighbors, and refines a partition until almost all pairs pass the test.
package regularity

import (
	"math"
	"math/bits"
)

// Graph is the adjacency matrix of a graph on the vertices 0, ..., n-1. It is symmetric with false on the diagonal.
type Graph [][]bool

// New returns the graph with n vertices and no edge.
func New(n int) Graph {
	g := make(Graph, n)
	for v := range g {
		g[v] = make([]bool, n)
	}
	return g
}

// AddEdge joins u and v. The two vertices must be different.
func (g Graph) AddEdge(u, v int) {
	if u == v {
		panic("regularity: a loop is not an edge")
	}
	g[u][v], g[v][u] = true, true
}

// Half returns the half graph with 2n vertices. The vertices a_1, ..., a_n are 0, ..., n-1, the vertices b_1, ..., b_n
// are n, ..., 2n-1, and a_i is adjacent to b_j when i <= j.
func Half(n int) Graph {
	g := New(2 * n)
	for i := 0; i < n; i++ {
		for j := i; j < n; j++ {
			g.AddEdge(i, n+j)
		}
	}
	return g
}

// Paley returns the Paley graph with n vertices. The number n must be a prime that is 1 modulo 4.
func Paley(n int) Graph {
	g := New(n)
	for x := 0; x < n; x++ {
		for r := 1; r < n; r++ {
			g[x][(x+r*r)%n] = true
		}
	}
	return g
}

// Rand is a small random number generator (splitmix64). The programs for the figures use the same one.
type Rand uint64

// Float returns the next random number in [0, 1).
func (r *Rand) Float() float64 {
	*r += 0x9e3779b97f4a7c15
	z := uint64(*r)
	z = (z ^ z>>30) * 0xbf58476d1ce4e5b9
	z = (z ^ z>>27) * 0x94d049bb133111eb
	z ^= z >> 31
	return float64(z>>11) / (1 << 53)
}

// Hidden returns a random graph with len(p) groups of the given size. Vertex v belongs to the group group[v], and a
// vertex of group i is adjacent to a vertex of group j with probability p[i][j]. The groups are in random order.
func Hidden(p [][]float64, size int, seed uint64) (g Graph, group []int) {
	r := Rand(seed)
	n := len(p) * size
	group = make([]int, n)
	for v := range group {
		group[v] = v / size
	}
	for v := n - 1; v > 0; v-- {
		w := int(r.Float() * float64(v+1))
		group[v], group[w] = group[w], group[v]
	}
	g = New(n)
	for u := range g {
		for v := u + 1; v < n; v++ {
			if r.Float() < p[group[u]][group[v]] {
				g.AddEdge(u, v)
			}
		}
	}
	return g, group
}

// Edges returns e(A, B), the number of pairs (a, b) with a in A and b in B that are edges.
func (g Graph) Edges(as, bs []int) int {
	sum := 0
	for _, a := range as {
		for _, b := range bs {
			if g[a][b] {
				sum++
			}
		}
	}
	return sum
}

// Density returns the edge density d(A, B) of two nonempty sets.
func (g Graph) Density(as, bs []int) float64 {
	return float64(g.Edges(as, bs)) / float64(len(as)*len(bs))
}

// Energy returns the energy of a partition of the vertex set.
func (g Graph) Energy(parts [][]int) float64 {
	// region energy
	q, n := 0.0, float64(len(g))
	for _, a := range parts {
		for _, b := range parts {
			d := g.Density(a, b)
			q += d * d * float64(len(a)) / n * float64(len(b)) / n
		}
	}
	// endregion
	return q
}

// Common returns the numbers of common neighbors in B of all pairs of vertices of A.
func (g Graph) Common(as, bs []int) [][]int {
	row := make([][]uint64, len(as)) // bit k of row i is 1 when as[i] and bs[k] are adjacent
	for i, a := range as {
		row[i] = make([]uint64, (len(bs)+63)/64)
		for k, b := range bs {
			if g[a][b] {
				row[i][k/64] |= 1 << (k % 64)
			}
		}
	}
	c := make([][]int, len(as))
	for i := range as {
		c[i] = make([]int, len(as))
		for j := range as {
			for k, w := range row[i] {
				c[i][j] += bits.OnesCount64(w & row[j][k])
			}
		}
	}
	return c
}

// ClosedWalks returns the number of closed walks of length 4: the sum of the squares of the numbers of common neighbors.
func (g Graph) ClosedWalks() int {
	all := make([]int, len(g))
	for v := range all {
		all[v] = v
	}
	sum := 0
	for _, row := range g.Common(all, all) {
		for _, c := range row {
			sum += c * c
		}
	}
	return sum
}

// Deviation returns sigma(A, B), the sum of |c(a, a') - d(A, B)^2 |B|| over all pairs of vertices of A.
func (g Graph) Deviation(as, bs []int) float64 {
	d := g.Density(as, bs)
	sum := 0.0
	for _, row := range g.Common(as, bs) {
		for _, c := range row {
			sum += math.Abs(float64(c) - d*d*float64(len(bs)))
		}
	}
	return sum
}

// Gain returns |X| |Y| (d(X, Y) - d)^2, the growth of the sum of squares when X and Y are cut out of a pair of density d.
func (g Graph) Gain(xs, ys []int, d float64) float64 {
	if len(xs) == 0 || len(ys) == 0 {
		return 0
	}
	t := g.Density(xs, ys) - d
	return float64(len(xs)*len(ys)) * t * t
}

// Witness is the test of prop:szrl-codegree-test. It returns ok = true if the sum of the deviations is at most
// eta |A|^2 |B|. Otherwise it returns the sets X and Y with the largest gain among the candidates of the proof.
func (g Graph) Witness(as, bs []int, eta float64) (xs, ys []int, ok bool) {
	if g.Deviation(as, bs) <= eta*float64(len(as)*len(as)*len(bs)) {
		return nil, nil, true
	}
	d, b, best := g.Density(as, bs), float64(len(bs)), 0.0
	try := func(x, y []int) {
		if t := g.Gain(x, y, d); t > best {
			best, xs, ys = t, x, y
		}
	}
	// region test
	var more, less []int // vertices with a degree that is too large or too small
	for _, a := range as {
		if t := g.Density([]int{a}, bs) - d; t > eta/8 {
			more = append(more, a)
		} else if t < -eta/8 {
			less = append(less, a)
		}
	}
	try(more, bs)
	try(less, bs)
	for i, row := range g.Common(as, bs) {
		var near, up, down []int // the neighbors of as[i], and the vertices with too many or too few of them
		for _, y := range bs {
			if g[as[i]][y] {
				near = append(near, y)
			}
		}
		for j, c := range row {
			if t := float64(c) - d*d*b; t > eta*b/4 {
				up = append(up, as[j])
			} else if t < -eta*b/4 {
				down = append(down, as[j])
			}
		}
		try(up, near)
		try(down, near)
	}
	// endregion
	return xs, ys, false
}

// cut splits each part into its intersection with s and the rest, and leaves out empty sets.
func cut(parts [][]int, s []int) [][]int {
	in := map[int]bool{}
	for _, v := range s {
		in[v] = true
	}
	var out [][]int
	for _, p := range parts {
		var yes, no []int
		for _, v := range p {
			if in[v] {
				yes = append(yes, v)
			} else {
				no = append(no, v)
			}
		}
		for _, q := range [][]int{yes, no} {
			if len(q) > 0 {
				out = append(out, q)
			}
		}
	}
	return out
}

// cutPart splits the part with the number i by the set s and leaves the other parts as they are.
func cutPart(parts [][][]int, i int, s []int) { parts[i] = cut(parts[i], s) }

func flatten(cells [][][]int) (out [][]int) {
	for _, c := range cells {
		out = append(out, c...)
	}
	return out
}

// Step runs one round of alg:szrl-partition. It returns the same partition and done = true if the pairs that fail the
// test have a total weight of at most eps n^2.
func (g Graph) Step(parts [][]int, eps, eta float64) (next [][]int, done bool) {
	// region step
	cells := make([][][]int, len(parts))
	for i := range parts {
		cells[i] = [][]int{parts[i]}
	}
	weight, n := 0, len(g)
	for i, a := range parts {
		for j, b := range parts[:i+1] {
			x, y, ok := g.Witness(a, b, eta)
			if ok {
				continue
			}
			weight += len(a) * len(b)
			if i != j {
				weight += len(a) * len(b) // the pair (b, a) counts too
			}
			cutPart(cells, i, x)
			cutPart(cells, j, y)
		}
	}
	if float64(weight) <= eps*float64(n*n) {
		return parts, true
	}
	return flatten(cells), false
	// endregion
}

// Partition runs alg:szrl-partition from the partition with one part. It returns all partitions on the way.
func (g Graph) Partition(eps, eta float64) (steps [][][]int) {
	all := make([]int, len(g))
	for v := range all {
		all[v] = v
	}
	parts, done := [][]int{all}, false
	for !done {
		steps = append(steps, parts)
		parts, done = g.Step(parts, eps, eta)
	}
	return steps
}

// Greedy is a slow form of Step: it cuts only the two parts of the pair whose witness has the largest gain.
func (g Graph) Greedy(parts [][]int, eta float64) (next [][]int, done bool) {
	best, bi, bj := 0.0, -1, -1
	var bx, by []int
	for i, a := range parts {
		for j, b := range parts[:i+1] {
			x, y, ok := g.Witness(a, b, eta)
			if ok {
				continue
			}
			t := g.Gain(x, y, g.Density(a, b))
			if i != j {
				t *= 2
			}
			if t > best {
				best, bi, bj, bx, by = t, i, j, x, y
			}
		}
	}
	if bi < 0 {
		return parts, true
	}
	cells := make([][][]int, len(parts))
	for i := range parts {
		cells[i] = [][]int{parts[i]}
	}
	cutPart(cells, bi, bx)
	cutPart(cells, bj, by)
	return flatten(cells), false
}
