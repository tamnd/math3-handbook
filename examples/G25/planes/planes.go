// Package planes has the programs of G25 Chapter 1. It has finite geometries as lists of lines, tests of the axioms of a
// projective plane, distances in the incidence graph, the stages of the free completion, and the central collineations
// of a small plane.
package planes

import "slices"

// Geometry is a finite point-line geometry. Its points are 0, ..., Points-1, and each line is a set of points.
type Geometry struct {
	Points int
	Lines  [][]int
}

// Cyclic returns the geometry with the points 0, ..., n-1 and the lines base + i modulo n, as in ex:plax-small-decks
// and ex:plax-order-four.
func Cyclic(n int, base []int) Geometry {
	g := Geometry{Points: n}
	for i := range n {
		var line []int
		for _, b := range base {
			line = append(line, (b+i)%n)
		}
		slices.Sort(line)
		g.Lines = append(g.Lines, line)
	}
	return g
}

// FieldPlane returns the projective plane over the field with p elements, for a prime p, and the coordinates of its
// points. The first coordinate that is not 0 is 1. Line number j has the equation whose coefficients are the
// coordinates of point number j.
func FieldPlane(p int) (Geometry, [][3]int) {
	var pts [][3]int
	for x := range p {
		for y := range p {
			pts = append(pts, [3]int{1, x, y})
		}
		pts = append(pts, [3]int{0, 1, x})
	}
	pts = append(pts, [3]int{0, 0, 1})
	g := Geometry{Points: len(pts)}
	for _, u := range pts {
		var line []int
		for i, x := range pts {
			if (u[0]*x[0]+u[1]*x[1]+u[2]*x[2])%p == 0 {
				line = append(line, i)
			}
		}
		g.Lines = append(g.Lines, line)
	}
	return g, pts
}

// region axioms

// joins returns, for each pair of points, the lines that contain both.
func (g Geometry) joins() [][][]int {
	on := make([][][]int, g.Points)
	for p := range on {
		on[p] = make([][]int, g.Points)
	}
	for j, line := range g.Lines {
		for _, p := range line {
			for _, q := range line {
				on[p][q] = append(on[p][q], j)
			}
		}
	}
	return on
}

// Dual exchanges points and lines.
func (g Geometry) Dual() Geometry {
	d := Geometry{Points: len(g.Lines), Lines: make([][]int, g.Points)}
	for j, line := range g.Lines {
		for _, p := range line {
			d.Lines[p] = append(d.Lines[p], j)
		}
	}
	return d
}

// P1 tests that two different points lie on exactly one common line.
func (g Geometry) P1() bool {
	on := g.joins()
	for p := range g.Points {
		for q := range p {
			if len(on[p][q]) != 1 {
				return false
			}
		}
	}
	return true
}

// P2 tests that two different lines have exactly one common point.
func (g Geometry) P2() bool { return g.Dual().P1() }

// P3 tests that there are four points of which no three lie on one line. It needs P1.
func (g Geometry) P3() bool {
	on := g.joins()
	col := func(p, q, r int) bool { return slices.Contains(g.Lines[on[p][q][0]], r) }
	for a := range g.Points {
		for b := range a {
			for c := range b {
				if col(a, b, c) {
					continue
				}
				for d := range c {
					if !col(a, b, d) && !col(a, c, d) && !col(b, c, d) {
						return true
					}
				}
			}
		}
	}
	return false
}

// IsPlane tests the axioms of a projective plane.
func (g Geometry) IsPlane() bool { return g.P1() && g.P2() && g.P3() }

// endregion

// Graph returns the neighbours in the incidence graph. Vertex p is a point, and vertex Points+j is line number j.
func (g Geometry) Graph() [][]int {
	adj := make([][]int, g.Points+len(g.Lines))
	for j, line := range g.Lines {
		for _, p := range line {
			adj[p] = append(adj[p], g.Points+j)
			adj[g.Points+j] = append(adj[g.Points+j], p)
		}
	}
	return adj
}

// DiameterGirth returns the diameter and the girth of the incidence graph. The diameter is -1 if the graph is not
// connected, and the girth is -1 if there is no cycle.
func (g Geometry) DiameterGirth() (diameter, girth int) {
	adj := g.Graph()
	girth = -1
	for s := range adj {
		dist, parent := make([]int, len(adj)), make([]int, len(adj))
		for i := range dist {
			dist[i], parent[i] = -1, -1
		}
		dist[s] = 0
		queue := []int{s}
		for len(queue) > 0 {
			x := queue[0]
			queue = queue[1:]
			for _, y := range adj[x] {
				if dist[y] < 0 {
					dist[y], parent[y] = dist[x]+1, x
					queue = append(queue, y)
				} else if y != parent[x] {
					if c := dist[x] + dist[y] + 1; girth < 0 || c < girth {
						girth = c
					}
				}
			}
		}
		for _, d := range dist {
			if d < 0 {
				diameter = -1
			} else if diameter >= 0 {
				diameter = max(diameter, d)
			}
		}
	}
	return diameter, girth
}

