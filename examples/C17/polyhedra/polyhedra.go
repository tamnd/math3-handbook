// Package polyhedra computes the vertices, edges and graph distances of a
// polyhedron P = {x : Ax <= b} with integer data in exact arithmetic, for
// C17 Chapter 7.
//
// A vertex is the only solution of n tight rows that are linearly
// independent. The package solves each such system with Cramer's rule, where
// each determinant comes from fraction-free (Bareiss) elimination in int64.
// Every product is checked, and an overflow stops the program with a panic,
// so a result is never wrong in silence. The vertices come from a walk along
// the edges from a first vertex. Two vertices span an edge if and only if the
// rows that are tight at both have rank n - 1. Distances in the graph come
// from breadth-first search.
//
// The package also has the ellipsoid method (ellipsoid.go), the bound of Todd
// (todd.go) and the spindles of Santos with one step of the strong d-step
// construction (spindle.go).
package polyhedra

import (
	"fmt"
	"math/bits"
	"sort"
)

// System is the system A x <= b. All rows of A have the same length.
type System struct {
	A [][]int64
	B []int64
}

// Dim returns the number of variables.
func (s System) Dim() int { return len(s.A[0]) }

// Vertex is the point Num/Den with Den > 0 and gcd(Num, Den) = 1. Tight
// holds the rows with equality, in increasing order.
type Vertex struct {
	Num   []int64
	Den   int64
	Tight []int
}

// String writes the vertex with its coordinates as fractions.
func (v Vertex) String() string {
	s := "("
	for j, x := range v.Num {
		if j > 0 {
			s += ", "
		}
		g := gcd(abs(x), v.Den)
		if g == 0 {
			g = 1
		}
		if v.Den/g == 1 {
			s += fmt.Sprint(x / g)
		} else {
			s += fmt.Sprintf("%d/%d", x/g, v.Den/g)
		}
	}
	return s + ")"
}

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// mul returns a*b and panics if the product does not fit in int64.
func mul(a, b int64) int64 {
	hi, lo := bits.Mul64(uint64(abs(a)), uint64(abs(b)))
	if hi != 0 || lo > 1<<62 {
		panic("polyhedra: int64 overflow")
	}
	p := int64(lo)
	if (a < 0) != (b < 0) {
		p = -p
	}
	return p
}

// sub returns a-b and panics on overflow.
func sub(a, b int64) int64 {
	d := a - b
	if (a >= 0) != (b >= 0) && (d >= 0) != (a >= 0) {
		panic("polyhedra: int64 overflow")
	}
	return d
}

func dot(a, x []int64) int64 {
	var s int64
	for j := range a {
		s += mul(a[j], x[j])
	}
	return s
}

// region bareiss
// det returns the determinant of the square matrix m, which it overwrites.
// Bareiss's rule keeps every entry an integer: after step k each entry is a
// minor of order k+1 of the original matrix, so the division is exact.
func det(m [][]int64) int64 {
	n := len(m)
	sign, prev := int64(1), int64(1)
	for k := 0; k < n; k++ {
		if m[k][k] == 0 {
			p := k + 1
			for p < n && m[p][k] == 0 {
				p++
			}
			if p == n {
				return 0
			}
			m[k], m[p] = m[p], m[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				m[i][j] = sub(mul(m[i][j], m[k][k]), mul(m[i][k], m[k][j])) / prev
			}
		}
		prev = m[k][k]
	}
	return sign * m[n-1][n-1]
}

// endregion

// Rank returns the rank of the given rows, by fraction-free elimination.
func Rank(rows [][]int64) int {
	if len(rows) == 0 {
		return 0
	}
	m := make([][]int64, len(rows))
	for i, r := range rows {
		m[i] = append([]int64(nil), r...)
	}
	cols := len(m[0])
	r, prev := 0, int64(1)
	for c := 0; c < cols && r < len(m); c++ {
		p := r
		for p < len(m) && m[p][c] == 0 {
			p++
		}
		if p == len(m) {
			continue
		}
		m[r], m[p] = m[p], m[r]
		for i := r + 1; i < len(m); i++ {
			for j := c + 1; j < cols; j++ {
				m[i][j] = sub(mul(m[i][j], m[r][c]), mul(m[i][c], m[r][j])) / prev
			}
			m[i][c] = 0
		}
		prev = m[r][c]
		r++
	}
	return r
}

// solve returns x = num/den with A_S x = b_S for the rows S, or ok = false
// when these rows are linearly dependent. It uses Cramer's rule.
func (s System) solve(S []int) (num []int64, den int64, ok bool) {
	n := s.Dim()
	m := make([][]int64, n)
	for i, r := range S {
		m[i] = append([]int64(nil), s.A[r]...)
	}
	den = det(m)
	if den == 0 {
		return nil, 0, false
	}
	num = make([]int64, n)
	for j := 0; j < n; j++ {
		for i, r := range S {
			m[i] = append(m[i][:0], s.A[r]...)
			m[i][j] = s.B[r]
		}
		num[j] = det(m)
	}
	if den < 0 {
		den = -den
		for j := range num {
			num[j] = -num[j]
		}
	}
	g := den
	for _, x := range num {
		g = gcd(g, abs(x))
	}
	for j := range num {
		num[j] /= g
	}
	return num, den / g, true
}

