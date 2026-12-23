// Package spaceforms computes with groups whose quotients have constant curvature (Section 10.9 of G8). It has the
// surface of genus 2 that comes from the regular octagon with the angles pi/4, the lengths of its closed geodesics,
// the point of the upper half plane that belongs to a flat torus, and the dodecahedron with its opposite faces glued.
package spaceforms

import (
	"math"
	"sort"

	"github.com/tamnd/math3-handbook/examples/G8/metrics"
)

// Mat is a 3 x 3 matrix that acts on the hyperboloid x^2 + y^2 - z^2 = -1, z > 0.
type Mat [3][3]float64

// Mul returns the product a b.
func (a Mat) Mul(b Mat) (c Mat) {
	for i := range 3 {
		for j := range 3 {
			for k := range 3 {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// region octagon

// Translation returns the translation by the length d along the line through (0, 0, 1) with the angle t.
func Translation(t, d float64) Mat {
	x, y := math.Cos(t), math.Sin(t)
	c, s := math.Cosh(d), math.Sinh(d)
	return Mat{
		{1 + (c-1)*x*x, (c - 1) * x * y, s * x},
		{(c - 1) * x * y, 1 + (c-1)*y*y, s * y},
		{s * x, s * y, c},
	}
}

// Pairing returns the side pairing a_k of the octagon. The inverse of a_k is a_{k+4}.
func Pairing(k int) Mat {
	return Translation(float64(k)*math.Pi/4, 2*math.Acosh(1+math.Sqrt2))
}

// endregion

// Regular returns the circumradius, the inradius and the side of the regular hyperbolic polygon with n sides and the
// angle t at each vertex.
func Regular(n int, t float64) (R, r, side float64) {
	u := math.Pi / float64(n)
	R = math.Acosh(1 / (math.Tan(u) * math.Tan(t/2)))
	r = math.Acosh(math.Cos(t/2) / math.Sin(u))
	return R, r, 2 * math.Acosh(math.Cos(u)/math.Sin(t/2))
}

// Cyc is the number c0 + c1 w + c2 w^2 + c3 w^3 with w = e^{i pi/4}, so w^4 = -1 and sqrt 2 = w - w^3.
type Cyc [4]int64

func (a Cyc) mul(b Cyc) (c Cyc) {
	for i := range 4 {
		for j := range 4 {
			if i+j < 4 {
				c[i+j] += a[i] * b[j]
			} else {
				c[i+j-4] -= a[i] * b[j]
			}
		}
	}
	return c
}

func (a Cyc) add(b Cyc) Cyc { return Cyc{a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3]} }
func (a Cyc) conj() Cyc     { return Cyc{a[0], -a[3], -a[2], -a[1]} }

// Elem is the isometry z -> (A z + B')/(conj(B') z + conj(A)) of the unit disc with B' = B sqrt(u), u = 2 + 2 sqrt 2.
// The pair (A, B) and the pair (-A, -B) are the same isometry. The numbers A and B are exact.
type Elem struct{ A, B Cyc }

var unit = Cyc{2, 2, 0, -2} // the number u

// Mul returns the product g h: first h, then g.
func (g Elem) Mul(h Elem) Elem {
	return Elem{
		g.A.mul(h.A).add(unit.mul(g.B.mul(h.B.conj()))),
		g.A.mul(h.B).add(g.B.mul(h.A.conj())),
	}
}

// Generator returns the exact form of the side pairing a_k for k = 0, ..., 7.
func Generator(k int) Elem {
	g := Elem{A: Cyc{1, 1, 0, -1}}
	if k < 4 {
		g.B[k] = 1
	} else {
		g.B[k-4] = -1
	}
	return g
}

// Trace returns the integers m, n with m + n sqrt 2 = |Re A| = cosh(l/2). For an element without a fixed point in the
// disc l is the length of its closed geodesic.
func (g Elem) Trace() (m, n int64) {
	m, n = g.A[0], (g.A[1]-g.A[3])/2
	if float64(m)+float64(n)*math.Sqrt2 < 0 {
		return -m, -n
	}
	return m, n
}

// Lengths runs over all reduced words of at most w letters in the side pairings. It returns the pairs (m, n) of the
// elements different from 1, in the order of the length, and for each pair the least number of letters of such a word.
func Lengths(w int) (list [][2]int64, letters map[[2]int64]int) {
	var gen [8]Elem
	for k := range gen {
		gen[k] = Generator(k)
	}
	letters = map[[2]int64]int{}
	var walk func(g Elem, last, used int)
	walk = func(g Elem, last, used int) {
		if used > 0 {
			m, n := g.Trace()
			p := [2]int64{m, n}
			if old, ok := letters[p]; p != [2]int64{1, 0} && (!ok || used < old) {
				letters[p] = used
			}
		}
		if used == w {
			return
		}
		for k := range gen {
			if used == 0 || k != (last+4)%8 {
				walk(g.Mul(gen[k]), k, used+1)
			}
		}
	}
	walk(Elem{A: Cyc{1}}, 0, 0)
	for p := range letters {
		list = append(list, p)
	}
	sort.Slice(list, func(i, j int) bool { return Length(list[i]) < Length(list[j]) })
	return list, letters
}

// Length returns the length l with cosh(l/2) = m + n sqrt 2.
func Length(p [2]int64) float64 {
	return 2 * math.Acosh(float64(p[0])+float64(p[1])*math.Sqrt2)
}

// Candidates returns the first c pairs (m, n) with m odd, |m - n sqrt 2| <= 1 and m + n sqrt 2 > 1.
func Candidates(c int) (list [][2]int64) {
	for m := int64(1); len(list) < c+2; m += 2 {
		for n := int64(1); float64(n)*math.Sqrt2 <= float64(m+1); n++ {
			if math.Abs(float64(m)-float64(n)*math.Sqrt2) <= 1 {
				list = append(list, [2]int64{m, n})
			}
		}
	}
	sort.Slice(list, func(i, j int) bool { return Length(list[i]) < Length(list[j]) })
	return list[:c]
}

// region moduli

// Moduli returns the point z of the fundamental domain for the flat torus of the lattice with the basis a, b. The
// basis gives the orientation: b lies to the left of a.
func Moduli(a, b metrics.Point) (x, y float64) {
	turn := func(u, v metrics.Point) float64 { return u[0]*v[1] - u[1]*v[0] }
	c, d := metrics.Reduce(a, b)
	n := c[0]*c[0] + c[1]*c[1]
	x, y = (c[0]*d[0]+c[1]*d[1])/n, math.Abs(turn(c, d))/n
	if turn(a, b)*turn(c, d) < 0 && 2*x < 1-1e-12 && x*x+y*y > 1+1e-12 {
		x = -x // the basis c, -d has the orientation of a, b
	}
	return x, y
}

// endregion

// Dodecahedron glues each face of a dodecahedron to the opposite face, after a turn by t/10 of the full angle, t odd.
// It returns the numbers of edges in the classes of edges, and the numbers of vertices in the classes of vertices.
func Dodecahedron(t int) (edges, vertices []int) {
	// The faces are 0 (top), 1..5 around it, 6..10 with 5+i opposite to face i, and 11 (bottom). The normals:
	var normal [12][3]float64
	c, s := 1/math.Sqrt(5), 2/math.Sqrt(5)
	normal[0] = [3]float64{0, 0, 1}
	for i := range 5 {
		w := float64(i) * 2 * math.Pi / 5
		normal[1+i] = [3]float64{s * math.Cos(w), s * math.Sin(w), c}
	}
	for i := range 6 {
		for j := range 3 {
			normal[11-i][j] = -normal[i][j]
		}
	}
	dot := func(a, b [3]float64) float64 { return a[0]*b[0] + a[1]*b[1] + a[2]*b[2] }
	// face returns the face with the normal v.
	face := func(v [3]float64) int {
		for i, n := range normal {
			if dot(n, v) > 0.99 {
				return i
			}
		}
		panic("no face")
	}
	// The pairing from the face -n to the face n reflects in the plane between them and turns by the angle about n.
	// It takes the neighbour with the normal v at the face -n to the one with the normal image(v) at the face n.
	image := func(n, v [3]float64) (w [3]float64) {
		q := float64(t) * math.Pi / 5
		h := dot(n, v)
		x := [3]float64{n[1]*v[2] - n[2]*v[1], n[2]*v[0] - n[0]*v[2], n[0]*v[1] - n[1]*v[0]}
		for j := range 3 {
			w[j] = -h*n[j] + math.Cos(q)*(v[j]-h*n[j]) + math.Sin(q)*x[j]
		}
		return w
	}
	// An edge is a pair of neighbours, and a vertex is a triple of them. Each is a bit set of faces.
	near := func(i, j int) bool { return i != j && dot(normal[i], normal[j]) > 0.4 }
	up := map[int]int{}
	var root func(int) int
	root = func(a int) int {
		if up[a] != a {
			up[a] = root(up[a])
		}
		return up[a]
	}
	for i := range 12 {
		for j := range i {
			if near(i, j) {
				up[1<<i|1<<j] = 1<<i | 1<<j
				for k := range j {
					if near(i, k) && near(j, k) {
						up[1<<i|1<<j|1<<k] = 1<<i | 1<<j | 1<<k
					}
				}
			}
		}
	}
	for f := range 12 {
		for a := range up {
			if a>>f&1 == 0 {
				continue
			}
			g := 11 - f // the opposite face
			b := 1 << g
			for i := range 12 {
				if i != f && a>>i&1 == 1 {
					b |= 1 << face(image(normal[g], normal[i]))
				}
			}
			up[root(a)] = root(b)
		}
	}
	size := map[int]int{}
	bits := map[int]int{}
	for a := range up {
		r := root(a)
		size[r]++
		n := 0
		for x := a; x > 0; x &= x - 1 {
			n++
		}
		bits[r] = n
	}
	for r, n := range size {
		if bits[r] == 2 {
			edges = append(edges, n)
		} else {
			vertices = append(vertices, n)
		}
	}
	sort.Ints(edges)
	sort.Ints(vertices)
	return edges, vertices
}
