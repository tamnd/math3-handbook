// Package unionfind holds the disjoint-set structures of D12, Chapter 5: linked lists that relabel the smaller
// list, and forests with union by rank and path compression or path halving. Chapters 6, 7 and 9 import it.
package unionfind

// Mode selects what a find does to the path that it climbs.
type Mode int

const (
	Compress Mode = iota // hang every node of the path below the root
	Halving              // hang every other node of the path below its grandparent
	Plain                // change nothing
)

// Forest is a disjoint-set forest on the elements 0, ..., n-1 with union by rank.
// Steps counts the nodes on the find paths, and Changes counts the parent pointers that are set
// by links and by path compression or path halving.
type Forest struct {
	parent, rank []int
	mode         Mode
	sets         int
	Steps        int
	Changes      int
}

// New returns a forest of n one-element sets, whose finds use the given mode.
func New(n int, mode Mode) *Forest {
	f := &Forest{parent: make([]int, n), rank: make([]int, n), mode: mode, sets: n}
	for x := range f.parent {
		f.parent[x] = x // Make-Set(x)
	}
	return f
}

// Len returns the number of elements, and Sets the number of sets.
func (f *Forest) Len() int  { return len(f.parent) }
func (f *Forest) Sets() int { return f.sets }

// Parent and Rank give read access to the forest, for tests and figures.
func (f *Forest) Parent(x int) int { return f.parent[x] }
func (f *Forest) Rank(x int) int   { return f.rank[x] }

// Find returns the root of the tree of x.
func (f *Forest) Find(x int) int {
	switch f.mode {
	case Halving:
		return f.findHalving(x)
	case Plain:
		f.Steps++
		for f.parent[x] != x {
			x = f.parent[x]
			f.Steps++
		}
		return x
	}
	// region find
	root := x
	f.Steps++
	for f.parent[root] != root { // climb to the root
		root = f.parent[root]
		f.Steps++
	}
	for f.parent[x] != root { // path compression: hang each node of the path below the root
		next := f.parent[x]
		f.parent[x] = root
		f.Changes++
		x = next
	}
	return root
	// endregion find
}

func (f *Forest) findHalving(x int) int {
	// region halving
	f.Steps++
	for f.parent[x] != x {
		p := f.parent[x]
		g := f.parent[p]
		if g != p { // hang x below its grandparent and jump there
			f.parent[x] = g
			f.Changes++
			f.Steps++
		}
		f.Steps++
		x = g
	}
	return x
	// endregion halving
}

// Union joins the sets of x and y. It reports whether they were different sets.
func (f *Forest) Union(x, y int) bool {
	// region union
	r, s := f.Find(x), f.Find(y)
	if r == s {
		return false
	}
	if f.rank[r] < f.rank[s] { // the root of smaller rank goes below the other
		r, s = s, r
	}
	f.parent[s] = r
	if f.rank[r] == f.rank[s] {
		f.rank[r]++
	}
	// endregion union
	f.Changes++
	f.sets--
	return true
}

// Same reports whether x and y lie in one set.
func (f *Forest) Same(x, y int) bool { return f.Find(x) == f.Find(y) }
