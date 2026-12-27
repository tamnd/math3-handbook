package flows

// CutTree returns the edges of a Gomory-Hu tree of a graph. The capacity of a tree edge vw is the capacity of a
// smallest cut between v and w, and the two parts of the tree without vw are the sides of such a cut. The function also
// returns the number of the computations of a flow.
func CutTree(n int, edges []Edge) (tree []Edge, flows int) {
	class := make([]int, n) // the class of each vertex; at the start all vertices are in the class 0
	var links []Edge        // the edges of the tree on the classes 0, …, size−1
	for size := 1; size < n; size++ {
		x, p, q := pair(class)
		branch := branches(x, size, links)
		// region gomory-hu
		group := make([]int, n) // the vertex of the contracted graph to which v belongs
		for v, c := range class {
			if c == x {
				group[v] = size + v // a vertex of the class x stays as it is
			} else {
				group[v] = branch[c] // each branch of the tree at x becomes one vertex
			}
		}
		var small []Edge
		for _, e := range edges {
			small = append(small, Edge{group[e.U], group[e.V], e.Cap})
		}
		r, _, _ := Dinitz(TwoWays(size+n, small), size+p, size+q)
		side := r.Reach(size + p) // the side of p in a smallest cut between p and q
		value := CutValue(small, side)
		for v, c := range class { // the vertices of x on the side of q form the new class
			if c == x && !side[size+v] {
				class[v] = size
			}
		}
		// endregion
		for i, l := range links { // a branch on the side of q now hangs on the new class
			if l.U == x && !side[l.V] {
				links[i].U = size
			} else if l.V == x && !side[l.U] {
				links[i].V = size
			}
		}
		links = append(links, Edge{x, size, value})
		flows++
	}
	at := make([]int, n)
	for v, c := range class {
		at[c] = v
	}
	for _, l := range links {
		tree = append(tree, Edge{at[l.U], at[l.V], l.Cap})
	}
	return tree, flows
}

// pair returns a class with at least two vertices, and two of them.
func pair(class []int) (x, p, q int) {
	for q, c := range class {
		for p := range q {
			if class[p] == c {
				return c, p, q
			}
		}
	}
	panic("each class has one vertex")
}

// branches returns, for each class other than x, the neighbor of x through which the tree leads to it.
func branches(x, size int, links []Edge) []int {
	branch := make([]int, size)
	for c := range branch {
		branch[c] = -1
	}
	branch[x] = x
	for range size {
		for _, l := range links {
			for _, d := range [][2]int{{l.U, l.V}, {l.V, l.U}} {
				if from, to := d[0], d[1]; branch[to] < 0 && branch[from] >= 0 {
					branch[to] = branch[from]
					if from == x {
						branch[to] = to
					}
				}
			}
		}
	}
	return branch
}

// CutValue returns the sum of the capacities of the edges with exactly one end in the set.
func CutValue(edges []Edge, in []bool) int {
	sum := 0
	for _, e := range edges {
		if in[e.U] != in[e.V] {
			sum += e.Cap
		}
	}
	return sum
}

// OnPath returns the smallest capacity of an edge on the path from v to w in a tree with n vertices.
func OnPath(n int, tree []Edge, v, w int) int {
	low := make([]int, n)
	low[v] = Infinite
	for range n {
		for _, e := range tree {
			if low[e.U] > 0 && low[e.V] == 0 && e.V != v {
				low[e.V] = min(low[e.U], e.Cap)
			} else if low[e.V] > 0 && low[e.U] == 0 && e.U != v {
				low[e.U] = min(low[e.V], e.Cap)
			}
		}
	}
	return low[w]
}
