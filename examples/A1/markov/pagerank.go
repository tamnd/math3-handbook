package markov

// Google returns the PageRank matrix G = alpha M + (1 - alpha)/n J of a web
// with the pages 0, ..., n-1, where links[j] lists the pages that page j
// links to. Column j of M gives 1/d to each of the d pages that j links
// to; a page with no links gives 1/n to every page. J is the matrix of 1s.
func Google(n int, links [][]int, alpha float64) Matrix {
	// region matrix
	g := make(Matrix, n)
	for i := range g {
		g[i] = make([]float64, n)
	}
	for j := range n {
		for i := range n {
			g[i][j] = (1 - alpha) / float64(n) // the jump to a random page
		}
		if len(links[j]) == 0 { // a page with no links: jump anywhere
			for i := range n {
				g[i][j] += alpha / float64(n)
			}
			continue
		}
		for _, i := range links[j] {
			g[i][j] += alpha / float64(len(links[j]))
		}
	}
	return g
	// endregion
}

// PageRank runs the power method on the PageRank matrix g from the uniform
// vector, until two steps differ by at most tol. It returns the ranks and
// the number of steps.
func PageRank(g Matrix, tol float64, max int) ([]float64, int) {
	// region power
	n := len(g)
	x := make([]float64, n)
	for i := range x {
		x[i] = 1 / float64(n) // start with the uniform vector
	}
	return Iterate(g, x, tol, max) // the entries stay positive and add up to 1
	// endregion
}