// combinations calls f with each set of k elements of {0, ..., m-1}, in
// increasing order, until f returns false. The slice is reused between the
// calls.
func combinations(m, k int, f func([]int) bool) {
	if k > m {
		return
	}
	c := make([]int, k)
	for i := range c {
		c[i] = i
	}
	for f(c) {
		i := k - 1
		for i >= 0 && c[i] == m-k+i {
			i--
		}
		if i < 0 {
			return
		}
		c[i]++
		for j := i + 1; j < k; j++ {
			c[j] = c[j-1] + 1
		}
	}
}

// vertexAt returns the vertex where the n rows S are tight, or ok = false if
// these rows are dependent or their solution violates a row.
func (s System) vertexAt(S []int) (Vertex, bool) {
	num, den, ok := s.solve(S)
	if !ok {
		return Vertex{}, false
	}
	var tight []int
	for i, a := range s.A {
		v, w := dot(a, num), mul(s.B[i], den)
		if v > w {
			return Vertex{}, false
		}
		if v == w {
			tight = append(tight, i)
		}
	}
	return Vertex{Num: num, Den: den, Tight: tight}, true
}

// kernel returns a nonzero integer vector r with <a_k, r> = 0 for the n - 1
// independent rows S, from the cofactors of the matrix of these rows.
func (s System) kernel(S []int) []int64 {
	n := s.Dim()
	r := make([]int64, n)
	m := make([][]int64, n-1)
	for j := 0; j < n; j++ {
		for i, k := range S {
			row := make([]int64, 0, n-1)
			row = append(row, s.A[k][:j]...)
			m[i] = append(row, s.A[k][j+1:]...)
		}
		r[j] = det(m)
		if j%2 == 1 {
			r[j] = -r[j]
		}
	}
	var g int64
	for _, x := range r {
		g = gcd(g, abs(x))
	}
	for j := range r {
		r[j] /= g
	}
	return r
}

// region vertices
// Walk returns the vertices of P = {x : Ax <= b}, sorted by their keys, and
// the extreme rays of the cone {y : Ay <= 0} as primitive integer vectors. P
// must have a vertex, or be empty. A first vertex comes from the first set
// of n rows whose solution satisfies all rows. Then the function walks along
// edges: at a vertex x it takes each set S of n - 1 tight rows of rank
// n - 1, and each direction r with A_S r = 0 that keeps all tight rows. If
// the ray x + t r stays in P, then r is an extreme ray. Otherwise the ray
// ends at a vertex. The graph is connected (Lemma 7.6.2), so the walk
// reaches every vertex, and each extreme ray is the direction of an
// unbounded edge.
func (s System) Walk() ([]Vertex, [][]int64) {
	n := s.Dim()
	var out []Vertex
	combinations(len(s.A), n, func(S []int) bool {
		v, ok := s.vertexAt(S)
		if ok {
			out = append(out, v)
		}
		return !ok
	})
	if len(out) == 0 {
		return nil, nil
	}
	var rays [][]int64
	seen := map[string]bool{fmt.Sprint(out[0].Num, out[0].Den): true}
	for q := 0; q < len(out); q++ {
		x := out[q]
		combinations(len(x.Tight), n-1, func(c []int) bool {
			S := make([]int, n-1)
			for i, k := range c {
				S[i] = x.Tight[k]
			}
			if n > 1 && Rank(s.rows(S)) < n-1 {
				return true
			}
			r := []int64{1}
			if n > 1 {
				r = s.kernel(S)
			}
			for _, sgn := range []int64{1, -1} {
				y, ray, ok := s.shoot(x, S, r, sgn)
				if ray != nil {
					if key := "r" + fmt.Sprint(ray); !seen[key] {
						seen[key] = true
						rays = append(rays, ray)
					}
				}
				if ok {
					key := fmt.Sprint(y.Num, y.Den)
					if !seen[key] {
						seen[key] = true
						out = append(out, y)
					}
				}
			}
			return true
		})
	}
	sort.Slice(out, func(i, j int) bool { return out[i].String() < out[j].String() })
	return out, rays
}

// Vertices returns the vertices of P, as Walk does.
func (s System) Vertices() []Vertex {
	vs, _ := s.Walk()
	return vs
}

