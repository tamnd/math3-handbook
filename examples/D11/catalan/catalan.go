// Package catalan holds the programs of D11, Chapter 7: the bijections between Dyck words, binary trees and the
// triangulations of a convex polygon, and the good starts of the cycle lemma. A Dyck word is a string of the
// letters U and D. The text quotes the region named parse, in the function Parse.
package catalan

import "sort"

// Tree is a binary tree. The empty tree is nil.
type Tree struct {
	L, R *Tree
}

// Size is the number of nodes of t.
func Size(t *Tree) int {
	if t == nil {
		return 0
	}
	return 1 + Size(t.L) + Size(t.R)
}

// Word is the Dyck word U w(L) D w(R) of the tree t.
func Word(t *Tree) string {
	if t == nil {
		return ""
	}
	return "U" + Word(t.L) + "D" + Word(t.R)
}

// Parse is the inverse of Word. It cuts a Dyck word at its first return to the axis.
func Parse(w string) *Tree {
	// region parse
	if w == "" {
		return nil
	}
	h := 0
	for i, c := range w {
		if c == 'U' {
			h++
		} else {
			h--
		}
		if h == 0 { // the first return: w = U w[1:i] D w[i+1:]
			return &Tree{L: Parse(w[1:i]), R: Parse(w[i+1:])}
		}
	}
	// endregion
	panic("catalan: not a Dyck word")
}

// IsDyck reports whether w has as many letters U as D and no first part with more letters D than U.
func IsDyck(w string) bool {
	h := 0
	for _, c := range w {
		switch c {
		case 'U':
			h++
		case 'D':
			h--
		default:
			return false
		}
		if h < 0 {
			return false
		}
	}
	return h == 0
}

// Dycks lists the Dyck words of length 2n in alphabetical order, with D before U.
func Dycks(n int) []string {
	var out []string
	var grow func(w []byte, up, down int)
	grow = func(w []byte, up, down int) {
		if up == n && down == n {
			out = append(out, string(w))
			return
		}
		if down < up {
			grow(append(w, 'D'), up, down+1)
		}
		if up < n {
			grow(append(w, 'U'), up+1, down)
		}
	}
	grow(make([]byte, 0, 2*n), 0, 0)
	return out
}

// Triangle is a triangle of a polygon, with its three corners in increasing order.
type Triangle [3]int

// Triangulate gives the triangulation of the convex polygon with the corners 0, 1, ..., n+1 that belongs to a tree
// with n nodes. The root is the triangle on the side from 0 to n+1, and its third corner k = 1 + Size(L) splits the
// polygon into the polygons 0, ..., k for L and k, ..., n+1 for R.
func Triangulate(t *Tree) []Triangle {
	var out []Triangle
	var cut func(t *Tree, i, j int)
	cut = func(t *Tree, i, j int) {
		if t == nil {
			return
		}
		k := i + 1 + Size(t.L)
		out = append(out, Triangle{i, k, j})
		cut(t.L, i, k)
		cut(t.R, k, j)
	}
	cut(t, 0, Size(t)+1)
	sort.Slice(out, func(a, b int) bool {
		for c := 0; c < 3; c++ {
			if out[a][c] != out[b][c] {
				return out[a][c] < out[b][c]
			}
		}
		return false
	})
	return out
}

// FromTriangulation is the inverse of Triangulate: it finds the triangle on the side from i to j and goes on in the
// two polygons on its other sides. It returns nil and false when the triangles are not a triangulation.
func FromTriangulation(n int, tri []Triangle) (*Tree, bool) {
	on := map[[2]int]int{} // the side (i, j) of a triangle, to its third corner
	for _, t := range tri {
		on[[2]int{t[0], t[2]}] = t[1]
	}
	used := 0
	var build func(i, j int) (*Tree, bool)
	build = func(i, j int) (*Tree, bool) {
		if j == i+1 {
			return nil, true
		}
		k, ok := on[[2]int{i, j}]
		if !ok || k <= i || k >= j {
			return nil, false
		}
		used++
		l, okl := build(i, k)
		r, okr := build(k, j)
		return &Tree{L: l, R: r}, okl && okr
	}
	t, ok := build(0, n+1)
	return t, ok && used == len(tri)
}

// GoodStarts lists the starts s, with 0 <= s < len(x), from which all the partial sums x[s] + ... + x[s+j-1] taken
// around the circle are positive, for j = 1, ..., len(x).
func GoodStarts(x []int) []int {
	var out []int
	m := len(x)
	for s := 0; s < m; s++ {
		sum, good := 0, true
		for j := 0; j < m && good; j++ {
			sum += x[(s+j)%m]
			good = sum > 0
		}
		if good {
			out = append(out, s)
		}
	}
	return out
}
