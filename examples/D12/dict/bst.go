package dict

type node struct {
	key         int
	left, right *node
}

// BST is a binary search tree of distinct integer keys, with no balancing.
type BST struct {
	root *node
	n    int
}

// Len returns the number of keys in the tree.
func (t *BST) Len() int { return t.n }

// Search reports whether k is in the tree.
func (t *BST) Search(k int) bool {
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

// Insert adds k as a new leaf. It returns false if k is already in the tree.
func (t *BST) Insert(k int) bool {
	p := &t.root
	for *p != nil {
		switch {
		case k < (*p).key:
			p = &(*p).left
		case k > (*p).key:
			p = &(*p).right
		default:
			return false
		}
	}
	*p = &node{key: k}
	t.n++
	return true
}

// Delete removes k. It returns false if k is not in the tree.
// region bst-delete
func (t *BST) Delete(k int) bool {
	p := &t.root // p points to the link that holds the current node
	for *p != nil && (*p).key != k {
		if k < (*p).key {
			p = &(*p).left
		} else {
			p = &(*p).right
		}
	}
	x := *p
	if x == nil {
		return false
	}
	switch {
	case x.left == nil:
		*p = x.right
	case x.right == nil:
		*p = x.left
	default: // two children: take the successor y, the leftmost node of the right subtree
		q := &x.right
		for (*q).left != nil {
			q = &(*q).left
		}
		y := *q
		*q = y.right // y has no left child
		x.key = y.key
	}
	t.n--
	return true
}

// endregion bst-delete

// Keys returns the keys in the order of an in-order traversal.
func (t *BST) Keys() []int {
	var out []int
	var walk func(*node)
	walk = func(x *node) {
		if x != nil {
			walk(x.left)
			out = append(out, x.key)
			walk(x.right)
		}
	}
	walk(t.root)
	return out
}

// Height returns the height of the tree: -1 for the empty tree, 0 for one node.
func (t *BST) Height() int { return height(t.root) }

func height(x *node) int {
	if x == nil {
		return -1
	}
	return 1 + max(height(x.left), height(x.right))
}

// TotalDepth returns the sum of the depths of the nodes.
func (t *BST) TotalDepth() int {
	var sum func(*node, int) int
	sum = func(x *node, d int) int {
		if x == nil {
			return 0
		}
		return d + sum(x.left, d+1) + sum(x.right, d+1)
	}
	return sum(t.root, 0)
}
