package np

// VerifyClique checks the certificate c: k distinct vertices of g, pairwise adjacent.
func VerifyClique(g Graph, k int, c []int) bool {
	// region verify-clique
	if len(c) != k {
		return false
	}
	for i, u := range c {
		if u < 0 || u >= len(g) {
			return false
		}
		for _, v := range c[:i] {
			if u == v || !g[u][v] { // distinct and adjacent
				return false
			}
		}
	}
	return true
	// endregion verify-clique
}

// VerifyHamiltonian checks the certificate c: an order of all the vertices of g
// in which consecutive vertices, and the last and the first, are adjacent.
func VerifyHamiltonian(g Graph, c []int) bool {
	// region verify-hamiltonian
	n := len(g)
	if n < 3 || len(c) != n {
		return false
	}
	seen := make([]bool, n)
	for i, v := range c {
		if v < 0 || v >= n || seen[v] {
			return false
		}
		seen[v] = true
		if !g[v][c[(i+1)%n]] {
			return false
		}
	}
	return true
	// endregion verify-hamiltonian
}

// VerifySubsetSum checks the certificate c: distinct indices of a whose items sum to t.
func VerifySubsetSum(a []int, t int, c []int) bool {
	// region verify-subset-sum
	used := make([]bool, len(a))
	sum := 0
	for _, i := range c {
		if i < 0 || i >= len(a) || used[i] {
			return false
		}
		used[i] = true
		sum += a[i]
	}
	return sum == t
	// endregion verify-subset-sum
}
