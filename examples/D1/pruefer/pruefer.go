// Package pruefer turns labelled trees into Prüfer codes and back (D1 Chapter 11, alg:pruefer). The vertices are
// 0, ..., n-1, and a tree is a list of n-1 edges.
package pruefer

// Encode returns the Prüfer code of the tree with the vertices 0, ..., n-1, for n >= 2: a list of n-2 vertices.
func Encode(n int, edges [][2]int) []int {
	adj := make([][]int, n)
	deg := make([]int, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
		deg[e[0]]++
		deg[e[1]]++
	}
	removed := make([]bool, n)
	// region encode
	code := make([]int, 0, n-2)
	for len(code) < n-2 {
		leaf := 0
		for removed[leaf] || deg[leaf] != 1 { // find the smallest leaf
			leaf++
		}
		for _, v := range adj[leaf] {
			if !removed[v] { // the one neighbour of the leaf that is left
				code = append(code, v)
				deg[v]--
			}
		}
		removed[leaf] = true
	}
	// endregion
	return code
}

// Decode returns the edges of the tree with the Prüfer code c, on the vertices 0, ..., len(c)+1.
func Decode(c []int) [][2]int {
	n := len(c) + 2
	// region decode
	deg := make([]int, n) // deg[v] = 1 + the number of times v occurs in the rest of the code
	for v := range deg {
		deg[v] = 1
	}
	for _, v := range c {
		deg[v]++
	}
	var edges [][2]int
	for _, v := range c {
		leaf := 0
		for deg[leaf] != 1 { // the smallest vertex that does not occur any more and is not used up
			leaf++
		}
		edges = append(edges, [2]int{leaf, v})
		deg[leaf]-- // the leaf is used up
		deg[v]--
	}
	u := -1
	for w := range deg { // two vertices are left, and they form the last edge
		if deg[w] == 1 {
			if u < 0 {
				u = w
			} else {
				edges = append(edges, [2]int{u, w})
			}
		}
	}
	// endregion
	return edges
}
