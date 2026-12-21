// Package duality computes the dual cell decomposition and the cup product
// pairing of a triangulated closed surface, the algorithms of G5 Chapter 11.
// New checks that a list of triangles is a closed surface and orients the
// triangles when it can, so that the sum of the oriented triangles is the
// fundamental class. DualComplex builds the dual cells, one face for each
// vertex, one edge for each edge and one vertex for each triangle, with
// their boundary matrices (alg:pdual-dual-complex). CocycleBasis finds a basis
// of the 1-cocycles modulo coboundaries by a tree and a cotree, and Pairing
// evaluates the cup products of these cocycles on the fundamental class
// (alg:pdual-pairing).
package duality

import (
	"fmt"
	"sort"

	"github.com/tamnd/math3-handbook/examples/G5/homology"
)

// Surface is a triangulated closed connected surface. C is the simplicial
// complex of homology.Boundary, with the triangles in C.Simplices[2]. When
// the surface is orientable, Sign[t] is +1 or -1 so that the sum of the
// triangles Sign[t] t is a cycle; otherwise Sign is nil.
type Surface struct {
	C    *homology.Complex
	Sign []int

	edge   map[[2]int]int // the index of the edge {a, b}, a < b
	byEdge [][2]int       // the two triangles that contain each edge
}

// Orientable reports whether the triangles have coherent orientations.
func (s *Surface) Orientable() bool { return s.Sign != nil }

func pair(a, b int) [2]int {
	if a > b {
		a, b = b, a
	}
	return [2]int{a, b}
}

// New builds the surface of the triangles, whose vertices are numbered 0, 1,
// ..., V - 1. It returns an error unless each edge lies in exactly two
// triangles, the triangles around each vertex form one cycle, and the
// surface is connected.
func New(facets [][]int) (*Surface, error) {
	c := homology.Boundary(facets)
	if len(c.Simplices) != 3 {
		return nil, fmt.Errorf("the facets are not triangles")
	}
	for i, v := range c.Simplices[0] {
		if v[0] != i {
			return nil, fmt.Errorf("the vertices are not numbered 0, 1, ..., %d", len(c.Simplices[0])-1)
		}
	}
	s := &Surface{C: c, edge: map[[2]int]int{}}
	for i, e := range c.Simplices[1] {
		s.edge[[2]int{e[0], e[1]}] = i
	}
	s.byEdge = make([][2]int, len(c.Simplices[1]))
	count := make([]int, len(c.Simplices[1]))
	for t, tri := range c.Simplices[2] {
		for _, e := range [][2]int{{tri[0], tri[1]}, {tri[1], tri[2]}, {tri[0], tri[2]}} {
			i := s.edge[e]
			if count[i] < 2 {
				s.byEdge[i][count[i]] = t
			}
			count[i]++
		}
	}
	for i, k := range count {
		if k != 2 {
			return nil, fmt.Errorf("the edge %v lies in %d triangles", c.Simplices[1][i], k)
		}
	}
	for v := range c.Simplices[0] {
		if _, err := s.Star(v); err != nil {
			return nil, err
		}
	}
	s.orient()
	if s.Sign == nil && len(s.order()) != len(c.Simplices[2]) {
		return nil, fmt.Errorf("the surface is not connected")
	}
	return s, nil
}

// other returns the triangle across the edge e from the triangle t.
func (s *Surface) other(e, t int) int {
	if s.byEdge[e][0] == t {
		return s.byEdge[e][1]
	}
	return s.byEdge[e][0]
}

// order lists the triangles in the order of a breadth first search from
// triangle 0 through the edges, with the edge to the parent of each.
func (s *Surface) order() []int {
	seen := map[int]bool{0: true}
	out := []int{0}
	for i := 0; i < len(out); i++ {
		t := out[i]
		tri := s.C.Simplices[2][t]
		for _, e := range [][2]int{{tri[0], tri[1]}, {tri[1], tri[2]}, {tri[0], tri[2]}} {
			u := s.other(s.edge[e], t)
			if !seen[u] {
				seen[u] = true
				out = append(out, u)
			}
		}
	}
	return out
}

