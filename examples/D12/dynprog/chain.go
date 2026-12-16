package dynprog

import "fmt"

// MatrixChain returns the least number of scalar multiplications for the product
// A_1 ... A_n, where A_i is d[i-1] x d[i], and the order as a parenthesized string.
func MatrixChain(d []int) (int, string) {
	n := len(d) - 1
	m := make([][]int, n+1) // m[i][j] is the least cost of A_i ... A_j
	s := make([][]int, n+1) // s[i][j] is the best split k
	for i := range m {
		m[i] = make([]int, n+1)
		s[i] = make([]int, n+1)
	}
	// region matrix-chain
	for l := 2; l <= n; l++ { // the length of the chain
		for i := 1; i+l-1 <= n; i++ {
			j := i + l - 1
			m[i][j] = -1
			for k := i; k < j; k++ { // split as (A_i ... A_k)(A_k+1 ... A_j)
				q := m[i][k] + m[k+1][j] + d[i-1]*d[k]*d[j]
				if m[i][j] < 0 || q < m[i][j] {
					m[i][j], s[i][j] = q, k
				}
			}
		}
	}
	// endregion matrix-chain
	var paren func(i, j int) string
	paren = func(i, j int) string {
		if i == j {
			return fmt.Sprintf("A%d", i)
		}
		return "(" + paren(i, s[i][j]) + paren(s[i][j]+1, j) + ")"
	}
	if n == 0 {
		return 0, ""
	}
	return m[1][n], paren(1, n)
}

// OptimalBST returns the least expected number of comparisons of a search tree for the
// keys 1, ..., n, searched with the weights p[1..n] (p[0] is unused), in O(n^3) steps.
// The cost of a tree is the sum of p[k] times the depth of key k, with the root at depth 1.
func OptimalBST(p []float64) float64 {
	n := len(p) - 1
	e := make([][]float64, n+2) // e[i][j] is the least cost of a tree on the keys i, ..., j
	w := make([][]float64, n+2) // w[i][j] = p[i] + ... + p[j]
	for i := range e {
		e[i] = make([]float64, n+2)
		w[i] = make([]float64, n+2)
	}
	// region optimal-bst
	for l := 1; l <= n; l++ {
		for i := 1; i+l-1 <= n; i++ {
			j := i + l - 1
			w[i][j] = w[i][j-1] + p[j]
			e[i][j] = -1
			for r := i; r <= j; r++ { // the root r: each key goes one level deeper
				q := e[i][r-1] + e[r+1][j] + w[i][j]
				if e[i][j] < 0 || q < e[i][j] {
					e[i][j] = q
				}
			}
		}
	}
	// endregion optimal-bst
	return e[1][n]
}
