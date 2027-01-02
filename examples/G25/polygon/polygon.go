// Package polygon has the programs of G25 Chapter 8. It computes distances, the diameter and the girth of the
// incidence graph of a geometry, and it makes the generalized polygons of the chapter: the quadrangle of the pairs
// of a set of six elements, the grids, the classical quadrangles of the forms, the quadrangles of a hyperoval, the
// stages of a free polygon, and the split Cayley hexagon of the split octonions over a small finite field.
package polygon

import (
	"fmt"
	"slices"
)

// Field is a finite field with Q elements, where Q = P or Q = P*P for a prime P. The elements are the numbers
// 0, ..., Q-1. If Q = P*P, the number a + P*b stands for a + b*t, where t is a root of a fixed irreducible polynomial.
// The type is a copy of the one in examples/G25/polar.
type Field struct {
	Q, P     int
	add, mul [][]int
	neg, inv []int
}

// square gives c0 and c1 with t*t = c0 + c1*t for the fields with P*P elements.
var square = map[int][2]int{4: {1, 1}, 9: {2, 0}}

// NewField makes the field with q elements, for q = 2, 3, 4, 5, 7, 9.
func NewField(q int) Field {
	p := q
	c, ok := square[q]
	if ok {
		p = isqrt(q)
	} else if !slices.Contains([]int{2, 3, 5, 7}, q) {
		panic(fmt.Sprintf("polygon: no field with %d elements here", q))
	}
	f := Field{Q: q, P: p, add: grid(q, q), mul: grid(q, q), neg: make([]int, q), inv: make([]int, q)}
	for x := range q {
		for y := range q {
			a, b, u, v := x%p, x/p, y%p, y/p
			f.add[x][y] = (a+u)%p + p*((b+v)%p)
			f.mul[x][y] = (a*u+b*v*c[0])%p + p*((a*v+b*u+b*v*c[1])%p)
		}
	}
	for x := range q {
		for y := range q {
			if f.add[x][y] == 0 {
				f.neg[x] = y
			}
			if f.mul[x][y] == 1 {
				f.inv[x] = y
			}
		}
	}
	return f
}

func grid(n, m int) [][]int {
	t := make([][]int, n)
	for i := range t {
		t[i] = make([]int, m)
	}
	return t
}

func isqrt(n int) int {
	r := 0
	for (r+1)*(r+1) <= n {
		r++
	}
	return r
}

// Add, Mul, Neg, Sub and Inv are the operations of the field.
func (f Field) Add(x, y int) int { return f.add[x][y] }
func (f Field) Mul(x, y int) int { return f.mul[x][y] }
func (f Field) Neg(x int) int    { return f.neg[x] }
func (f Field) Sub(x, y int) int { return f.add[x][f.neg[y]] }
func (f Field) Inv(x int) int    { return f.inv[x] }

// Sigma is the map x -> x^r, where r*r = Q. It is the automorphism of order 2 of a field with a square number of
// elements.
func (f Field) Sigma(x int) int {
	y := 1
	for range isqrt(f.Q) {
		y = f.Mul(y, x)
	}
	return y
}

// Geometry is a set of points 0, ..., Points-1 with lines; each line is the sorted list of its points.
type Geometry struct {
	Points int
	Lines  [][]int
}

// Graph is a graph on the vertices 0, ..., len(g)-1, given by the lists of neighbours.
type Graph [][]int

// Graph returns the incidence graph of g. The vertex p < g.Points is the point p, and the vertex g.Points+j is the
// line j.
func (g Geometry) Graph() Graph {
	a := make(Graph, g.Points+len(g.Lines))
	for j, l := range g.Lines {
		for _, p := range l {
			a[p] = append(a[p], g.Points+j)
			a[g.Points+j] = append(a[g.Points+j], p)
		}
	}
	return a
}

// Dual returns the dual geometry: the lines of g are its points, and the points of g are its lines.
func (g Geometry) Dual() Geometry {
	lines := make([][]int, g.Points)
	for j, l := range g.Lines {
		for _, p := range l {
			lines[p] = append(lines[p], j)
		}
	}
	return Geometry{Points: len(g.Lines), Lines: lines}
}