// shoot moves from the vertex x in the direction sgn r, where A_S r = 0. If a
// tight row has <a_i, sgn r> > 0, it returns ok = false and no ray. If the
// ray stays in P, it returns the direction as a ray. Otherwise it returns
// the vertex where the ray leaves P.
func (s System) shoot(x Vertex, S []int, r []int64, sgn int64) (Vertex, []int64, bool) {
	best, slack, rate := -1, int64(0), int64(1)
	ti := 0
	for i, a := range s.A {
		ar := sgn * dot(a, r)
		if ti < len(x.Tight) && x.Tight[ti] == i {
			ti++
			if ar > 0 {
				return Vertex{}, nil, false
			}
			continue
		}
		if ar <= 0 {
			continue
		}
		// the ray meets row i at t = sl / (den ar)
		sl := sub(mul(s.B[i], x.Den), dot(a, x.Num))
		if best < 0 || mul(sl, rate) < mul(slack, ar) {
			best, slack, rate = i, sl, ar
		}
	}
	if best < 0 {
		ray := make([]int64, len(r))
		for j := range r {
			ray[j] = sgn * r[j]
		}
		return Vertex{}, ray, false
	}
	y, ok := s.vertexAt(append(append([]int(nil), S...), best))
	return y, nil, ok
}

// endregion

func common(a, b []int) []int {
	var c []int
	i, j := 0, 0
	for i < len(a) && j < len(b) {
		switch {
		case a[i] == b[j]:
			c = append(c, a[i])
			i++
			j++
		case a[i] < b[j]:
			i++
		default:
			j++
		}
	}
	return c
}

func (s System) rows(S []int) [][]int64 {
	r := make([][]int64, len(S))
	for i, k := range S {
		r[i] = s.A[k]
	}
	return r
}

// region graph
// Graph returns the adjacency lists of the graph of the polyhedron: two
// vertices are adjacent if and only if their common tight rows have rank
// n - 1.
func (s System) Graph(vs []Vertex) [][]int {
	n := s.Dim()
	adj := make([][]int, len(vs))
	for i := range vs {
		for j := i + 1; j < len(vs); j++ {
			c := common(vs[i].Tight, vs[j].Tight)
			if len(c) >= n-1 && Rank(s.rows(c)) == n-1 {
				adj[i] = append(adj[i], j)
				adj[j] = append(adj[j], i)
			}
		}
	}
	return adj
}

// Distances returns the graph distance from src to each vertex, with -1 for
// a vertex that cannot be reached.
func Distances(adj [][]int, src int) []int {
	d := make([]int, len(adj))
	for i := range d {
		d[i] = -1
	}
	d[src] = 0
	queue := []int{src}
	for len(queue) > 0 {
		v := queue[0]
		queue = queue[1:]
		for _, w := range adj[v] {
			if d[w] < 0 {
				d[w] = d[v] + 1
				queue = append(queue, w)
			}
		}
	}
	return d
}

// Diameter returns the largest distance between two vertices, or -1 if the
// graph is not connected.
func Diameter(adj [][]int) int {
	best := 0
	for v := range adj {
		for _, x := range Distances(adj, v) {
			if x < 0 {
				return -1
			}
			if x > best {
				best = x
			}
		}
	}
	return best
}

// endregion

// region facets
// FaceDim returns the dimension of the face F where row i is tight, or -1 if
// F is empty. F is the convex hull of its vertices plus the cone of the
// extreme rays r of P with <a_i, r> = 0. A row is tight on all of F if it is
// tight at these vertices and vanishes on these rays, and dim F is n minus
// the rank of these rows. P must have a vertex.
func (s System) FaceDim(i int, vs []Vertex, rays [][]int64) int {
	var pts []Vertex
	for _, v := range vs {
		if contains(v.Tight, i) {
			pts = append(pts, v)
		}
	}
	if len(pts) == 0 {
		return -1
	}
	var eq []int
	for k, a := range s.A {
		ok := true
		for _, v := range pts {
			if !contains(v.Tight, k) {
				ok = false
				break
			}
		}
		for _, r := range rays {
			if ok && dot(s.A[i], r) == 0 && dot(a, r) != 0 {
				ok = false
			}
		}
		if ok {
			eq = append(eq, k)
		}
	}
	return s.Dim() - Rank(s.rows(eq))
}

func contains(t []int, i int) bool {
	k := sort.SearchInts(t, i)
	return k < len(t) && t[k] == i
}

// Facets returns the rows whose tight set is a face of dimension n - 1, one
// row for each facet, for the vertices and rays that Walk returns. Two rows
// give the same facet when they are tight at the same vertices and rays.
func (s System) Facets(vs []Vertex, rays [][]int64) []int {
	seen := map[string]bool{}
	var out []int
	for i := range s.A {
		if s.FaceDim(i, vs, rays) != s.Dim()-1 {
			continue
		}
		key := ""
		for k, v := range vs {
			for _, t := range v.Tight {
				if t == i {
					key += fmt.Sprint(k, " ")
				}
			}
		}
		for _, r := range rays {
			if dot(s.A[i], r) == 0 {
				key += fmt.Sprint(r)
			}
		}
		if !seen[key] {
			seen[key] = true
			out = append(out, i)
		}
	}
	return out
}

// endregion

// Index returns the position of the point num/den in vs, or -1.
func Index(vs []Vertex, num []int64, den int64) int {
	for k, v := range vs {
		ok := true
		for j := range num {
			if mul(v.Num[j], den) != mul(num[j], v.Den) {
				ok = false
				break
			}
		}
		if ok {
			return k
		}
	}
	return -1
}
