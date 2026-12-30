// Package ordercomplex has the programs of D13 Chapter 7. It stores a finite abstract complex by the bit masks of its
// faces, computes the reduced Euler characteristic, and builds cones, joins, order complexes and face posets. It
// computes the Mobius function of a finite poset, takes elements with one upper or one lower cover away, searches
// for maps without a fixed point and for shellings, and tests EL-labellings with their falling chains. The tests
// check the theorems of the chapter on every poset with at most six elements.
package ordercomplex

import (
	"math/bits"
	"sort"
)

// Complex is a finite abstract complex on the vertices 0, ..., 63. A face is the bit mask of its vertices. The list
// holds each face once, and it is closed under subsets, so it holds the empty face 0.
type Complex []uint64

// Closure returns the complex of all subsets of the given sets, sorted by size and then by bits. With no sets it
// returns the complex {0}, whose only face is the empty face.
func Closure(sets []uint64) Complex {
	seen := map[uint64]bool{0: true}
	out := Complex{0}
	for _, s := range sets {
		// all submasks of s
		for t := s; ; t = (t - 1) & s {
			if !seen[t] {
				seen[t] = true
				out = append(out, t)
			}
			if t == 0 {
				break
			}
		}
	}
	sort.Slice(out, func(i, j int) bool {
		ci, cj := bits.OnesCount64(out[i]), bits.OnesCount64(out[j])
		if ci != cj {
			return ci < cj
		}
		return out[i] < out[j]
	})
	return out
}

// region euler
// Euler returns the reduced Euler characteristic: the sum of (-1)^dim F over all faces F, with dim F = |F| - 1.
// The empty face has dimension -1 and adds -1.
func Euler(c Complex) int {
	e := 0
	for _, f := range c {
		if bits.OnesCount64(f)%2 == 1 {
			e++ // dimension even
		} else {
			e--
		}
	}
	return e
}

// endregion

// Facets returns the faces that lie in no larger face.
func Facets(c Complex) []uint64 {
	var out []uint64
	for _, f := range c {
		top := true
		for _, g := range c {
			if g != f && f&^g == 0 {
				top = false
				break
			}
		}
		if top {
			out = append(out, f)
		}
	}
	return out
}

// Vertices returns the bit mask of all vertices of c.
func Vertices(c Complex) uint64 {
	var v uint64
	for _, f := range c {
		v |= f
	}
	return v
}

// Cone adds the new vertex a to each face: the result has the faces F and F + a for each face F of c.
func Cone(c Complex, a int) Complex {
	out := append(Complex(nil), c...)
	for _, f := range c {
		out = append(out, f|1<<uint(a))
	}
	return out
}

// Join returns the faces F + G for F in c and G in d. The vertex sets of c and d must be disjoint.
func Join(c, d Complex) Complex {
	var out Complex
	for _, f := range c {
		for _, g := range d {
			out = append(out, f|g)
		}
	}
	return out
}

// Union and Intersection return the union and the intersection of two complexes on the same vertices.
func Union(c, d Complex) Complex { return Closure(append(append([]uint64(nil), c...), d...)) }

func Intersection(c, d Complex) Complex {
	in := map[uint64]bool{}
	for _, f := range d {
		in[f] = true
	}
	var out Complex
	for _, f := range c {
		if in[f] {
			out = append(out, f)
		}
	}
	return out
}

// Poset is a finite poset on 0, ..., N-1. Less[x][y] reports whether x < y.
type Poset struct {
	N    int
	Less [][]bool
}

// NewPoset builds the poset with the strict order less, closed under transitivity.
func NewPoset(n int, less func(x, y int) bool) *Poset {
	p := &Poset{N: n, Less: make([][]bool, n)}
	for x := range n {
		p.Less[x] = make([]bool, n)
		for y := range n {
			p.Less[x][y] = x != y && less(x, y)
		}
	}
	for z := range n {
		for x := range n {
			for y := range n {
				if p.Less[x][z] && p.Less[z][y] {
					p.Less[x][y] = true
				}
			}
		}
	}
	return p
}

// Covers reports whether y covers x.
func (p *Poset) Covers(x, y int) bool {
	if !p.Less[x][y] {
		return false
	}
	for z := range p.N {
		if p.Less[x][z] && p.Less[z][y] {
			return false
		}
	}
	return true
}