// Order returns s and t if each line has s+1 points and each point is on t+1 lines.
func (g Geometry) Order() (s, t int, ok bool) {
	if g.Points == 0 || len(g.Lines) == 0 {
		return 0, 0, false
	}
	deg := make([]int, g.Points)
	for _, l := range g.Lines {
		if len(l) != len(g.Lines[0]) {
			return 0, 0, false
		}
		for _, p := range l {
			deg[p]++
		}
	}
	for _, d := range deg {
		if d != deg[0] {
			return 0, 0, false
		}
	}
	return len(g.Lines[0]) - 1, deg[0] - 1, true
}

// region girth
// Dist returns the distances from the vertex v; the value -1 means that a vertex cannot be reached.
func (a Graph) Dist(v int) []int {
	d := make([]int, len(a))
	for i := range d {
		d[i] = -1
	}
	d[v] = 0
	queue := []int{v}
	for len(queue) > 0 {
		u := queue[0]
		queue = queue[1:]
		for _, w := range a[u] {
			if d[w] < 0 {
				d[w] = d[u] + 1
				queue = append(queue, w)
			}
		}
	}
	return d
}

// Layers returns the number of vertices at distance 0, 1, 2, ... from v.
func (a Graph) Layers(v int) []int {
	var c []int
	for _, x := range a.Dist(v) {
		for x >= len(c) {
			c = append(c, 0)
		}
		if x >= 0 {
			c[x]++
		}
	}
	return c
}

// Diameter returns the largest distance between two vertices, or -1 if the graph is not connected.
func (a Graph) Diameter() int {
	m := 0
	for v := range a {
		for _, x := range a.Dist(v) {
			if x < 0 {
				return -1
			}
			m = max(m, x)
		}
	}
	return m
}

// Girth returns the length of a shortest cycle, or 0 if the graph has no cycle. From each root it takes a tree of
// shortest paths. An edge uw outside the tree closes a walk of length d(u) + d(w) + 1 that contains a cycle, and for
// a root on a shortest cycle the smallest such number is the length of that cycle.
func (a Graph) Girth() int {
	best := 0
	for v := range a {
		d := make([]int, len(a))
		parent := make([]int, len(a))
		for i := range d {
			d[i], parent[i] = -1, -1
		}
		d[v] = 0
		queue := []int{v}
		for len(queue) > 0 {
			u := queue[0]
			queue = queue[1:]
			for _, w := range a[u] {
				if d[w] < 0 {
					d[w], parent[w] = d[u]+1, u
					queue = append(queue, w)
				} else if w != parent[u] && u != parent[w] {
					if c := d[u] + d[w] + 1; best == 0 || c < best {
						best = c
					}
				}
			}
		}
	}
	return best
}

// endregion

// Degrees returns the smallest and the largest number of neighbours of a vertex.
func (a Graph) Degrees() (lo, hi int) {
	lo = len(a)
	for _, n := range a {
		lo, hi = min(lo, len(n)), max(hi, len(n))
	}
	return lo, hi
}

// Bipartite says that the vertices split into two classes such that each edge joins the two classes.
func (a Graph) Bipartite() bool {
	side := make([]int, len(a))
	for v := range a {
		if side[v] != 0 {
			continue
		}
		side[v] = 1
		stack := []int{v}
		for len(stack) > 0 {
			u := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for _, w := range a[u] {
				if side[w] == 0 {
					side[w] = -side[u]
					stack = append(stack, w)
				} else if side[w] == side[u] {
					return false
				}
			}
		}
	}
	return true
}

// region polygon
// Weak says that g is a weak generalized n-gon: its incidence graph is connected with diameter n and girth 2n, and
// each vertex has at least two neighbours.
func (g Geometry) Weak(n int) bool {
	a := g.Graph()
	lo, _ := a.Degrees()
	return lo >= 2 && a.Diameter() == n && a.Girth() == 2*n
}