// orient gives each triangle a sign so that each edge gets opposite signs
// from its two triangles, if it can. The sign of t times its column in D[2]
// is the boundary of the oriented triangle.
func (s *Surface) orient() {
	d := s.C.D[2]
	sign := make([]int, len(s.C.Simplices[2]))
	sign[0] = 1
	queue := []int{0}
	for len(queue) > 0 {
		t := queue[0]
		queue = queue[1:]
		for e := range s.C.Simplices[1] {
			if d[e][t] == 0 {
				continue
			}
			u := s.other(e, t)
			want := -sign[t] * d[e][t] * d[e][u]
			if sign[u] == 0 {
				sign[u] = want
				queue = append(queue, u)
			} else if sign[u] != want {
				return
			}
		}
	}
	for _, x := range sign {
		if x == 0 {
			return
		}
	}
	s.Sign = sign
}

// FundamentalClass returns the cycle sum Sign[t] t as a vector over the
// triangles, or nil when the surface is not orientable.
func (s *Surface) FundamentalClass() []int {
	if s.Sign == nil {
		return nil
	}
	return append([]int(nil), s.Sign...)
}

// positive returns the vertices of triangle t in the order of its
// orientation, rotated so that v comes first. Without an orientation it uses
// the sorted order.
func (s *Surface) positive(t, v int) [3]int {
	tri := s.C.Simplices[2][t]
	p := [3]int{tri[0], tri[1], tri[2]}
	if s.Sign != nil && s.Sign[t] < 0 {
		p = [3]int{tri[0], tri[2], tri[1]}
	}
	for p[0] != v {
		p = [3]int{p[1], p[2], p[0]}
	}
	return p
}

// Star returns the triangles around vertex v in cyclic order: each one
// shares an edge at v with the next. On an oriented surface the order runs
// in the positive sense. It returns an error if the triangles at v do not
// form one cycle.
func (s *Surface) Star(v int) ([]int, error) {
	var at []int
	for t, tri := range s.C.Simplices[2] {
		for _, x := range tri {
			if x == v {
				at = append(at, t)
			}
		}
	}
	if len(at) == 0 {
		return nil, fmt.Errorf("the vertex %d lies in no triangle", v)
	}
	cycle := []int{at[0]}
	t := at[0]
	for {
		p := s.positive(t, v)
		next := s.other(s.edge[pair(v, p[2])], t)
		if s.Sign == nil {
			// without orientations, leave each triangle through the edge it
			// did not enter by
			if len(cycle) >= 2 && next == cycle[len(cycle)-2] {
				next = s.other(s.edge[pair(v, p[1])], t)
			}
		}
		if next == cycle[0] {
			break
		}
		if len(cycle) > len(at) {
			return nil, fmt.Errorf("the link of the vertex %d is not a cycle", v)
		}
		cycle = append(cycle, next)
		t = next
	}
	if len(cycle) != len(at) {
		return nil, fmt.Errorf("the triangles at the vertex %d form more than one cycle", v)
	}
	return cycle, nil
}

// Dual is the dual cell decomposition: Counts are the numbers of dual
// vertices (the triangles), dual edges (the edges) and dual faces (the
// vertices). D1 has one row for each triangle and one column for each edge,
// D2 one row for each edge and one column for each vertex. Faces[v] lists the
// dual vertices around the face of v in cyclic order. When the surface is
// not orientable the entries are 0 and 1, the matrices modulo 2.
type Dual struct {
	Counts [3]int
	D1, D2 homology.Matrix
	Faces  [][]int
}

// DualComplex builds the dual cells (alg:pdual-dual-complex). The dual edge
// of [a, b] runs from the triangle that contains b -> a in its orientation,
// which gives [a, b] the sign -1, to the one that contains a -> b, which gives
// it the sign +1, so that D1 is the transpose of the oriented boundary of the
// triangles. The boundary of the dual face of v is the cycle of dual edges
// around v in the negative sense, so that D2 is minus the transpose of the
// boundary of the edges (eq:pdual-dual-matrices).
func (s *Surface) DualComplex() Dual {
	nv, ne, nt := len(s.C.Simplices[0]), len(s.C.Simplices[1]), len(s.C.Simplices[2])
	d := Dual{Counts: [3]int{nt, ne, nv}, D1: zeros(nt, ne), D2: zeros(ne, nv)}
	for e, ab := range s.C.Simplices[1] {
		t1, t2 := s.byEdge[e][0], s.byEdge[e][1]
		if s.Sign != nil {
			if p := s.positive(t1, ab[0]); p[1] != ab[1] {
				t1, t2 = t2, t1
			}
			d.D1[t1][e], d.D1[t2][e] = 1, -1
		} else {
			d.D1[t1][e], d.D1[t2][e] = 1, 1
		}
	}
	for v := 0; v < nv; v++ {
		star, _ := s.Star(v)
		d.Faces = append(d.Faces, star)
		for _, t := range star {
			p := s.positive(t, v)
			if s.Sign == nil {
				// modulo 2 the boundary of the face is the sum of the
				// edges at v, and each one is an edge of a triangle at v
				d.D2[s.edge[pair(v, p[1])]][v] = 1
				d.D2[s.edge[pair(v, p[2])]][v] = 1
				continue
			}
			e := s.edge[pair(v, p[2])]
			if p[2] < v {
				d.D2[e][v] = -1
			} else {
				d.D2[e][v] = 1
			}
		}
	}
	return d
}

