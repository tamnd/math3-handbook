// Package tdrf computes Hom and Ext over the algebra of a quiver with zero
// relations, and derived functors of complexes of free groups, as in Chapter
// 13 of A10 Homological Algebra.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package tdrf

// Vector is a vector over the field with p elements, with entries in 0..p-1.
type Vector = []int64

// Quiver has the vertices 0, ..., N-1 and no closed paths. Arrow a goes from
// Arrows[a][0] to Arrows[a][1]. A path is the list of its arrows, the first
// arrow first. Each path in Zero is 0 in the algebra.
type Quiver struct {
	N      int
	Arrows [][2]int
	Zero   [][]int
}

// Rep is a representation. Map[a][s] is the image of the basis vector s
// under the arrow a, so a matrix is stored by its columns.
type Rep struct {
	Dim []int
	Map [][]Vector
}

// Gen is a generator of a cover: a vector of a representation at a vertex.
type Gen struct {
	Vertex int
	Value  Vector
}

// Ext returns the dimensions of Ext^i(m, n) for i = 0, 1, 2, ... until the
// projective resolution of m ends, over the field with p elements.
func (q Quiver) Ext(m, n Rep, p int64) []int {
	// region ext
	var dims, ranks []int
	amb, sub := m, whole(m) // sub is the module to cover, inside amb
	var last []Gen
	for {
		gens := q.generators(amb, sub, p) // step 1
		if len(gens) == 0 {
			break
		}
		dim := 0 // of Hom(sum of P_v, N) = sum of N_v
		for _, g := range gens {
			dim += n.Dim[g.Vertex]
		}
		if len(dims) > 0 {
			ranks = append(ranks, q.rank(last, gens, n, p)) // step 3
		}
		dims = append(dims, dim)
		amb, sub = q.cover(amb, gens, p) // step 2
		last = gens
	}
	ext := append([]int(nil), dims...)
	for i, r := range ranks { // the matrix from term i to term i+1
		ext[i] -= r
		ext[i+1] -= r
	}
	// endregion
	return ext
}

// whole returns the standard basis of m at each vertex.
func whole(m Rep) [][]Vector {
	sub := make([][]Vector, len(m.Dim))
	for v, d := range m.Dim {
		for s := 0; s < d; s++ {
			e := make(Vector, d)
			e[s] = 1
			sub[v] = append(sub[v], e)
		}
	}
	return sub
}

// generators returns a basis of the submodule sub of amb modulo the images
// of the arrows.
func (q Quiver) generators(amb Rep, sub [][]Vector, p int64) []Gen {
	var gens []Gen
	for v := 0; v < q.N; v++ {
		var e echelon
		for a, arrow := range q.Arrows {
			if arrow[1] != v {
				continue
			}
			for _, x := range sub[arrow[0]] {
				e.add(amb.apply(a, x, v, p), p)
			}
		}
		for _, x := range sub[v] {
			if e.add(x, p) {
				gens = append(gens, Gen{v, x})
			}
		}
	}
	return gens
}

// apply returns the image of x under the arrow a with the target v.
func (m Rep) apply(a int, x Vector, v int, p int64) Vector {
	y := make(Vector, m.Dim[v])
	for s, c := range x {
		for r, b := range m.Map[a][s] {
			y[r] = (y[r] + c*b) % p
		}
	}
	return y
}

// element is the basis vector of a cover that belongs to a path from the
// vertex of the generator with the number gen.
type element struct {
	gen  int
	path []int
}

// basis lists the basis of the sum of the modules P_v at each vertex.
func (q Quiver) basis(gens []Gen) [][]element {
	list := make([][]element, q.N)
	var walk func(gen, v int, path []int)
	walk = func(gen, v int, path []int) {
		list[v] = append(list[v], element{gen, path})
		for a, arrow := range q.Arrows {
			if next := longer(path, a); arrow[0] == v && !q.isZero(next) {
				walk(gen, arrow[1], next)
			}
		}
	}
	for i, g := range gens {
		walk(i, g.Vertex, nil)
	}
	return list
}

func longer(path []int, a int) []int { return append(append([]int(nil), path...), a) }

// isZero says whether the path ends with a path of the list Zero.
func (q Quiver) isZero(path []int) bool {
	for _, z := range q.Zero {
		if k := len(path) - len(z); k >= 0 && equal(path[k:], z) {
			return true
		}
	}
	return false
}

func equal(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

// cover returns the sum of the modules P_v of the generators, and in it the
// kernel of the map to amb.
func (q Quiver) cover(amb Rep, gens []Gen, p int64) (Rep, [][]Vector) {
	list := q.basis(gens)
	c := Rep{Dim: make([]int, q.N), Map: make([][]Vector, len(q.Arrows))}
	kernels := make([][]Vector, q.N)
	for v := range list {
		c.Dim[v] = len(list[v])
		images := make([]Vector, len(list[v]))
		for s, e := range list[v] {
			images[s] = q.along(amb, e.path, gens[e.gen].Value, p)
		}
		kernels[v] = relations(images, p)
	}
	for a, arrow := range q.Arrows {
		for _, e := range list[arrow[0]] {
			y := make(Vector, len(list[arrow[1]]))
			for r, f := range list[arrow[1]] {
				if f.gen == e.gen && equal(f.path, longer(e.path, a)) {
					y[r] = 1
				}
			}
			c.Map[a] = append(c.Map[a], y)
		}
	}
	return c, kernels
}

// along returns the image of x under the arrows of the path.
func (q Quiver) along(m Rep, path []int, x Vector, p int64) Vector {
	for _, a := range path {
		x = m.apply(a, x, q.Arrows[a][1], p)
	}
	return x
}

// rank returns the rank of Hom(P, n) -> Hom(P', n), where P and P' are the
// covers with the generators old and gens, and the values of gens are in P.
func (q Quiver) rank(old, gens []Gen, n Rep, p int64) int {
	list := q.basis(old)
	var e echelon
	for i, g := range old {
		for s := 0; s < n.Dim[g.Vertex]; s++ {
			// f sends the generator i to the basis vector x of n, and the
			// other generators to 0.
			x := make(Vector, n.Dim[g.Vertex])
			x[s] = 1
			var image Vector
			for _, h := range gens {
				y := make(Vector, n.Dim[h.Vertex])
				for t, b := range list[h.Vertex] {
					if c := h.Value[t]; b.gen == i && c != 0 {
						for r, z := range q.along(n, b.path, x, p) {
							y[r] = (y[r] + c*z) % p
						}
					}
				}
				image = append(image, y...)
			}
			e.add(image, p)
		}
	}
	return len(e)
}
