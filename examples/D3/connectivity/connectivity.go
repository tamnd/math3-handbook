// Package connectivity finds the blocks and the cut vertices of a graph by the low-points of one depth-first search
// (D3 Chapter 1, alg:kcon-blocks), and an ear decomposition of a 2-connected graph from a depth-first tree
// (alg:kcon-ears). The graphs are those of package graphs (D1 Chapter 9).
package connectivity

import (
	"sort"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// Blocks returns the blocks of g, each as its sorted list of vertices, and the sorted cut vertices. An isolated
// vertex is a block by itself. The search numbers the vertices in the order in which it reaches them (pre) and
// computes low[v], the least number that the subtree of v reaches by one back edge. A stack holds the edges of the
// blocks that are not complete yet.
func Blocks(g *graphs.Graph) (blocks [][]int, cuts []int) {
	n := g.N()
	pre, low := make([]int, n), make([]int, n)
	for v := range pre {
		pre[v] = -1
	}
	isCut := make([]bool, n)
	var stack [][2]int
	t := 0
	// region blocks
	var visit func(u, p int)
	visit = func(u, p int) {
		pre[u], low[u] = t, t
		t++
		children := 0
		for _, v := range g.Neighbors(u) {
			switch {
			case pre[v] == -1: // a tree edge from u down to v
				stack = append(stack, [2]int{u, v})
				children++
				visit(v, u)
				low[u] = min(low[u], low[v])
				if low[v] >= pre[u] { // nothing below v climbs above u: a block ends at u
					if p != -1 || children > 1 {
						isCut[u] = true
					}
					blocks = append(blocks, pop(&stack, [2]int{u, v}))
				}
			case v != p && pre[v] < pre[u]: // a back edge from u up to v
				stack = append(stack, [2]int{u, v})
				low[u] = min(low[u], pre[v])
			}
		}
	}
	// endregion
	for s := 0; s < n; s++ {
		if pre[s] == -1 {
			visit(s, -1)
			if g.Degree(s) == 0 {
				blocks = append(blocks, []int{s})
			}
		}
	}
	for v, c := range isCut {
		if c {
			cuts = append(cuts, v)
		}
	}
	sort.Slice(blocks, func(i, j int) bool { return less(blocks[i], blocks[j]) })
	return blocks, cuts
}

// pop takes the edges off the stack down to the edge e, and returns their sorted ends.
func pop(stack *[][2]int, e [2]int) []int {
	in := map[int]bool{}
	for {
		f := (*stack)[len(*stack)-1]
		*stack = (*stack)[:len(*stack)-1]
		in[f[0]], in[f[1]] = true, true
		if f == e {
			break
		}
	}
	var vs []int
	for v := range in {
		vs = append(vs, v)
	}
	sort.Ints(vs)
	return vs
}

func less(a, b []int) bool {
	for i := 0; i < len(a) && i < len(b); i++ {
		if a[i] != b[i] {
			return a[i] < b[i]
		}
	}
	return len(a) < len(b)
}

// Ears returns an ear decomposition of a 2-connected graph g with at least three vertices: a cycle, as a list that
// starts and ends at one vertex, and then paths, each with its two ends on the earlier ears and its other vertices
// new. It is the chain decomposition of a depth-first tree: for each vertex v in the order of the search and each
// back edge from v down to w, it goes from v to w and then up the tree until it meets a vertex that an earlier
// chain has visited. If g is not 2-connected, the result is not an ear decomposition.
func Ears(g *graphs.Graph) [][]int {
	n := g.N()
	pre, parent := make([]int, n), make([]int, n)
	for v := range pre {
		pre[v], parent[v] = -1, -1
	}
	var order []int
	var visit func(u int)
	visit = func(u int) {
		pre[u] = len(order)
		order = append(order, u)
		for _, v := range g.Neighbors(u) {
			if pre[v] == -1 {
				parent[v] = u
				visit(v)
			}
		}
	}
	visit(0)
	var ears [][]int
	// region ears
	visited := make([]bool, n)
	for _, v := range order {
		for _, w := range g.Neighbors(v) {
			if pre[w] < pre[v] || parent[w] == v {
				continue // only the back edges from v down to a descendant w
			}
			visited[v] = true
			ear := []int{v, w}
			for x := w; !visited[x]; x = parent[x] { // climb the tree to a visited vertex
				visited[x] = true
				ear = append(ear, parent[x])
			}
			ears = append(ears, ear)
		}
	}
	// endregion
	return ears
}