// Thick says that g is a generalized n-gon: a weak generalized n-gon in which each vertex has at least three
// neighbours.
func (g Geometry) Thick(n int) bool {
	lo, _ := g.Graph().Degrees()
	return lo >= 3 && g.Weak(n)
}

// endregion

// Pairs returns the quadrangle of Section 8.1: the points are the 15 pairs {i, j} of elements of {0, ..., 5}, and
// the lines are the 15 ways to split the six elements into three pairs. It also returns the pairs.
func Pairs() (Geometry, [][2]int) {
	var pairs [][2]int
	index := map[[2]int]int{}
	for i := range 6 {
		for j := i + 1; j < 6; j++ {
			index[[2]int{i, j}] = len(pairs)
			pairs = append(pairs, [2]int{i, j})
		}
	}
	var lines [][]int
	for _, p := range pairs {
		if p[0] != 0 {
			continue
		}
		// the pair {0, j}, then the smallest element left with each possible partner
		rest := []int{}
		for k := 1; k < 6; k++ {
			if k != p[1] {
				rest = append(rest, k)
			}
		}
		a := rest[0]
		for _, b := range rest[1:] {
			var cd []int
			for _, k := range rest[1:] {
				if k != b {
					cd = append(cd, k)
				}
			}
			l := []int{index[p], index[[2]int{a, b}], index[[2]int{cd[0], cd[1]}]}
			slices.Sort(l)
			lines = append(lines, l)
		}
	}
	return Geometry{Points: len(pairs), Lines: lines}, pairs
}

// Grid returns the grid with (s+1)^2 points (i, j): the lines are the s+1 rows and the s+1 columns.
func Grid(s int) Geometry {
	g := Geometry{Points: (s + 1) * (s + 1)}
	for i := range s + 1 {
		row, col := []int{}, []int{}
		for j := range s + 1 {
			row = append(row, i*(s+1)+j)
			col = append(col, j*(s+1)+i)
		}
		g.Lines = append(g.Lines, row, col)
	}
	return g
}

// Ordinary returns the ordinary n-gon: n points and n lines in a cycle.
func Ordinary(n int) Geometry {
	g := Geometry{Points: n}
	for i := range n {
		l := []int{i, (i + 1) % n}
		slices.Sort(l)
		g.Lines = append(g.Lines, l)
	}
	return g
}

// Proj is the projective space of F^M: its points are the vectors whose first nonzero coordinate is 1.
type Proj struct {
	F     Field
	M     int
	Vecs  [][]int
	index map[int]int
}

// NewProj lists the points of the projective space of F^m.
func NewProj(f Field, m int) *Proj {
	p := &Proj{F: f, M: m, index: map[int]int{}}
	x := make([]int, m)
	for {
		i := m - 1
		for i >= 0 && x[i] == f.Q-1 {
			x[i] = 0
			i--
		}
		if i < 0 {
			break
		}
		x[i]++
		if lead(x) == 1 {
			p.index[code(f, x)] = len(p.Vecs)
			p.Vecs = append(p.Vecs, slices.Clone(x))
		}
	}
	return p
}

func lead(x []int) int {
	for _, c := range x {
		if c != 0 {
			return c
		}
	}
	return 0
}

func code(f Field, x []int) int {
	c := 0
	for _, v := range x {
		c = c*f.Q + v
	}
	return c
}

// Index returns the number of the point spanned by the nonzero vector x.
func (p *Proj) Index(x []int) int {
	k := p.F.Inv(lead(x))
	y := make([]int, len(x))
	for i, v := range x {
		y[i] = p.F.Mul(k, v)
	}
	return p.index[code(p.F, y)]
}

// Span returns the sorted numbers of the points of the line spanned by the points a and b.
func (p *Proj) Span(a, b int) []int {
	f := p.F
	l := []int{a}
	for c := range f.Q {
		x := make([]int, p.M)
		for i := range x {
			x[i] = f.Add(f.Mul(c, p.Vecs[a][i]), p.Vecs[b][i])
		}
		l = append(l, p.Index(x))
	}
	slices.Sort(l)
	return l
}

