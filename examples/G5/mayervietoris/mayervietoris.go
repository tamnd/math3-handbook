// Package mayervietoris computes with finite simplicial complexes, as in
// G5 Chapter 7. A complex is given by its facets, each a list of vertex
// numbers; all faces of the facets belong to it. Subdivide forms the
// barycentric subdivision (alg:exc-subdivide). Betti finds the Betti
// numbers over the rationals from the ranks of the boundary matrices, and
// Sequence finds the numbers of the Mayer-Vietoris sequence of two
// subcomplexes and checks the rank formula (alg:exc-mv). All arithmetic is
// exact, with math/big.Rat.
package mayervietoris

import (
	"fmt"
	"math/big"
	"sort"
	"strconv"
	"strings"
)

// Complex is a finite simplicial complex. Faces[n] lists the n-simplices,
// each as a sorted list of vertices, in lexicographic order.
type Complex struct {
	Faces [][][]int
	index []map[string]int
}

func key(s []int) string {
	parts := make([]string, len(s))
	for i, v := range s {
		parts[i] = strconv.Itoa(v)
	}
	return strings.Join(parts, ",")
}

func less(a, b []int) bool {
	for i := range a {
		if i >= len(b) {
			return false
		}
		if a[i] != b[i] {
			return a[i] < b[i]
		}
	}
	return len(a) < len(b)
}

// New returns the complex of all faces of the given facets. A facet must
// not repeat a vertex.
func New(facets [][]int) *Complex {
	seen := map[string]bool{}
	var faces [][][]int
	for _, f := range facets {
		s := append([]int(nil), f...)
		sort.Ints(s)
		for i := 1; i < len(s); i++ {
			if s[i] == s[i-1] {
				panic(fmt.Sprintf("mayervietoris: facet %v repeats a vertex", f))
			}
		}
		// all nonempty subsets of s
		for m := 1; m < 1<<len(s); m++ {
			var sub []int
			for i, v := range s {
				if m&(1<<i) != 0 {
					sub = append(sub, v)
				}
			}
			k := key(sub)
			if seen[k] {
				continue
			}
			seen[k] = true
			for len(faces) < len(sub) {
				faces = append(faces, nil)
			}
			faces[len(sub)-1] = append(faces[len(sub)-1], sub)
		}
	}
	c := &Complex{Faces: faces}
	for n := range faces {
		sort.Slice(faces[n], func(i, j int) bool { return less(faces[n][i], faces[n][j]) })
		idx := map[string]int{}
		for i, s := range faces[n] {
			idx[key(s)] = i
		}
		c.index = append(c.index, idx)
	}
	return c
}

// Dim is the largest dimension of a simplex, or -1 for the empty complex.
func (c *Complex) Dim() int { return len(c.Faces) - 1 }

// Counts returns the numbers of simplices of dimensions 0 to Dim.
func (c *Complex) Counts() []int {
	out := make([]int, len(c.Faces))
	for n, f := range c.Faces {
		out[n] = len(f)
	}
	return out
}

// Euler is the alternating sum of the counts.
func (c *Complex) Euler() int {
	chi := 0
	for n, f := range c.Faces {
		if n%2 == 0 {
			chi += len(f)
		} else {
			chi -= len(f)
		}
	}
	return chi
}

// Index returns the position of the simplex s in Faces, and false if s is
// not a simplex of c.
func (c *Complex) Index(s []int) (int, bool) {
	n := len(s) - 1
	if n < 0 || n >= len(c.index) {
		return 0, false
	}
	i, ok := c.index[n][key(s)]
	return i, ok
}

// vec is a sparse vector over the rationals.
type vec map[int]*big.Rat

func lead(v vec) int {
	c := -1
	for k := range v {
		if c < 0 || k < c {
			c = k
		}
	}
	return c
}

// echelon holds rows in echelon form, keyed by their smallest column,
// where they have the entry 1.
type echelon struct{ piv map[int]vec }

func newEchelon() *echelon { return &echelon{piv: map[int]vec{}} }

// reduce subtracts rows of e from v while the smallest column of v is
// below limit and holds a pivot. It returns the smallest column left.
func (e *echelon) reduce(v vec, limit int) int {
	for {
		c := lead(v)
		if c < 0 || c >= limit {
			return c
		}
		p, ok := e.piv[c]
		if !ok {
			return c
		}
		coef := new(big.Rat).Set(v[c])
		for k, x := range p {
			t := new(big.Rat).Mul(coef, x)
			if y, ok := v[k]; ok {
				y.Sub(y, t)
				if y.Sign() == 0 {
					delete(v, k)
				}
			} else {
				v[k] = t.Neg(t)
			}
		}
	}
}

// add reduces v and keeps it as a new row if it is not zero below limit.
// It reports whether the rank grew.
func (e *echelon) add(v vec, limit int) bool {
	c := e.reduce(v, limit)
	if c < 0 || c >= limit {
		return false
	}
	inv := new(big.Rat).Inv(v[c])
	for _, x := range v {
		x.Mul(x, inv)
	}
	e.piv[c] = v
	return true
}

const noLimit = int(^uint(0) >> 1)

// boundary returns the boundary of the n-simplex s as a vector indexed by
// the (n-1)-simplices of c, with the columns shifted by off.
func (c *Complex) boundary(s []int, off int) vec {
	v := vec{}
	if len(s) < 2 {
		return v
	}
	for i := range s {
		face := append(append([]int(nil), s[:i]...), s[i+1:]...)
		j, ok := c.Index(face)
		if !ok {
			panic("mayervietoris: a face is missing")
		}
		sign := int64(1)
		if i%2 == 1 {
			sign = -1
		}
		v[j+off] = big.NewRat(sign, 1)
	}
	return v
}