// region free

// JoinAll returns g with one new line {p, q} for each pair of points that lie on no common line.
func JoinAll(g Geometry) Geometry {
	on := g.joins()
	h := Geometry{Points: g.Points, Lines: slices.Clone(g.Lines)}
	for p := range g.Points {
		for q := range p {
			if len(on[p][q]) == 0 {
				h.Lines = append(h.Lines, []int{q, p})
			}
		}
	}
	return h
}

// FreeStage returns the stage n+1 of a free completion from the stage n.
func FreeStage(g Geometry, n int) Geometry {
	if n%2 == 0 {
		return JoinAll(g)
	}
	return JoinAll(g.Dual()).Dual()
}

// endregion

// Incidences returns the number of pairs of a point and a line that contains it.
func (g Geometry) Incidences() int {
	n := 0
	for _, line := range g.Lines {
		n += len(line)
	}
	return n
}

// CentralMap returns the map of eq:plax-image for the axis with number l, the centre c, and the image q of p, if this
// map is a collineation. The points p and q are not on the axis, they are not c, and c, p, q lie on one line.
func CentralMap(g Geometry, l, c, p, q int) ([]int, bool) {
	on := g.joins()
	line := func(a, b int) []int { return g.Lines[on[a][b][0]] }
	meet := func(s, t []int) int {
		for _, x := range s {
			if slices.Contains(t, x) {
				return x
			}
		}
		return -1
	}
	axis := g.Lines[l]
	img := make([]int, g.Points)
	for i := range img {
		img[i] = -1
	}
	img[c] = c
	for _, x := range axis {
		img[x] = x
	}
	extend := func(p, q int) { // the images of the points off the line of c and p
		for r := range g.Points {
			if img[r] < 0 && !slices.Contains(line(c, p), r) {
				img[r] = meet(line(c, r), line(q, meet(line(p, r), axis)))
			}
		}
	}
	extend(p, q)
	for r := range g.Points {
		if img[r] >= 0 && r != c && !slices.Contains(axis, r) {
			extend(r, img[r])
			break
		}
	}
	return img, g.IsCollineation(img)
}

// IsCollineation tests that a map of the points is a bijection that maps each line onto a line.
func (g Geometry) IsCollineation(f []int) bool {
	seen := make([]bool, g.Points)
	for _, y := range f {
		if y < 0 || seen[y] {
			return false
		}
		seen[y] = true
	}
	on := g.joins()
	for _, line := range g.Lines {
		m := on[f[line[0]]][f[line[1]]]
		if len(m) != 1 {
			return false
		}
		for _, x := range line {
			if !slices.Contains(g.Lines[m[0]], f[x]) {
				return false
			}
		}
	}
	return true
}

// Elations returns all elations whose axis is line number l, as in thm:plax-elation-group.
func Elations(g Geometry, l int) [][]int {
	on := g.joins()
	axis := g.Lines[l]
	p := 0
	for slices.Contains(axis, p) {
		p++
	}
	var out [][]int
	for _, c := range axis {
		for _, q := range g.Lines[on[c][p][0]] {
			if q == c || q == p {
				continue
			}
			if f, ok := CentralMap(g, l, c, p, q); ok {
				out = append(out, f)
			}
		}
	}
	return out
}

// Fixed returns the fixed points of a collineation and the numbers of its fixed lines.
func (g Geometry) Fixed(f []int) (points, lines []int) {
	for x, y := range f {
		if x == y {
			points = append(points, x)
		}
	}
	for j, line := range g.Lines {
		if !slices.ContainsFunc(line, func(x int) bool { return !slices.Contains(line, f[x]) }) {
			lines = append(lines, j)
		}
	}
	return points, lines
}

// Sub returns the geometry of the points in s with the lines of g that contain at least two of them.
func (g Geometry) Sub(s []int) Geometry {
	h := Geometry{Points: len(s)}
	for _, line := range g.Lines {
		var t []int
		for i, x := range s {
			if slices.Contains(line, x) {
				t = append(t, i)
			}
		}
		if len(t) >= 2 {
			h.Lines = append(h.Lines, t)
		}
	}
	return h
}
