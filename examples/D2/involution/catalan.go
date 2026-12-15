package involution

import "strings"

// DyckPaths returns all Dyck paths of semilength n as words in U and D, in
// lexicographic order.
func DyckPaths(n int) []string {
	var out []string
	var walk func(w []byte, up, down int)
	walk = func(w []byte, up, down int) {
		if up == n && down == n {
			out = append(out, string(w))
			return
		}
		if down < up {
			walk(append(w, 'D'), up, down+1)
		}
		if up < n {
			walk(append(w, 'U'), up+1, down)
		}
	}
	walk(nil, 0, 0)
	return out
}

// A Tree is a plane tree: a root with an ordered list of subtrees.
type Tree struct {
	Kids []*Tree
}

// Edges returns the number of edges of the tree.
func (t *Tree) Edges() int {
	e := 0
	for _, k := range t.Kids {
		e += 1 + k.Edges()
	}
	return e
}

// TreeToDyck returns the contour word of the tree: walk around the tree from
// the root, and write U for each step away from the root and D for each step
// back.
func TreeToDyck(t *Tree) string {
	var b strings.Builder
	var walk func(t *Tree)
	walk = func(t *Tree) {
		for _, k := range t.Kids {
			b.WriteByte('U')
			walk(k)
			b.WriteByte('D')
		}
	}
	walk(t)
	return b.String()
}

// DyckToTree is the inverse of TreeToDyck: U goes down to a new last child,
// and D goes back up to the parent.
func DyckToTree(w string) *Tree {
	root := &Tree{}
	path := []*Tree{root}
	for _, c := range w {
		top := path[len(path)-1]
		if c == 'U' {
			k := &Tree{}
			top.Kids = append(top.Kids, k)
			path = append(path, k)
		} else {
			path = path[:len(path)-1]
		}
	}
	return root
}

// NCToDyck sends a partition of {1, ..., n}, given by the block of each
// element (block[i-1] is the block of i, numbered in any way), to a word:
// for i = 1, ..., n, write U once for each element of the block of i when i
// is the least element of its block, and then write D.
func NCToDyck(block []int) string {
	size := map[int]int{}
	for _, b := range block {
		size[b]++
	}
	seen := map[int]bool{}
	var w strings.Builder
	for _, b := range block {
		if !seen[b] {
			seen[b] = true
			w.WriteString(strings.Repeat("U", size[b]))
		}
		w.WriteByte('D')
	}
	return w.String()
}

// DyckToNC is the inverse of NCToDyck on noncrossing partitions. Before the
// i-th letter D stands a run of b letters U. If b > 0, then i opens a new
// block with b elements; otherwise i joins the open block that was opened
// last. A block closes when it has all its elements. The blocks are
// numbered 0, 1, ... in the order of their least elements.
func DyckToNC(w string) []int {
	type open struct{ id, room int }
	var stack []open
	var block []int
	run, next := 0, 0
	// region dyck-to-nc
	for _, c := range w {
		if c == 'U' {
			run++
			continue
		}
		if run > 0 { // i is the least element of a block with run elements
			block = append(block, next)
			if run > 1 {
				stack = append(stack, open{next, run - 1})
			}
			next++
		} else { // i joins the block opened last
			top := &stack[len(stack)-1]
			block = append(block, top.id)
			top.room--
			if top.room == 0 {
				stack = stack[:len(stack)-1]
			}
		}
		run = 0
	}
	// endregion
	return block
}

// Noncrossing reports whether the partition has no a < b < c < d with a and
// c in one block and b and d in another block.
func Noncrossing(block []int) bool {
	n := len(block)
	for a := 0; a < n; a++ {
		for b := a + 1; b < n; b++ {
			for c := b + 1; c < n; c++ {
				for d := c + 1; d < n; d++ {
					if block[a] == block[c] && block[b] == block[d] && block[a] != block[b] {
						return false
					}
				}
			}
		}
	}
	return true
}

// SetPartitions returns all partitions of {1, ..., n} as restricted growth
// words: block[0] = 0, and block[i] is at most 1 plus the largest earlier
// value. So the blocks are numbered in the order of their least elements.
func SetPartitions(n int) [][]int {
	var out [][]int
	var grow func(w []int, top int)
	grow = func(w []int, top int) {
		if len(w) == n {
			out = append(out, append([]int(nil), w...))
			return
		}
		for b := 0; b <= top+1; b++ {
			nt := top
			if b > top {
				nt = b
			}
			grow(append(w, b), nt)
		}
	}
	if n == 0 {
		return [][]int{{}}
	}
	grow([]int{0}, 0)
	return out
}