func (c *Complex) count(n int) int {
	if n < 0 || n >= len(c.Faces) {
		return 0
	}
	return len(c.Faces[n])
}

// rank is the rank of the boundary map from n-chains to (n-1)-chains.
func (c *Complex) rank(n int) int {
	if n < 1 || n >= len(c.Faces) {
		return 0
	}
	e := newEchelon()
	r := 0
	for _, s := range c.Faces[n] {
		if e.add(c.boundary(s, 0), noLimit) {
			r++
		}
	}
	return r
}

// Betti returns the Betti numbers b_0 to b_dim of c over the rationals,
// b_n = c_n - r_n - r_(n+1), with r_n the rank of the n-th boundary map.
func Betti(c *Complex) []int {
	out := make([]int, len(c.Faces))
	for n := range out {
		out[n] = c.count(n) - c.rank(n) - c.rank(n+1)
	}
	return out
}

// cycles returns a basis of the n-cycles of c over the rationals, each a
// vector indexed by the n-simplices of c. Each boundary row carries a tag
// column for its simplex; a row whose boundary part reduces to zero gives
// a cycle in its tag part.
func (c *Complex) cycles(n int) []vec {
	m := c.count(n - 1)
	e := newEchelon()
	var out []vec
	for i, s := range c.Faces[n] {
		v := c.boundary(s, 0)
		v[m+i] = big.NewRat(1, 1)
		if !e.add(v, m) {
			z := vec{}
			for k, x := range v {
				z[k-m] = x
			}
			out = append(out, z)
		}
	}
	return out
}

// Row holds the numbers of one degree n of a Mayer-Vietoris sequence.
type Row struct {
	N               int
	BAB, BA, BB, BX int // Betti numbers of A ∩ B, A, B and X
	Phi             int // the rank of Phi in degree n
	Predicted       int // b_n(X) by the rank formula
}

// Sequence takes two complexes A and B by their facets, forms X = A ∪ B
// and the complex A ∩ B of the common faces, and returns one Row for each
// degree up to the dimension of X (alg:exc-mv). Predicted is
// b_n(A) + b_n(B) - Phi_n + b_(n-1)(A ∩ B) - Phi_(n-1).
func Sequence(a, b [][]int) []Row {
	ca, cb := New(a), New(b)
	cx := New(append(append([][]int(nil), a...), b...))
	var common [][]int
	for _, f := range ca.Faces {
		for _, s := range f {
			if _, ok := cb.Index(s); ok {
				common = append(common, s)
			}
		}
	}
	cab := New(common)
	bab, ba, bb, bx := Betti(cab), Betti(ca), Betti(cb), Betti(cx)
	at := func(b []int, n int) int {
		if n < 0 || n >= len(b) {
			return 0
		}
		return b[n]
	}
	rows := make([]Row, cx.Dim()+1)
	for n := range rows {
		rows[n] = Row{N: n, BAB: at(bab, n), BA: at(ba, n), BB: at(bb, n), BX: at(bx, n)}
		if n <= cab.Dim() {
			rows[n].Phi = phi(cab, ca, cb, n)
		}
	}
	for n := range rows {
		prev := 0
		if n > 0 {
			prev = rows[n-1].BAB - rows[n-1].Phi
		}
		rows[n].Predicted = rows[n].BA + rows[n].BB - rows[n].Phi + prev
	}
	return rows
}

// phi is the rank of Phi: H_n(A ∩ B) -> H_n(A) ⊕ H_n(B). It is the rank
// of the vectors (z, -z) for the cycles z of A ∩ B together with the
// boundaries of A and of B, minus the rank of these boundaries.
func phi(cab, ca, cb *Complex, n int) int {
	off := ca.count(n)
	e := newEchelon()
	if n+1 < len(ca.Faces) {
		for _, s := range ca.Faces[n+1] {
			e.add(ca.boundary(s, 0), noLimit)
		}
	}
	if n+1 < len(cb.Faces) {
		for _, s := range cb.Faces[n+1] {
			e.add(cb.boundary(s, off), noLimit)
		}
	}
	r := 0
	for _, z := range cab.cycles(n) {
		v := vec{}
		for k, x := range z {
			s := cab.Faces[n][k]
			i, _ := ca.Index(s)
			j, _ := cb.Index(s)
			v[i] = new(big.Rat).Set(x)
			v[off+j] = new(big.Rat).Neg(x)
		}
		if e.add(v, noLimit) {
			r++
		}
	}
	return r
}

// Subdivide returns the facets of the barycentric subdivision of the
// complex of the given facets (alg:exc-subdivide). The vertices of the
// subdivision are the faces of the complex, numbered in the order of
// New(facets).Faces, dimension by dimension. A facet of dimension d gives
// the (d+1)! chains of faces, one for each order of its vertices.
func Subdivide(facets [][]int) [][]int {
	c := New(facets)
	id := map[string]int{}
	next := 0
	for _, f := range c.Faces {
		for _, s := range f {
			id[key(s)] = next
			next++
		}
	}
	var out [][]int
	for _, f := range facets {
		s := append([]int(nil), f...)
		sort.Ints(s)
		permute(s, 0, func(p []int) {
			chain := make([]int, len(p))
			for i := range p {
				sub := append([]int(nil), p[:i+1]...)
				sort.Ints(sub)
				chain[i] = id[key(sub)]
			}
			out = append(out, chain)
		})
	}
	return out
}

func permute(p []int, k int, visit func([]int)) {
	if k == len(p) {
		visit(p)
		return
	}
	for i := k; i < len(p); i++ {
		p[k], p[i] = p[i], p[k]
		permute(p, k+1, visit)
		p[k], p[i] = p[i], p[k]
	}
}
