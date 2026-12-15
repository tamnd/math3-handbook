// Package graph has the incidence and Laplacian matrices of A1, Chapter 9:
// Markov chains, graphs and differential equations, Section 9.3.
package graph

// Matrix is a dense matrix of float64, stored by rows.
type Matrix [][]float64

// Edge joins the vertices I and J, numbered from 0.
type Edge struct{ I, J int }

func zero(m, n int) Matrix {
	a := make(Matrix, m)
	for i := range a {
		a[i] = make([]float64, n)
	}
	return a
}

// Incidence returns the m by n incidence matrix of a graph with n vertices
// and the m edges: row k has -1 in column I and 1 in column J of edge k.
func Incidence(n int, edges []Edge) Matrix {
	b := zero(len(edges), n)
	for k, e := range edges {
		b[k][e.I], b[k][e.J] = -1, 1
	}
	return b
}

// Laplacian returns the n by n Laplacian matrix L = D - A of a graph with n
// vertices and the given edges, one pass over the edges.
func Laplacian(n int, edges []Edge) Matrix {
	// region laplacian
	l := zero(n, n)
	for _, e := range edges {
		l[e.I][e.I]++ // each edge adds 1 to the degree of its two ends
		l[e.J][e.J]++
		l[e.I][e.J]-- // and -1 in the two places of the adjacency matrix
		l[e.J][e.I]--
	}
	return l
	// endregion
}

// Form returns the quadratic form x^T L x of the Laplacian, computed as the
// sum of (x_J - x_I)^2 over the edges.
func Form(x []float64, edges []Edge) float64 {
	s := 0.0
	for _, e := range edges {
		d := x[e.J] - x[e.I]
		s += d * d
	}
	return s
}

// Components returns the number of connected components and, for each
// vertex, the number of its component, by a search from each vertex that
// is not yet reached.
func Components(n int, edges []Edge) (int, []int) {
	nbrs := make([][]int, n)
	for _, e := range edges {
		nbrs[e.I] = append(nbrs[e.I], e.J)
		nbrs[e.J] = append(nbrs[e.J], e.I)
	}
	comp := make([]int, n)
	for i := range comp {
		comp[i] = -1
	}
	c := 0
	for s := range n {
		if comp[s] >= 0 {
			continue
		}
		stack := []int{s}
		comp[s] = c
		for len(stack) > 0 {
			v := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for _, w := range nbrs[v] {
				if comp[w] < 0 {
					comp[w] = c
					stack = append(stack, w)
				}
			}
		}
		c++
	}
	return c, comp
}
