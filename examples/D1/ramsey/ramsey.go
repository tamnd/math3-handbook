// Package ramsey searches for colorings of the edges of complete graphs and of the integers, for D1, Chapter 14.
// A coloring of the edges of K_n in red and blue is stored as a symmetric matrix with the entries Red and Blue.
package ramsey

// The two colors of an edge.
const (
	Red  = 0
	Blue = 1
)

// newColoring returns an n by n matrix with all entries Red.
func newColoring(n int) [][]int {
	col := make([][]int, n)
	for i := range col {
		col[i] = make([]int, n)
	}
	return col
}

// hasClique reports whether the vertices in cand contain need vertices that are pairwise joined by edges of the
// color c. Only the edges between vertices of cand are read.
func hasClique(col [][]int, cand []int, c, need int) bool {
	if need <= 0 {
		return true
	}
	if len(cand) < need {
		return false
	}
	for k, v := range cand {
		var next []int
		for _, w := range cand[k+1:] {
			if col[v][w] == c {
				next = append(next, w)
			}
		}
		if hasClique(col, next, c, need-1) {
			return true
		}
	}
	return false
}

// closes reports whether the edge {i, j} with i < j and the color c completes a clique of size k in that color.
// The edges among the vertices below j and the edges from j to the vertices below i must be colored already.
func closes(col [][]int, i, j, c, k int) bool {
	var cand []int // the common neighbours w < i of i and j in the color c
	for w := 0; w < i; w++ {
		if col[w][i] == c && col[w][j] == c {
			cand = append(cand, w)
		}
	}
	return hasClique(col, cand, c, k-2)
}

// Search looks for a coloring of the edges of K_n with no red K_s and no blue K_t, for s, t >= 2, by backtracking.
// It returns the coloring and true, or nil and false if there is none.
func Search(n, s, t int) ([][]int, bool) {
	col := newColoring(n)
	var edges [][2]int
	for j := 1; j < n; j++ {
		for i := 0; i < j; i++ {
			edges = append(edges, [2]int{i, j})
		}
	}
	// region search
	size := [2]int{s, t} // the forbidden clique size of each color
	var place func(e int) bool
	place = func(e int) bool {
		if e == len(edges) {
			return true // all edges are colored
		}
		i, j := edges[e][0], edges[e][1]
		for _, c := range []int{Red, Blue} {
			col[i][j], col[j][i] = c, c
			if !closes(col, i, j, c, size[c]) && place(e+1) {
				return true
			}
		}
		return false // both colors fail: go back
	}
	// endregion
	if place(0) {
		return col, true
	}
	return nil, false
}

// Count returns the number of colorings of the edges of K_n with no red K_s and no blue K_t, for s, t >= 2.
func Count(n, s, t int) int {
	col := newColoring(n)
	var edges [][2]int
	for j := 1; j < n; j++ {
		for i := 0; i < j; i++ {
			edges = append(edges, [2]int{i, j})
		}
	}
	size := [2]int{s, t}
	var count func(e int) int
	count = func(e int) int {
		if e == len(edges) {
			return 1
		}
		i, j := edges[e][0], edges[e][1]
		total := 0
		for _, c := range []int{Red, Blue} {
			col[i][j], col[j][i] = c, c
			if !closes(col, i, j, c, size[c]) {
				total += count(e + 1)
			}
		}
		return total
	}
	return count(0)
}

// HasMono reports whether the coloring has a set of k vertices with all edges between them of the color c.
func HasMono(col [][]int, c, k int) bool {
	all := make([]int, len(col))
	for v := range all {
		all[v] = v
	}
	return hasClique(col, all, c, k)
}

// IsGood reports whether the coloring has no red K_s and no blue K_t.
func IsGood(col [][]int, s, t int) bool {
	return !HasMono(col, Red, s) && !HasMono(col, Blue, t)
}

// Circulant returns the coloring of K_n on the vertices 0, ..., n-1 in which the edge {i, j} is red when j - i
// modulo n lies in the set diffs, and blue otherwise. The set should be closed under negation modulo n.
func Circulant(n int, diffs []int) [][]int {
	red := make(map[int]bool)
	for _, d := range diffs {
		red[((d%n)+n)%n] = true
	}
	col := newColoring(n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if i != j && !red[((j-i)%n+n)%n] {
				col[i][j] = Blue
			}
		}
	}
	return col
}

// Paley returns the Paley coloring of K_p for a prime p with p % 4 == 1: the edge {i, j} is red when j - i is a
// nonzero square modulo p.
func Paley(p int) [][]int {
	var squares []int
	for x := 1; x < p; x++ {
		squares = append(squares, x*x%p)
	}
	return Circulant(p, squares)
}

// Schur looks for a coloring of 1, ..., n with r colors such that no x, y and x + y have the same color. It
// returns the colors, with the color of x at the index x-1, and true, or nil and false if there is none.
func Schur(n, r int) ([]int, bool) {
	color := make([]int, n+1) // color[x] for 1 <= x <= n
	var place func(x int) bool
	place = func(x int) bool {
		if x > n {
			return true
		}
		for c := 0; c < r; c++ {
			ok := true
			for y := 1; 2*y <= x; y++ { // x = y + (x - y) with y <= x - y
				if color[y] == c && color[x-y] == c {
					ok = false
					break
				}
			}
			if ok {
				color[x] = c
				if place(x + 1) {
					return true
				}
			}
		}
		return false
	}
	if place(1) {
		return color[1:], true
	}
	return nil, false
}

// SumFree reports whether the set a of positive integers has no x, y, z in it with x + y = z.
func SumFree(a []int) bool {
	in := make(map[int]bool)
	for _, x := range a {
		in[x] = true
	}
	for _, x := range a {
		for _, y := range a {
			if in[x+y] {
				return false
			}
		}
	}
	return true
}
