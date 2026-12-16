package dict

import "math"

type avlNode struct {
	key, h      int // h is the height of the subtree
	left, right *avlNode
}

// AVL is an AVL tree of distinct integer keys.
// Rotations counts the single rotations; a double rotation counts as two.
type AVL struct {
	root      *avlNode
	n         int
	Rotations int
}

func ht(x *avlNode) int {
	if x == nil {
		return -1
	}
	return x.h
}

func fix(x *avlNode) { x.h = 1 + max(ht(x.left), ht(x.right)) }

// rotateRight lifts the left child y of x: A y B x C becomes A y (B x C).
func (t *AVL) rotateRight(x *avlNode) *avlNode {
	y := x.left
	x.left, y.right = y.right, x
	fix(x)
	fix(y)
	t.Rotations++
	return y
}

// rotateLeft lifts the right child y of x.
func (t *AVL) rotateLeft(x *avlNode) *avlNode {
	y := x.right
	x.right, y.left = y.left, x
	fix(x)
	fix(y)
	t.Rotations++
	return y
}

// Len returns the number of keys in the tree.
func (t *AVL) Len() int { return t.n }

// Height returns the height of the tree, -1 when it is empty.
func (t *AVL) Height() int { return ht(t.root) }

// Insert adds k. It returns false if k is already in the tree.
func (t *AVL) Insert(k int) bool {
	n := t.n
	t.root = t.insert(t.root, k)
	return t.n > n
}

// region avl-insert
func (t *AVL) insert(x *avlNode, k int) *avlNode {
	if x == nil {
		t.n++
		return &avlNode{key: k}
	}
	switch {
	case k < x.key:
		x.left = t.insert(x.left, k)
	case k > x.key:
		x.right = t.insert(x.right, k)
	default:
		return x
	}
	return t.rebalance(x)
}

func (t *AVL) rebalance(x *avlNode) *avlNode {
	fix(x)
	switch ht(x.left) - ht(x.right) {
	case 2: // the left side is too high
		if ht(x.left.left) < ht(x.left.right) {
			x.left = t.rotateLeft(x.left) // first half of a double rotation
		}
		return t.rotateRight(x)
	case -2: // the right side is too high
		if ht(x.right.right) < ht(x.right.left) {
			x.right = t.rotateRight(x.right)
		}
		return t.rotateLeft(x)
	}
	return x
}

// endregion avl-insert

// Search reports whether k is in the tree.
func (t *AVL) Search(k int) bool {
	x := t.root
	for x != nil && x.key != k {
		if k < x.key {
			x = x.left
		} else {
			x = x.right
		}
	}
	return x != nil
}

// Check returns the number of nodes if the tree is a search tree whose stored heights
// are right and whose nodes all have balance -1, 0 or 1, and -1 otherwise.
func (t *AVL) Check() int {
	var count func(x *avlNode, lo, hi int) int
	count = func(x *avlNode, lo, hi int) int {
		if x == nil {
			return 0
		}
		if x.key <= lo || x.key >= hi {
			return -1
		}
		a, b := count(x.left, lo, x.key), count(x.right, x.key, hi)
		d := ht(x.left) - ht(x.right)
		if a < 0 || b < 0 || d < -1 || d > 1 || x.h != 1+max(ht(x.left), ht(x.right)) {
			return -1
		}
		return a + b + 1
	}
	return count(t.root, math.MinInt, math.MaxInt)
}