func zeros(r, c int) homology.Matrix {
	m := make(homology.Matrix, r)
	for i := range m {
		m[i] = make([]int, c)
	}
	return m
}

func reduce(x, mod int) int {
	if mod == 0 {
		return x
	}
	return ((x % mod) + mod) % mod
}

// CocycleBasis returns cocycles phi_1, ..., phi_k on the edges whose classes
// form a basis of H^1, with integer values (mod = 0, for an orientable
// surface) or values in Z/2 (mod = 2). Each phi_i is 0 on a spanning tree T
// of the vertices and edges, 1 on the i-th edge outside T and outside a
// spanning tree of the triangles that avoids T (the cotree), and 0 on the
// others. Its values on the cotree are solved from the triangles, from the
// leaves of the cotree inward.
func (s *Surface) CocycleBasis(mod int) ([][]int, error) {
	if mod == 0 && s.Sign == nil {
		return nil, fmt.Errorf("integer cocycles need an orientable surface here")
	}
	nv, ne := len(s.C.Simplices[0]), len(s.C.Simplices[1])
	d1, d2 := s.C.D[1], s.C.D[2]
	inTree := make([]bool, ne)
	seen := map[int]bool{0: true}
	queue := []int{0}
	for len(queue) > 0 {
		v := queue[0]
		queue = queue[1:]
		for e := 0; e < ne; e++ {
			if d1[v][e] == 0 {
				continue
			}
			w := s.C.Simplices[1][e][0] + s.C.Simplices[1][e][1] - v
			if !seen[w] {
				seen[w] = true
				inTree[e] = true
				queue = append(queue, w)
			}
		}
	}
	if len(seen) != nv {
		return nil, fmt.Errorf("the vertices are not connected")
	}
	nt := len(s.C.Simplices[2])
	parent := make([]int, nt) // the cotree edge to the parent, -1 at the root
	inCotree := make([]bool, ne)
	order := []int{0}
	parent[0] = -1
	reached := map[int]bool{0: true}
	for i := 0; i < len(order); i++ {
		t := order[i]
		for e := 0; e < ne; e++ {
			if d2[e][t] == 0 || inTree[e] {
				continue
			}
			u := s.other(e, t)
			if !reached[u] {
				reached[u] = true
				parent[u] = e
				inCotree[e] = true
				order = append(order, u)
			}
		}
	}
	if len(order) != nt {
		return nil, fmt.Errorf("the cotree does not reach each triangle")
	}
	var basis [][]int
	for l := 0; l < ne; l++ {
		if inTree[l] || inCotree[l] {
			continue
		}
		phi := make([]int, ne)
		phi[l] = 1
		for i := len(order) - 1; i > 0; i-- {
			t := order[i]
			pe := parent[t]
			sum := 0
			for e := 0; e < ne; e++ {
				if e != pe {
					sum += d2[e][t] * phi[e]
				}
			}
			phi[pe] = reduce(-sum*d2[pe][t], mod)
		}
		for t := 0; t < nt; t++ {
			sum := 0
			for e := 0; e < ne; e++ {
				sum += d2[e][t] * phi[e]
			}
			if reduce(sum, mod) != 0 {
				return nil, fmt.Errorf("the cochain for the edge %v is not a cocycle", s.C.Simplices[1][l])
			}
		}
		basis = append(basis, phi)
	}
	return basis, nil
}

