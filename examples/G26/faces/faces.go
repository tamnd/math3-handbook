// Package faces computes the face lattices and the face numbers of
// polytopes, as in G26 Chapter 4.
//
// A polytope is given by its vertex-facet table: the vertices are the
// numbers 0, ..., n-1, and each facet is the set of the vertices on it.
// NewLattice closes the facets under intersection and finds all faces with
// their dimensions, so it gives the f-vector. HSimplicial turns the f-vector
// of a simplicial polytope into its h-vector. GaleFacets lists the facets of
// the cyclic polytope C(n, d) by Gale's evenness condition, and
// CyclicFacets finds them from the coordinates, with exact arithmetic in
// math/big. IsShelling tests the recursive definition of a shelling, and
// FO computes the sum of 2^in(v) for an orientation of the graph.
package faces

import (
	"fmt"
	"math/big"
	"sort"
)

// Set is a set of vertices, as a sorted list.
type Set []int

func (s Set) key() string { return fmt.Sprint([]int(s)) }

func meet(a, b Set) Set {
	var c Set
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

func subset(a, b Set) bool { return len(meet(a, b)) == len(a) }

// region lattice

// Lattice is the face lattice of a polytope: its faces as vertex sets,
// with the empty face and the polytope itself, and their dimensions.
type Lattice struct {
	Faces []Set
	Dim   []int
}

// NewLattice finds all faces of the polytope with n vertices and the given
// facets. Each nonempty proper face is an intersection of facets, so the
// faces are the closure of the facets under intersection, with the empty
// set and the whole set. The lattice is graded, so the dimension of a face
// is one less than the length of a longest chain from the empty face to it.
func NewLattice(n int, facets []Set) *Lattice {
	all := make(Set, n)
	for i := range all {
		all[i] = i
	}
	seen := map[string]bool{}
	var faces []Set
	put := func(s Set) {
		if !seen[s.key()] {
			seen[s.key()] = true
			faces = append(faces, s)
		}
	}
	put(Set{})
	put(all)
	for _, f := range facets {
		put(f)
	}
	for i := 2; i < len(faces); i++ {
		for j := 2; j < i; j++ {
			put(meet(faces[i], faces[j]))
		}
	}
	sort.Slice(faces, func(i, j int) bool { return len(faces[i]) < len(faces[j]) })
	dim := make([]int, len(faces))
	for i := range faces {
		dim[i] = -1
		for j := 0; j < i; j++ {
			if len(faces[j]) < len(faces[i]) && subset(faces[j], faces[i]) && dim[j]+1 > dim[i] {
				dim[i] = dim[j] + 1
			}
		}
	}
	return &Lattice{faces, dim}
}

// F returns the f-vector (f_0, ..., f_{d-1}).
func (L *Lattice) F() []int {
	d := L.Dim[len(L.Dim)-1]
	f := make([]int, d)
	for _, k := range L.Dim {
		if k >= 0 && k < d {
			f[k]++
		}
	}
	return f
}

// endregion

// Interval returns the faces H with F in H in G.
func (L *Lattice) Interval(F, G Set) []Set {
	var out []Set
	for _, H := range L.Faces {
		if subset(F, H) && subset(H, G) {
			out = append(out, H)
		}
	}
	return out
}

// FacetsOf returns the facets of the face G: the faces in G of dimension
// one less.
func (L *Lattice) FacetsOf(G Set) []Set {
	k := L.dimOf(G)
	var out []Set
	for i, H := range L.Faces {
		if L.Dim[i] == k-1 && subset(H, G) {
			out = append(out, H)
		}
	}
	return out
}

func (L *Lattice) dimOf(G Set) int {
	for i, H := range L.Faces {
		if H.key() == G.key() {
			return L.Dim[i]
		}
	}
	panic("not a face")
}

// Edges returns the edges of the polytope as pairs of vertices.
func (L *Lattice) Edges() [][2]int {
	var out [][2]int
	for i, H := range L.Faces {
		if L.Dim[i] == 1 {
			out = append(out, [2]int{H[0], H[1]})
		}
	}
	return out
}

func binom(n, k int) int64 {
	if k < 0 || n < k {
		return 0
	}
	return new(big.Int).Binomial(int64(n), int64(k)).Int64()
}

// HSimplicial returns h_0, ..., h_d of a simplicial polytope of dimension
// d from its f-vector (f_0, ..., f_{d-1}), by
// h_i = sum_j (-1)^(i-j) C(d-j, i-j) f_{j-1} with f_{-1} = 1.
func HSimplicial(f []int) []int64 {
	d := len(f)
	fm := func(j int) int64 {
		if j == 0 {
			return 1
		}
		return int64(f[j-1])
	}
	h := make([]int64, d+1)
	for i := 0; i <= d; i++ {
		for j := 0; j <= i; j++ {
			t := binom(d-j, i-j) * fm(j)
			if (i-j)%2 == 1 {
				t = -t
			}
			h[i] += t
		}
	}
	return h
}

// region gale

// Gale reports whether the set S of numbers in 1, ..., n satisfies Gale's
// evenness condition: between any two numbers outside S lies an even
// number of elements of S.
func Gale(n int, S Set) bool {
	in := make([]bool, n+1)
	for _, s := range S {
		in[s] = true
	}
	last, count := 0, 0
	for i := 1; i <= n; i++ {
		switch {
		case in[i]:
			count++
		case last > 0 && count%2 == 1:
			return false
		default:
			last, count = i, 0
		}
	}
	return true
}

// GaleFacets lists the sets of d numbers in 1, ..., n that satisfy Gale's
// condition. By Gale's theorem they are the facets of C(n, d).
func GaleFacets(n, d int) []Set {
	var out []Set
	subsets(n, d, func(S Set) {
		if Gale(n, S) {
			out = append(out, append(Set{}, S...))
		}
	})
	return out
}

// endregion

// subsets calls f on each set of k numbers in 1, ..., n.
func subsets(n, k int, f func(Set)) {
	S := make(Set, 0, k)
	var rec func(int)
	rec = func(start int) {
		if len(S) == k {
			f(S)
			return
		}
		for i := start; i <= n-(k-len(S))+1; i++ {
			S = append(S, i)
			rec(i + 1)
			S = S[:len(S)-1]
		}
	}
	rec(1)
}

// UpperBoundF returns f_{j-1}(C(n, d)) for j = 1, ..., d by the formula of
// the upper bound theorem, with H_i = C(n-d-1+i, i) for i <= d/2 and
// H_i = H_{d-i} above.
func UpperBoundF(n, d int) []int64 {
	H := make([]int64, d+1)
	for i := 0; i <= d; i++ {
		k := i
		if 2*i > d {
			k = d - i
		}
		H[i] = binom(n-d-1+k, k)
	}
	f := make([]int64, d)
	for j := 1; j <= d; j++ {
		for i := 0; i <= j; i++ {
			f[j-1] += binom(d-i, j-i) * H[i]
		}
	}
	return f
}

// det returns the determinant of a square matrix of rationals, by
// Gaussian elimination.
func det(M [][]*big.Rat) *big.Rat {
	n := len(M)
	A := make([][]*big.Rat, n)
	for i := range M {
		A[i] = make([]*big.Rat, n)
		for j := range M[i] {
			A[i][j] = new(big.Rat).Set(M[i][j])
		}
	}
	D := big.NewRat(1, 1)
	for c := 0; c < n; c++ {
		p := -1
		for r := c; r < n; r++ {
			if A[r][c].Sign() != 0 {
				p = r
				break
			}
		}
		if p < 0 {
			return new(big.Rat)
		}
		if p != c {
			A[p], A[c] = A[c], A[p]
			D.Neg(D)
		}
		D.Mul(D, A[c][c])
		for r := c + 1; r < n; r++ {
			t := new(big.Rat).Quo(A[r][c], A[c][c])
			for k := c; k < n; k++ {
				A[r][k].Sub(A[r][k], new(big.Rat).Mul(t, A[c][k]))
			}
		}
	}
	return D
}

// CyclicFacets finds the facets of the hull of the points
// (t, t^2, ..., t^d) for t = 1, ..., n from the coordinates. A set S of d
// points spans a facet if all the other points lie strictly on one side of
// the hyperplane through S; the side is the sign of a determinant.
func CyclicFacets(n, d int) []Set {
	row := func(t int) []*big.Rat {
		r := make([]*big.Rat, d+1)
		x := big.NewRat(1, 1)
		for k := 0; k <= d; k++ {
			r[k] = new(big.Rat).Set(x)
			x.Mul(x, big.NewRat(int64(t), 1))
		}
		return r
	}
	var out []Set
	subsets(n, d, func(S Set) {
		M := make([][]*big.Rat, d+1)
		for i, s := range S {
			M[i] = row(s)
		}
		sign := 0
		for t := 1; t <= n; t++ {
			if contains(S, t) {
				continue
			}
			M[d] = row(t)
			s := det(M).Sign()
			if s == 0 || (sign != 0 && s != sign) {
				return
			}
			sign = s
		}
		out = append(out, append(Set{}, S...))
	})
	return out
}

func contains(S Set, x int) bool {
	for _, s := range S {
		if s == x {
			return true
		}
	}
	return false
}

// region shelling

// IsShelling tests whether the list of facets of the face P is a shelling.
// For a face of dimension 1 each order is one. Otherwise, let B be the set
// of the facets of F_j that lie in an earlier facet. The intersection of
// F_j with the earlier facets is the union of B if each F_i with i < j
// meets F_j inside a member of B, and B must be the beginning of a
// shelling of F_j, not empty for j >= 2.
func (L *Lattice) IsShelling(P Set, order []Set) bool {
	if L.dimOf(P) <= 1 {
		return true
	}
	for j, Fj := range order {
		B, ok := L.contact(Fj, order[:j])
		if !ok || (j > 0 && len(B) == 0) || !L.startsShelling(Fj, B) {
			return false
		}
	}
	return true
}

// contact returns the facets of F that lie in one of the earlier facets,
// and whether the intersection of F with the earlier facets is their union.
func (L *Lattice) contact(F Set, earlier []Set) ([]Set, bool) {
	var B []Set
	for _, G := range L.FacetsOf(F) {
		for _, E := range earlier {
			if subset(G, E) {
				B = append(B, G)
				break
			}
		}
	}
	for _, E := range earlier {
		M := meet(F, E)
		if len(M) == 0 {
			continue
		}
		covered := false
		for _, G := range B {
			if subset(M, G) {
				covered = true
			}
		}
		if !covered {
			return nil, false
		}
	}
	return B, true
}

// startsShelling searches for a shelling of the facets of F whose first
// members are the sets in B, in some order.
func (L *Lattice) startsShelling(F Set, B []Set) bool {
	if L.dimOf(F) <= 1 {
		return true
	}
	facets := L.FacetsOf(F)
	inB := map[string]bool{}
	for _, G := range B {
		inB[G.key()] = true
	}
	used := make([]bool, len(facets))
	var order []Set
	var rec func() bool
	rec = func() bool {
		if len(order) == len(facets) {
			return true
		}
		for i, G := range facets {
			if used[i] || inB[G.key()] != (len(order) < len(B)) {
				continue
			}
			C, ok := L.contact(G, order)
			if !ok || (len(order) > 0 && len(C) == 0) || !L.startsShelling(G, C) {
				continue
			}
			used[i] = true
			order = append(order, G)
			if rec() {
				return true
			}
			order = order[:len(order)-1]
			used[i] = false
		}
		return false
	}
	return rec()
}

// endregion

// FO returns the sum of 2^in(v) over the vertices v, for the orientation
// of the edges in which edge k goes from e[k][0] to e[k][1] if bit k of
// mask is 0 and back if it is 1, and whether the orientation is acyclic.
func FO(n int, e [][2]int, mask int) (int, bool) {
	in := make([]int, n)
	out := make([][]int, n)
	for k, ed := range e {
		a, b := ed[0], ed[1]
		if mask>>k&1 == 1 {
			a, b = b, a
		}
		out[a] = append(out[a], b)
		in[b]++
	}
	sum := 0
	for _, x := range in {
		sum += 1 << x
	}
	// Kahn's method: an orientation is acyclic if all vertices can be
	// removed, each one when no link enters it.
	left := append([]int{}, in...)
	var stack []int
	for v := range left {
		if left[v] == 0 {
			stack = append(stack, v)
		}
	}
	removed := 0
	for len(stack) > 0 {
		v := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		removed++
		for _, w := range out[v] {
			left[w]--
			if left[w] == 0 {
				stack = append(stack, w)
			}
		}
	}
	return sum, removed == n
}