// region polar
// Polar returns the geometry of the points x of P(F^m) with sing(x) and of the lines all of whose points have this
// property. Two points a and b of such a line satisfy perp(a, b); the test sing is made on each point of the line.
func Polar(f Field, m int, sing func(x []int) bool, perp func(x, y []int) bool) (Geometry, *Proj, []int) {
	p := NewProj(f, m)
	num := make([]int, len(p.Vecs)) // the number of a singular point in the geometry, or -1
	var pts []int
	for i, x := range p.Vecs {
		num[i] = -1
		if sing(x) {
			num[i] = len(pts)
			pts = append(pts, i)
		}
	}
	g := Geometry{Points: len(pts)}
	for ia, a := range pts {
		for _, b := range pts[ia+1:] {
			if !perp(p.Vecs[a], p.Vecs[b]) {
				continue
			}
			l := p.Span(a, b)
			if l[0] != a || l[1] != b {
				continue // the line is found from its two smallest points only
			}
			line := []int{}
			for _, c := range l {
				if num[c] < 0 {
					line = nil
					break
				}
				line = append(line, num[c])
			}
			if line != nil {
				g.Lines = append(g.Lines, line)
			}
		}
	}
	return g, p, pts
}

// endregion

// Kind names the classical quadrangles of Section 8.4.
type Kind int

const (
	W         Kind = iota // W(3,q): the alternating form on F^4
	Q4                    // Q(4,q): the quadric x0^2 + x1 x2 + x3 x4 in P^4
	QPlus                 // Q+(3,q): the quadric x0 x1 + x2 x3 in P^3
	QMinus                // Q-(5,q): x0 x1 + x2 x3 + x4^2 + b x4 x5 + d x5^2 in P^5, elliptic
	Herm3                 // H(3,q^2): the Hermitian form on F^4, over the field with q^2 elements
	Herm4                 // H(4,q^2): the Hermitian form on F^5, over the field with q^2 elements
)

// Classical returns the quadrangle of the kind over the field with q elements. For Herm3 and Herm4 the number q is
// the size of the field, a square.
func Classical(kind Kind, q int) Geometry {
	f := NewField(q)
	quad := func(c [][]int) (func(x []int) bool, func(x, y []int) bool) {
		Q := func(x []int) int {
			s := 0
			for i := range x {
				for j := i; j < len(x); j++ {
					s = f.Add(s, f.Mul(c[i][j], f.Mul(x[i], x[j])))
				}
			}
			return s
		}
		sing := func(x []int) bool { return Q(x) == 0 }
		perp := func(x, y []int) bool {
			z := make([]int, len(x))
			for i := range x {
				z[i] = f.Add(x[i], y[i])
			}
			return f.Sub(f.Sub(Q(z), Q(x)), Q(y)) == 0
		}
		return sing, perp
	}
	var g Geometry
	switch kind {
	case W:
		perp := func(x, y []int) bool { return Symp(f, x, y) == 0 }
		g, _, _ = Polar(f, 4, func([]int) bool { return true }, perp)
	case Q4:
		c := grid(5, 5)
		c[0][0], c[1][2], c[3][4] = 1, 1, 1
		s, p := quad(c)
		g, _, _ = Polar(f, 5, s, p)
	case QPlus:
		c := grid(4, 4)
		c[0][1], c[2][3] = 1, 1
		s, p := quad(c)
		g, _, _ = Polar(f, 4, s, p)
	case QMinus:
		c := grid(6, 6)
		b, d := irreducible(f)
		c[0][1], c[2][3], c[4][4], c[4][5], c[5][5] = 1, 1, 1, b, d
		s, p := quad(c)
		g, _, _ = Polar(f, 6, s, p)
	case Herm3, Herm4:
		h := func(x, y []int) int {
			s := 0
			for i := range x {
				s = f.Add(s, f.Mul(f.Sigma(x[i]), y[i]))
			}
			return s
		}
		m := 4
		if kind == Herm4 {
			m = 5
		}
		g, _, _ = Polar(f, m, func(x []int) bool { return h(x, x) == 0 }, func(x, y []int) bool { return h(x, y) == 0 })
	}
	return g
}