// Cup returns the value of the cup product phi u psi of two 1-cochains on
// the fundamental class: the sum over the triangles [p, q, r], p < q < r, of
// Sign[t] phi([p, q]) psi([q, r]) (alg:cup-aw). With mod = 2 the signs are 1.
func (s *Surface) Cup(phi, psi []int, mod int) int {
	sum := 0
	for t, tri := range s.C.Simplices[2] {
		eps := 1
		if mod == 0 {
			eps = s.Sign[t]
		}
		sum += eps * phi[s.edge[[2]int{tri[0], tri[1]}]] * psi[s.edge[[2]int{tri[1], tri[2]}]]
	}
	return reduce(sum, mod)
}

// Pairing returns the matrix of the pairing H^1 x H^1 -> Z (mod = 0) or
// Z/2 (mod = 2) on the basis of CocycleBasis (alg:pdual-pairing).
func (s *Surface) Pairing(mod int) (homology.Matrix, error) {
	basis, err := s.CocycleBasis(mod)
	if err != nil {
		return nil, err
	}
	k := len(basis)
	p := zeros(k, k)
	for i := range basis {
		for j := range basis {
			p[i][j] = s.Cup(basis[i], basis[j], mod)
		}
	}
	return p, nil
}

// Det returns the determinant of a square integer matrix by the fraction
// free elimination of Bareiss. The entries here are small, so int64 is
// enough.
func Det(m homology.Matrix) int64 {
	n := len(m)
	a := make([][]int64, n)
	for i := range m {
		a[i] = make([]int64, n)
		for j := range m[i] {
			a[i][j] = int64(m[i][j])
		}
	}
	sign, prev := int64(1), int64(1)
	for k := 0; k < n; k++ {
		if a[k][k] == 0 {
			r := k + 1
			for r < n && a[r][k] == 0 {
				r++
			}
			if r == n {
				return 0
			}
			a[k], a[r] = a[r], a[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				a[i][j] = (a[i][j]*a[k][k] - a[i][k]*a[k][j]) / prev
			}
		}
		prev = a[k][k]
	}
	if n == 0 {
		return 1
	}
	return sign * a[n-1][n-1]
}

// RankMod2 returns the rank of a matrix over Z/2.
func RankMod2(m homology.Matrix) int {
	rows := make([][]int, len(m))
	for i := range m {
		rows[i] = make([]int, len(m[i]))
		for j, x := range m[i] {
			rows[i][j] = reduce(x, 2)
		}
	}
	rank := 0
	for col := 0; len(rows) > 0 && col < len(rows[0]); col++ {
		r := rank
		for r < len(rows) && rows[r][col] == 0 {
			r++
		}
		if r == len(rows) {
			continue
		}
		rows[rank], rows[r] = rows[r], rows[rank]
		for i := range rows {
			if i != rank && rows[i][col] == 1 {
				for j := range rows[i] {
					rows[i][j] ^= rows[rank][j]
				}
			}
		}
		rank++
	}
	return rank
}

// ConnectedSum glues two triangulated surfaces along a triangle: it removes
// the triangle {0, 1, 3} from each and identifies the vertices 0, 1, 3 of the
// second with those of the first. The other vertices of the second are
// numbered na, na + 1, and so on, in increasing order. The result is again
// a simplicial complex: the only edges of the second surface that join two
// of 0, 1, 3 are the edges of the removed triangle, and these are glued to
// those of the first.
func ConnectedSum(a, b [][]int, na int) [][]int {
	cut := func(t []int) bool {
		u := append([]int(nil), t...)
		sort.Ints(u)
		return u[0] == 0 && u[1] == 1 && u[2] == 3
	}
	var out [][]int
	for _, t := range a {
		if !cut(t) {
			out = append(out, t)
		}
	}
	shift := map[int]int{0: 0, 1: 1, 3: 3}
	next := na
	for _, v := range vertices(b) {
		if _, ok := shift[v]; !ok {
			shift[v] = next
			next++
		}
	}
	for _, t := range b {
		if !cut(t) {
			out = append(out, []int{shift[t[0]], shift[t[1]], shift[t[2]]})
		}
	}
	return out
}

func vertices(facets [][]int) []int {
	seen := map[int]bool{}
	var out []int
	for _, t := range facets {
		for _, v := range t {
			if !seen[v] {
				seen[v] = true
				out = append(out, v)
			}
		}
	}
	sort.Ints(out)
	return out
}