// Sub returns the subposet on the elements of the list, renumbered 0, 1, ... in the order of the list.
func (p *Poset) Sub(elems []int) *Poset {
	return NewPoset(len(elems), func(x, y int) bool { return p.Less[elems[x]][elems[y]] })
}

// Open returns the elements z with s < z < t.
func (p *Poset) Open(s, t int) []int {
	var out []int
	for z := range p.N {
		if p.Less[s][z] && p.Less[z][t] {
			out = append(out, z)
		}
	}
	return out
}

// region order
// OrderComplex returns the complex of the chains of p. Bit x stands for the element x, so p has at most 64 elements.
func OrderComplex(p *Poset) Complex {
	out := Complex{0}
	// grow each chain by an element above its top element
	var grow func(top int, c uint64)
	grow = func(top int, c uint64) {
		for y := range p.N {
			if p.Less[top][y] {
				out = append(out, c|1<<uint(y))
				grow(y, c|1<<uint(y))
			}
		}
	}
	for x := range p.N {
		out = append(out, 1<<uint(x))
		grow(x, 1<<uint(x))
	}
	return out
}

// endregion

// Mobius returns the table mu[s][t] of the Mobius function, from mu(s, s) = 1 and the sum of mu(s, z) over
// s <= z <= t equal to 0 for s < t.
func Mobius(p *Poset) [][]int {
	order := Extension(p)
	mu := make([][]int, p.N)
	for _, s := range order {
		mu[s] = make([]int, p.N)
		mu[s][s] = 1
	}
	for _, s := range order {
		for _, t := range order {
			if !p.Less[s][t] {
				continue
			}
			sum := 0
			for z := range p.N {
				if z == s || p.Less[s][z] && p.Less[z][t] {
					sum += mu[s][z]
				}
			}
			mu[s][t] = -sum
		}
	}
	return mu
}

// Extension returns the elements in an order in which each element comes after the elements below it.
func Extension(p *Poset) []int {
	var out []int
	done := make([]bool, p.N)
	for len(out) < p.N {
		for x := range p.N {
			if done[x] {
				continue
			}
			ready := true
			for y := range p.N {
				if p.Less[y][x] && !done[y] {
					ready = false
				}
			}
			if ready {
				done[x] = true
				out = append(out, x)
			}
		}
	}
	return out
}

// FacePoset returns the nonempty faces of c, ordered by strict inclusion, and the list of these faces.
func FacePoset(c Complex) (*Poset, []uint64) {
	var faces []uint64
	for _, f := range c {
		if f != 0 {
			faces = append(faces, f)
		}
	}
	p := NewPoset(len(faces), func(x, y int) bool { return faces[x] != faces[y] && faces[x]&^faces[y] == 0 })
	return p, faces
}

// Product returns the product of two posets, with (a, b) numbered a*q.N + b.
func Product(p, q *Poset) *Poset {
	return NewPoset(p.N*q.N, func(x, y int) bool {
		a, b, c, d := x/q.N, x%q.N, y/q.N, y%q.N
		return x != y && (a == c || p.Less[a][c]) && (b == d || q.Less[b][d])
	})
}

// Chain returns the chain 0 < 1 < ... < n-1.
func Chain(n int) *Poset { return NewPoset(n, func(x, y int) bool { return x < y }) }

// AllNatural calls f on each poset on 0, ..., n-1 in which x < y implies x < y as numbers. Each finite poset is
// isomorphic to at least one of them.
func AllNatural(n int, f func(*Poset)) {
	pairs := [][2]int{}
	for y := range n {
		for x := range y {
			pairs = append(pairs, [2]int{x, y})
		}
	}
	less := make([][]bool, n)
	for x := range n {
		less[x] = make([]bool, n)
	}
	var walk func(k int)
	walk = func(k int) {
		if k == len(pairs) {
			for x := range n {
				for y := range n {
					for z := range n {
						if less[x][y] && less[y][z] && !less[x][z] {
							return
						}
					}
				}
			}
			f(&Poset{N: n, Less: less})
			return
		}
		x, y := pairs[k][0], pairs[k][1]
		less[x][y] = false
		walk(k + 1)
		less[x][y] = true
		walk(k + 1)
		less[x][y] = false
	}
	walk(0)
}