// irreducible returns b and d such that t^2 + b t + d has no root in f.
func irreducible(f Field) (int, int) {
	for b := range f.Q {
		for d := 1; d < f.Q; d++ {
			root := false
			for t := range f.Q {
				if f.Add(f.Add(f.Mul(t, t), f.Mul(b, t)), d) == 0 {
					root = true
				}
			}
			if !root {
				return b, d
			}
		}
	}
	panic("polygon: no irreducible quadratic")
}

// Symp is the alternating form x1 y2 - x2 y1 + x3 y4 - x4 y3 of Section 8.4, with the coordinates numbered from 0.
func Symp(f Field, x, y []int) int {
	a := f.Sub(f.Mul(x[0], y[1]), f.Mul(x[1], y[0]))
	b := f.Sub(f.Mul(x[2], y[3]), f.Mul(x[3], y[2]))
	return f.Add(a, b)
}

// region klein
// KleinMap sends the line of P^3(F) spanned by u and v to the point of P^4(F) with the coordinates
// (x12, x13, x24, x14, -x23), where xij = u_i v_j - u_j v_i. For a totally isotropic line of Symp this point lies
// on the quadric x0^2 + x1 x2 + x3 x4 = 0.
func KleinMap(f Field, u, v []int) []int {
	x := func(i, j int) int { return f.Sub(f.Mul(u[i-1], v[j-1]), f.Mul(u[j-1], v[i-1])) }
	return []int{x(1, 2), x(1, 3), x(2, 4), x(1, 4), f.Neg(x(2, 3))}
}

// endregion

// Dualize checks thm:gpol-dual over the field with q elements. It maps each line of W(3,q) to a point of Q(4,q) with
// KleinMap and returns an error unless the map is a bijection that sends the lines through each point of W(3,q) to
// the points of a line of Q(4,q), and these lines are all the lines of Q(4,q), each once.
func Dualize(q int) error {
	f := NewField(q)
	perp := func(x, y []int) bool { return Symp(f, x, y) == 0 }
	w, pw, _ := Polar(f, 4, func([]int) bool { return true }, perp)
	c := grid(5, 5)
	c[0][0], c[1][2], c[3][4] = 1, 1, 1
	Q := func(x []int) int {
		s := 0
		for i := range x {
			for j := i; j < len(x); j++ {
				s = f.Add(s, f.Mul(c[i][j], f.Mul(x[i], x[j])))
			}
		}
		return s
	}
	perpQ := func(x, y []int) bool {
		z := make([]int, len(x))
		for i := range x {
			z[i] = f.Add(x[i], y[i])
		}
		return f.Sub(f.Sub(Q(z), Q(x)), Q(y)) == 0
	}
	quad, pq, ptsQ := Polar(f, 5, func(x []int) bool { return Q(x) == 0 }, perpQ)
	num := map[int]int{}
	for i, v := range ptsQ {
		num[v] = i
	}
	phi := make([]int, len(w.Lines))
	seen := map[int]bool{}
	for j, l := range w.Lines {
		x := KleinMap(f, pw.Vecs[l[0]], pw.Vecs[l[1]])
		if lead(x) == 0 || Q(x) != 0 {
			return fmt.Errorf("q=%d: the line %d does not go to a point of the quadric", q, j)
		}
		phi[j] = num[pq.Index(x)]
		if seen[phi[j]] {
			return fmt.Errorf("q=%d: two lines go to the same point", q)
		}
		seen[phi[j]] = true
	}
	if len(seen) != quad.Points {
		return fmt.Errorf("q=%d: %d lines of W but %d points of Q", q, len(seen), quad.Points)
	}
	lines := map[string]int{}
	for j, l := range quad.Lines {
		lines[fmt.Sprint(l)] = j
	}
	used := map[int]bool{}
	for p, pencil := range w.Dual().Lines {
		img := []int{}
		for _, j := range pencil {
			img = append(img, phi[j])
		}
		slices.Sort(img)
		j, ok := lines[fmt.Sprint(img)]
		if !ok || used[j] {
			return fmt.Errorf("q=%d: the pencil of the point %d does not go to a new line", q, p)
		}
		used[j] = true
	}
	if len(used) != len(quad.Lines) {
		return fmt.Errorf("q=%d: %d pencils but %d lines", q, len(used), len(quad.Lines))
	}
	return nil
}

