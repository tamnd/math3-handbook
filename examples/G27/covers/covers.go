// Package covers has the programs of G27 Chapter 4. It builds covers of the cube [0, m]^n by boxes, the grid cover
// by open cubes and Lebesgue's brick cover in shifted layers, and it computes their order: the largest number of
// members with a common point, minus one.
package covers

import "sort"

// Interval is an interval of the line with ends Lo <= Hi, in units of 1/Scale of the cover. Each end can be open or
// closed.
type Interval struct {
	Lo, Hi         int64
	LoOpen, HiOpen bool
}

// Box is a product of intervals, one for each coordinate.
type Box []Interval

// Cover is a finite family of boxes in [0, m]^Dim. The ends of the intervals are integers in units of 1/Scale.
type Cover struct {
	Dim   int
	Scale int64
	Boxes []Box
}

// meet1 reports whether two intervals have a common point.
func meet1(a, b Interval) bool {
	lo, loOpen := a.Lo, a.LoOpen
	if b.Lo > lo || (b.Lo == lo && b.LoOpen) {
		lo, loOpen = b.Lo, b.LoOpen || (b.Lo == a.Lo && a.LoOpen)
	}
	hi, hiOpen := a.Hi, a.HiOpen
	if b.Hi < hi || (b.Hi == hi && b.HiOpen) {
		hi, hiOpen = b.Hi, b.HiOpen || (b.Hi == a.Hi && a.HiOpen)
	}
	return lo < hi || (lo == hi && !loOpen && !hiOpen)
}

// Meet reports whether two boxes have a common point. Two boxes meet exactly when they meet on each coordinate.
func Meet(a, b Box) bool {
	for i := range a {
		if !meet1(a[i], b[i]) {
			return false
		}
	}
	return true
}

// graph is the intersection graph of the boxes: adj[i][j] reports whether boxes i and j meet.
func (c Cover) graph() [][]bool {
	n := len(c.Boxes)
	adj := make([][]bool, n)
	for i := range adj {
		adj[i] = make([]bool, n)
	}
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			if Meet(c.Boxes[i], c.Boxes[j]) {
				adj[i][j], adj[j][i] = true, true
			}
		}
	}
	return adj
}

// Order is the order of the cover. Finitely many intervals of the line that meet two by two have a common point
// (Helly's theorem on the line): take one interval J whose left end is largest and one interval J' whose right end is
// smallest, where at equal ends an open end counts as larger on the left and smaller on the right; then each interval
// contains the nonempty set J ∩ J'. So boxes that meet two by two have a common point. Hence the sets of members with
// a common point are the cliques of the intersection graph, and the order is the size of a largest clique minus one.
func (c Cover) Order() int {
	adj := c.graph()
	best := 0
	var grow func(size int, cand []int)
	grow = func(size int, cand []int) {
		if size+len(cand) <= best {
			return
		}
		if len(cand) == 0 {
			best = size
			return
		}
		for k, v := range cand {
			if size+len(cand)-k <= best {
				return
			}
			var next []int
			for _, w := range cand[k+1:] {
				if adj[v][w] {
					next = append(next, w)
				}
			}
			grow(size+1, next)
		}
	}
	all := make([]int, len(c.Boxes))
	for i := range all {
		all[i] = i
	}
	grow(0, all)
	return best - 1
}

// FVector counts the sets of members with a common point: entry k is the number of such sets with k + 1 members.
// These sets are the simplices of the nerve. The count grows fast, so use it for small covers only.
func (c Cover) FVector() []int {
	adj := c.graph()
	var f []int
	var grow func(size int, cand []int)
	grow = func(size int, cand []int) {
		for k, v := range cand {
			if len(f) <= size {
				f = append(f, 0)
			}
			f[size]++
			var next []int
			for _, w := range cand[k+1:] {
				if adj[v][w] {
					next = append(next, w)
				}
			}
			grow(size+1, next)
		}
	}
	all := make([]int, len(c.Boxes))
	for i := range all {
		all[i] = i
	}
	grow(0, all)
	return f
}

// Grid is the cover of [0, m]^n by the open cubes (k_1 - 1, k_1 + 1) x ... x (k_n - 1, k_n + 1) with each k_i in
// {0, ..., m}, cut to [0, m]^n. A cube at k_i = 0 or k_i = m keeps the closed end 0 or m.
func Grid(n, m int) Cover {
	c := Cover{Dim: n, Scale: 1}
	k := make([]int, n)
	for {
		b := make(Box, n)
		for i, ki := range k {
			iv := Interval{Lo: int64(ki - 1), Hi: int64(ki + 1), LoOpen: true, HiOpen: true}
			if ki == 0 {
				iv.Lo, iv.LoOpen = 0, false
			}
			if ki == m {
				iv.Hi, iv.HiOpen = int64(m), false
			}
			b[i] = iv
		}
		c.Boxes = append(c.Boxes, b)
		i := 0
		for i < n && k[i] == m {
			k[i] = 0
			i++
		}
		if i == n {
			return c
		}
		k[i]++
	}
}

// Bricks is Lebesgue's cover of [0, m]^n by closed bricks of side 1. For n = 1 the bricks are the intervals [k, k + 1].
// The bricks of dimension d are layers [j, j + 1] in the last coordinate; layer j carries the bricks of dimension
// d - 1, shifted by the vector (2^-(d-1), ..., 1/4, 1/2) when j is odd. The bricks are cut to [0, m]^n, and pieces
// of zero width are left out. The ends are in units of 1/2^n.
func Bricks(n, m int) Cover {
	scale := int64(1) << uint(n)
	c := Cover{Dim: n, Scale: scale}
	top := int64(m) * scale
	var lay func(d int, shift []int64, outer []Interval)
	lay = func(d int, shift []int64, outer []Interval) {
		if d == 0 {
			b := make(Box, n)
			copy(b, outer)
			c.Boxes = append(c.Boxes, b)
			return
		}
		s := shift[d-1]
		for j := int64(-2); j <= int64(m)+1; j++ {
			lo, hi := j*scale+s, (j+1)*scale+s
			if lo < 0 {
				lo = 0
			}
			if hi > top {
				hi = top
			}
			if lo >= hi {
				continue
			}
			inner := make([]int64, d-1)
			copy(inner, shift[:d-1])
			if j%2 != 0 {
				for i := 0; i < d-1; i++ {
					inner[i] += scale >> uint(d-1-i)
				}
			}
			out := append([]Interval{{Lo: lo, Hi: hi}}, outer...)
			lay(d-1, inner, out)
		}
	}
	lay(n, make([]int64, n), nil)
	sort.Slice(c.Boxes, func(a, b int) bool { return less(c.Boxes[a], c.Boxes[b]) })
	return c
}

func less(a, b Box) bool {
	for i := range a {
		if a[i].Lo != b[i].Lo {
			return a[i].Lo < b[i].Lo
		}
	}
	return false
}
