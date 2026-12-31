// Package roots computes the roots of a Kac-Moody algebra by the Weyl group. The real roots come from the simple
// roots by reflections, and the imaginary roots come from the set K of Chapter 4 by reflections. Elements of the
// Weyl group are stored as the images of the simple roots, and for an untwisted affine matrix the package builds
// the translations t_beta on the dual space. Integer vectors are exact; the invariant form uses math/big.
package roots

import (
	"fmt"
	"sort"

	"github.com/tamnd/math3-handbook/examples/A20/cartan"
)

// This file serves A20, Chapter 4, "Real and imaginary roots and the Weyl group".

// Root is an element of the root lattice Q, written by its coefficients on the simple roots.
type Root []int

func (v Root) key() string { return fmt.Sprint([]int(v)) }

// Height returns the sum of the coefficients.
func Height(v Root) int {
	s := 0
	for _, x := range v {
		s += x
	}
	return s
}

// Positive reports whether v is nonzero with all coefficients at least 0.
func Positive(v Root) bool {
	nonzero := false
	for _, x := range v {
		if x < 0 {
			return false
		}
		if x != 0 {
			nonzero = true
		}
	}
	return nonzero
}

// Negative reports whether -v is positive.
func Negative(v Root) bool {
	w := make(Root, len(v))
	for i, x := range v {
		w[i] = -x
	}
	return Positive(w)
}

// region reflect
// Pair returns <v, alpha_i^vee> = sum_j a_ij v_j, since <alpha_j, alpha_i^vee> = a_ij.
func Pair(a cartan.Matrix, v Root, i int) int {
	s := 0
	for j, x := range v {
		s += a[i][j] * x
	}
	return s
}

// Reflect returns r_i(v) = v - <v, alpha_i^vee> alpha_i.
func Reflect(a cartan.Matrix, i int, v Root) Root {
	w := append(Root(nil), v...)
	w[i] -= Pair(a, v, i)
	return w
}

// endregion reflect

// raise closes a set of positive roots under the reflections that raise the height, up to the height h.
func raise(a cartan.Matrix, start []Root, h int) []Root {
	seen := map[string]bool{}
	var out, queue []Root
	for _, v := range start {
		if Height(v) <= h && !seen[v.key()] {
			seen[v.key()] = true
			queue = append(queue, v)
		}
	}
	for len(queue) > 0 {
		v := queue[0]
		queue = queue[1:]
		out = append(out, v)
		for i := range a {
			if Pair(a, v, i) < 0 {
				w := Reflect(a, i, v)
				if Height(w) <= h && !seen[w.key()] {
					seen[w.key()] = true
					queue = append(queue, w)
				}
			}
		}
	}
	sortRoots(out)
	return out
}

func sortRoots(v []Root) {
	sort.Slice(v, func(p, q int) bool {
		if hp, hq := Height(v[p]), Height(v[q]); hp != hq {
			return hp < hq
		}
		for k := range v[p] {
			if v[p][k] != v[q][k] {
				return v[p][k] > v[q][k]
			}
		}
		return false
	})
}

// region real
// RealRoots returns the positive real roots of height at most h. A positive real root other than alpha_i has some
// <beta, alpha_i^vee> > 0, so r_i lowers its height; hence each one is reached from a simple root by reflections
// that raise the height, and the search never needs a root above h.
func RealRoots(a cartan.Matrix, h int) []Root {
	var simple []Root
	for i := range a {
		v := make(Root, len(a))
		v[i] = 1
		simple = append(simple, v)
	}
	return raise(a, simple, h)
}

// endregion real

// connected reports whether the support of v is connected in the diagram of a.
func connected(a cartan.Matrix, v Root) bool {
	var supp []int
	for i, x := range v {
		if x != 0 {
			supp = append(supp, i)
		}
	}
	if len(supp) == 0 {
		return false
	}
	reached := map[int]bool{supp[0]: true}
	stack := []int{supp[0]}
	for len(stack) > 0 {
		i := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, j := range supp {
			if !reached[j] && a[i][j] != 0 {
				reached[j] = true
				stack = append(stack, j)
			}
		}
	}
	return len(reached) == len(supp)
}

// region imaginary
// InK reports whether v lies in K: v is positive, its support is connected, and <v, alpha_i^vee> <= 0 for all i.
func InK(a cartan.Matrix, v Root) bool {
	if !Positive(v) || !connected(a, v) {
		return false
	}
	for i := range a {
		if Pair(a, v, i) > 0 {
			return false
		}
	}
	return true
}

// ImaginaryRoots returns the positive imaginary roots of height at most h: the elements of K of height at most h,
// and their images under the reflections that raise the height.
func ImaginaryRoots(a cartan.Matrix, h int) []Root {
	var k []Root
	for _, v := range vectors(len(a), h) {
		if InK(a, v) {
			k = append(k, v)
		}
	}
	return raise(a, k, h)
}

// endregion imaginary

// vectors lists the positive vectors with n entries and height at most h.
func vectors(n, h int) []Root {
	var out []Root
	var rec func(prefix Root, left int)
	rec = func(prefix Root, left int) {
		if len(prefix) == n {
			if Positive(prefix) {
				out = append(out, append(Root(nil), prefix...))
			}
			return
		}
		for x := 0; x <= left; x++ {
			rec(append(prefix, x), left-x)
		}
	}
	rec(nil, h)
	return out
}

// region weyl
// Elem is an element w of the Weyl group, stored as the images w(alpha_1), ..., w(alpha_n). The action on the root
// lattice is faithful, since an element that fixes every simple root has length 0.
type Elem []Root

// Identity returns the unit element for the matrix a.
func Identity(a cartan.Matrix) Elem {
	w := make(Elem, len(a))
	for i := range a {
		w[i] = make(Root, len(a))
		w[i][i] = 1
	}
	return w
}

// Act returns w(v).
func (w Elem) Act(v Root) Root {
	out := make(Root, len(w))
	for j, x := range v {
		for k := range out {
			out[k] += x * w[j][k]
		}
	}
	return out
}

// LeftMul returns r_i w.
func LeftMul(a cartan.Matrix, i int, w Elem) Elem {
	out := make(Elem, len(w))
	for j := range w {
		out[j] = Reflect(a, i, w[j])
	}
	return out
}

func (w Elem) key() string { return fmt.Sprint(w) }

// Ball returns the elements of length at most m, each with its length, found by a search on words.
func Ball(a cartan.Matrix, m int) ([]Elem, []int) {
	id := Identity(a)
	seen := map[string]bool{id.key(): true}
	elems, lengths := []Elem{id}, []int{0}
	layer := []Elem{id}
	for l := 1; l <= m; l++ {
		var next []Elem
		for _, w := range layer {
			for i := range a {
				u := LeftMul(a, i, w)
				if !seen[u.key()] {
					seen[u.key()] = true
					next = append(next, u)
					elems, lengths = append(elems, u), append(lengths, l)
				}
			}
		}
		layer = next
	}
	return elems, lengths
}

// Inversions counts the positive real roots alpha of height at most h with w(alpha) negative.
func Inversions(a cartan.Matrix, w Elem, h int) int {
	n := 0
	for _, v := range RealRoots(a, h) {
		if Negative(w.Act(v)) {
			n++
		}
	}
	return n
}

// endregion weyl