// region hyperoval
// Hyperoval returns the geometry of Section 8.5 over the field with q elements, q even. Its points are the q^3
// vectors of F^3, the points of the affine space. Its lines are the affine lines a + F d whose direction d is one of
// the q+2 points of the hyperoval oval of P^2(F).
func Hyperoval(q int, oval [][]int) Geometry {
	f := NewField(q)
	g := Geometry{Points: q * q * q}
	vec := func(n int) []int { return []int{n / (q * q), (n / q) % q, n % q} }
	for _, d := range oval {
		for a := range g.Points {
			l := []int{}
			for c := range q {
				x := vec(a)
				for i := range x {
					x[i] = f.Add(x[i], f.Mul(c, d[i]))
				}
				l = append(l, code(f, x))
			}
			slices.Sort(l)
			if l[0] == a {
				g.Lines = append(g.Lines, l)
			}
		}
	}
	return g
}

// Conic returns the hyperoval of P^2(F), q even: the points (1, u, u^2), the point (0, 0, 1) and the nucleus
// (0, 1, 0).
func Conic(q int) [][]int {
	f := NewField(q)
	o := [][]int{{0, 0, 1}, {0, 1, 0}}
	for u := range q {
		o = append(o, []int{1, u, f.Mul(u, u)})
	}
	return o
}

// endregion

// Det3 is the determinant of the 3 by 3 matrix with the rows x, y, z.
func Det3(f Field, x, y, z []int) int {
	m := func(a, b, c int) int { return f.Mul(f.Mul(a, b), c) }
	pos := f.Add(f.Add(m(x[0], y[1], z[2]), m(x[1], y[2], z[0])), m(x[2], y[0], z[1]))
	neg := f.Add(f.Add(m(x[2], y[1], z[0]), m(x[0], y[2], z[1])), m(x[1], y[0], z[2]))
	return f.Sub(pos, neg)
}

// region free
// Free returns the stages 0, ..., k of the free construction of Section 8.6 for n >= 3. Stage 0 is a cycle of length
// 2n+2. Stage i+1 adds to stage i, for each pair of vertices at distance n+1 in stage i, a new path of length n-1
// between them.
func Free(n, k int) []Graph {
	g := make(Graph, 2*n+2)
	for i := range g {
		j := (i + 1) % len(g)
		g[i] = append(g[i], j)
		g[j] = append(g[j], i)
	}
	stages := []Graph{g}
	for range k {
		old := stages[len(stages)-1]
		next := make(Graph, len(old))
		for v := range old {
			next[v] = slices.Clone(old[v])
		}
		for x := range old {
			d := old.Dist(x)
			for y := x + 1; y < len(old); y++ {
				if d[y] != n+1 {
					continue
				}
				prev := x
				for range n - 2 {
					v := len(next)
					next = append(next, []int{prev})
					next[prev] = append(next[prev], v)
					prev = v
				}
				next[prev] = append(next[prev], y)
				next[y] = append(next[y], prev)
			}
		}
		stages = append(stages, next)
	}
	return stages
}

// endregion

// Edges returns the number of edges of the graph.
func (a Graph) Edges() int {
	e := 0
	for _, n := range a {
		e += len(n)
	}
	return e / 2
}

// LCF returns the graph on N = len(shifts)*reps vertices 0, ..., N-1 that has the cycle 0, 1, ..., N-1 and the chords
// from i to i + shifts[i mod len(shifts)], taken modulo N. This is the LCF notation for a graph with a cycle through
// all vertices.
func LCF(shifts []int, reps int) Graph {
	n := len(shifts) * reps
	a := make(Graph, n)
	join := func(u, w int) {
		if !slices.Contains(a[u], w) {
			a[u] = append(a[u], w)
			a[w] = append(a[w], u)
		}
	}
	for i := range n {
		join(i, (i+1)%n)
	}
	for i := range n {
		join(i, ((i+shifts[i%len(shifts)])%n+n)%n)
	}
	return a
}

// Isomorphic says that there is a bijection from the vertices of a onto the vertices of b that maps the edges onto
// the edges. The graph a must be connected. The search maps the vertices in the order of a breadth-first search, so
// each vertex after the first has a neighbour that is already mapped, and its image is a neighbour of that image.
func Isomorphic(a, b Graph) bool {
	n := len(a)
	if n != len(b) || n == 0 {
		return false
	}
	order, parent := []int{0}, make([]int, n)
	seen := make([]bool, n)
	seen[0], parent[0] = true, -1
	for i := 0; i < len(order); i++ {
		for _, w := range a[order[i]] {
			if !seen[w] {
				seen[w], parent[w] = true, order[i]
				order = append(order, w)
			}
		}
	}
	if len(order) != n {
		return false
	}
	image, used := make([]int, n), make([]bool, n)
	for i := range image {
		image[i] = -1
	}
	var extend func(k int) bool
	extend = func(k int) bool {
		if k == n {
			return true
		}
		v := order[k]
		var cands []int
		if parent[v] < 0 {
			for w := range n {
				cands = append(cands, w)
			}
		} else {
			cands = b[image[parent[v]]]
		}
		for _, w := range cands {
			if used[w] || len(b[w]) != len(a[v]) {
				continue
			}
			// the mapped neighbours of v must go to neighbours of w, and w must have no other mapped neighbour
			ok, mapped := true, 0
			for _, u := range a[v] {
				if image[u] >= 0 {
					mapped++
					if !slices.Contains(b[w], image[u]) {
						ok = false
						break
					}
				}
			}
			if !ok {
				continue
			}
			for _, x := range b[w] {
				if used[x] {
					mapped--
				}
			}
			if mapped != 0 {
				continue
			}
			image[v], used[w] = w, true
			if extend(k + 1) {
				return true
			}
			image[v], used[w] = -1, false
		}
		return false
	}
	return extend(0)
}

// region octonions
// Oct is the algebra of the split octonions over F: the pairs (a, b) of 2 by 2 matrices with the product
// (a, b)(c, d) = (ac + adj(d) b, da + b adj(c)) of def:ndpl-doubling with gamma = 1. An element is the array
// (a11, a12, a21, a22, b11, b12, b21, b22).
type Oct struct{ F Field }

type mat [4]int

func (o Oct) mul(a, b mat) mat {
	f := o.F
	e := func(i, j, k, l int) int { return f.Add(f.Mul(a[i], b[j]), f.Mul(a[k], b[l])) }
	return mat{e(0, 0, 1, 2), e(0, 1, 1, 3), e(2, 0, 3, 2), e(2, 1, 3, 3)}
}

func (o Oct) adj(a mat) mat { return mat{a[3], o.F.Neg(a[1]), o.F.Neg(a[2]), a[0]} }

func (o Oct) plus(a, b mat) mat {
	var c mat
	for i := range c {
		c[i] = o.F.Add(a[i], b[i])
	}
	return c
}

func split(x [8]int) (mat, mat) { return mat{x[0], x[1], x[2], x[3]}, mat{x[4], x[5], x[6], x[7]} }

func join(a, b mat) [8]int { return [8]int{a[0], a[1], a[2], a[3], b[0], b[1], b[2], b[3]} }

// Mul is the product of the split octonions.
func (o Oct) Mul(x, y [8]int) [8]int {
	a, b := split(x)
	c, d := split(y)
	return join(o.plus(o.mul(a, c), o.mul(o.adj(d), b)), o.plus(o.mul(d, a), o.mul(b, o.adj(c))))
}

// Conj is the conjugation (a, b) -> (adj(a), -b).
func (o Oct) Conj(x [8]int) [8]int {
	a, b := split(x)
	var nb mat
	for i := range b {
		nb[i] = o.F.Neg(b[i])
	}
	return join(o.adj(a), nb)
}

// Norm is N(a, b) = det(a) - det(b), and Trace is t(a, b) = trace(a).
func (o Oct) Norm(x [8]int) int {
	f := o.F
	det := func(i int) int { return f.Sub(f.Mul(x[i], x[i+3]), f.Mul(x[i+1], x[i+2])) }
	return f.Sub(det(0), det(4))
}

func (o Oct) Trace(x [8]int) int { return o.F.Add(x[0], x[3]) }

// Polar is N(x, y) = N(x + y) - N(x) - N(y).
func (o Oct) Polar(x, y [8]int) int {
	var z [8]int
	for i := range z {
		z[i] = o.F.Add(x[i], y[i])
	}
	return o.F.Sub(o.F.Sub(o.Norm(z), o.Norm(x)), o.Norm(y))
}

// endregion

// Elements returns all elements of the algebra over F, in a fixed order.
func (o Oct) Elements() [][8]int {
	var all [][8]int
	var x [8]int
	for {
		all = append(all, x)
		i := 7
		for i >= 0 && x[i] == o.F.Q-1 {
			x[i] = 0
			i--
		}
		if i < 0 {
			return all
		}
		x[i]++
	}
}

// region hexagon
// Hexagon returns the geometry of Section 8.8 over the field with q elements. Its points are the points <x> of
// P(V) with x^2 = 0, where V is the space of the elements of trace 0, and its lines are the subspaces U of dimension
// 2 of V with UU = 0. It also returns a vector for each point.
func Hexagon(q int) (Geometry, [][8]int) {
	o := Oct{NewField(q)}
	p := NewProj(o.F, 8)
	var pts [][8]int
	num := map[int]int{}
	for i, v := range p.Vecs {
		var x [8]int
		copy(x[:], v)
		if o.Trace(x) == 0 && o.Mul(x, x) == ([8]int{}) {
			num[i] = len(pts)
			pts = append(pts, x)
		}
	}
	g := Geometry{Points: len(pts)}
	for a := range pts {
		for b := a + 1; b < len(pts); b++ {
			if o.Mul(pts[a], pts[b]) != ([8]int{}) || o.Mul(pts[b], pts[a]) != ([8]int{}) {
				continue
			}
			l := p.Span(p.Index(pts[a][:]), p.Index(pts[b][:]))
			line := []int{}
			for _, c := range l {
				line = append(line, num[c])
			}
			slices.Sort(line)
			if line[0] == a && line[1] == b {
				g.Lines = append(g.Lines, line)
			}
		}
	}
	return g, pts
}

// endregion

// Traces returns, for each point x of g, the sets x^y of the points collinear with x and at distance 4 from y in
// the incidence graph, for all points y opposite x (at distance 6 in a hexagon). It counts the pairs y, y' opposite
// x by the size of the set of the points in both x^y and x^{y'}. The result is an invariant of g: an isomorphism
// keeps it.
func (g Geometry) Traces(n int) map[int]int {
	a := g.Graph()
	dist := make([][]int, g.Points)
	for p := range g.Points {
		dist[p] = a.Dist(p)
	}
	count := map[int]int{}
	for x := range g.Points {
		var traces [][]bool
		for y := range g.Points {
			if dist[x][y] != n {
				continue
			}
			tr := make([]bool, g.Points)
			for z := range g.Points {
				tr[z] = dist[x][z] == 2 && dist[y][z] == n-2
			}
			traces = append(traces, tr)
		}
		for i := range traces {
			for j := i + 1; j < len(traces); j++ {
				k := 0
				for z := range g.Points {
					if traces[i][z] && traces[j][z] {
						k++
					}
				}
				count[k]++
			}
		}
	}
	return count
}
