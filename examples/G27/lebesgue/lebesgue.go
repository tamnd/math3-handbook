// Package lebesgue has the programs of G27 Chapter 6. It colours the cells of an N x N grid of the square I^2 and
// reads each colour c as the closed set F_c, the union of the closed cells of colour c. It checks the face condition
// of Lebesgue's covering theorem, finds the points in three members, sorts the members into the groups of the proof
// in Section 6.4, and labels a subdivision of the simplex as that proof does. All arithmetic is with integers.
package lebesgue

import (
	"math/rand/v2"
	"sort"
)

// Cover is a colouring of the grid. Cell[i][j] is the colour of the closed cell [i/N, (i+1)/N] x [j/N, (j+1)/N],
// a number in 0, ..., K-1. The first coordinate runs from the face A_1 (x = 0) to B_1 (x = 1), and the second from
// A_2 (y = 0) to B_2 (y = 1).
type Cover struct {
	N, K int
	Cell [][]int
}

// New returns a cover whose cells all have colour 0.
func New(n, k int) *Cover {
	c := &Cover{N: n, K: k, Cell: make([][]int, n)}
	for i := range c.Cell {
		c.Cell[i] = make([]int, n)
	}
	return c
}

// Valid reports whether each cell has a colour in range and no set F_c meets two opposite faces of the square.
func (c *Cover) Valid() bool {
	left, right := make([]bool, c.K), make([]bool, c.K)
	bottom, top := make([]bool, c.K), make([]bool, c.K)
	for i := 0; i < c.N; i++ {
		for j := 0; j < c.N; j++ {
			col := c.Cell[i][j]
			if col < 0 || col >= c.K {
				return false
			}
			left[col] = left[col] || i == 0
			right[col] = right[col] || i == c.N-1
			bottom[col] = bottom[col] || j == 0
			top[col] = top[col] || j == c.N-1
		}
	}
	for col := 0; col < c.K; col++ {
		if (left[col] && right[col]) || (bottom[col] && top[col]) {
			return false
		}
	}
	return true
}

// Members returns the sorted distinct colours of the cells that contain the grid vertex (i/N, j/N), for
// 0 <= i, j <= N. These are the sets F_c that contain the vertex.
func (c *Cover) Members(i, j int) []int {
	seen := map[int]bool{}
	for _, a := range []int{i - 1, i} {
		for _, b := range []int{j - 1, j} {
			if a >= 0 && a < c.N && b >= 0 && b < c.N {
				seen[c.Cell[a][b]] = true
			}
		}
	}
	out := make([]int, 0, len(seen))
	for col := range seen {
		out = append(out, col)
	}
	sort.Ints(out)
	return out
}

// TriplePoints returns the grid vertices (i, j), meaning (i/N, j/N), that lie in at least three sets F_c, in the
// order of i and then j. A point inside a cell lies in one set and a point inside an edge in at most two, so these
// are all the points of the square in three or more members.
func (c *Cover) TriplePoints() [][2]int {
	var out [][2]int
	for i := 0; i <= c.N; i++ {
		for j := 0; j <= c.N; j++ {
			if len(c.Members(i, j)) >= 3 {
				out = append(out, [2]int{i, j})
			}
		}
	}
	return out
}

// Order returns the order of the cover: the largest number of sets F_c with a common point, minus one. The largest
// number is reached at a grid vertex.
func (c *Cover) Order() int {
	best := 0
	for i := 0; i <= c.N; i++ {
		for j := 0; j <= c.N; j++ {
			best = max(best, len(c.Members(i, j)))
		}
	}
	return best - 1
}

// Groups returns the group of each colour, as in the proof of Lebesgue's covering theorem: 1 if F_c meets A_1,
// else 2 if F_c meets A_2, else 0. A colour with no cell gets -1.
func (c *Cover) Groups() []int {
	g := make([]int, c.K)
	used := make([]bool, c.K)
	for i := 0; i < c.N; i++ {
		for j := 0; j < c.N; j++ {
			used[c.Cell[i][j]] = true
		}
	}
	for j := 0; j < c.N; j++ {
		g[c.Cell[0][j]] = 1
	}
	for i := 0; i < c.N; i++ {
		if col := c.Cell[i][0]; g[col] != 1 {
			g[col] = 2
		}
	}
	for col := range g {
		if !used[col] {
			g[col] = -1
		}
	}
	return g
}

// cells returns the indices i with i/N <= p/q <= (i+1)/N, for 0 <= p/q <= 1 and q > 0.
func (c *Cover) cells(p, q int) []int {
	var out []int
	for i := 0; i < c.N; i++ {
		if i*q <= c.N*p && c.N*p <= (i+1)*q {
			out = append(out, i)
		}
	}
	return out
}

// groupsAt returns which groups cover the point (px/q, py/q) of the square.
func (c *Cover) groupsAt(px, py, q int, g []int) [3]bool {
	var in [3]bool
	for _, i := range c.cells(px, q) {
		for _, j := range c.cells(py, q) {
			in[g[c.Cell[i][j]]] = true
		}
	}
	return in
}

// Label returns the label of the point t = (a, b, m - a - b)/m of the simplex Delta^2, with a, b >= 0 and
// a + b <= m: the least j with t_j > 0 such that psi(t) lies in a member of group j. Here
// psi(t) = (1 - t_1/M(t), 1 - t_2/M(t)), with M(t) the largest coordinate. It returns -1 if no j serves, which
// the KKM condition of Section 6.4 rules out for a valid cover.
func (c *Cover) Label(a, b, m int) int {
	t := [3]int{a, b, m - a - b}
	big := max(t[0], t[1], t[2])
	in := c.groupsAt(big-t[1], big-t[2], big, c.Groups())
	for j := 0; j < 3; j++ {
		if t[j] > 0 && in[j] {
			return j
		}
	}
	return -1
}

// FullyLabelled returns the small triangles of the subdivision of Delta^2 with m parts on each side whose three
// vertices have the labels 0, 1 and 2. A triangle is given by its three vertices (a, b).
func (c *Cover) FullyLabelled(m int) [][3][2]int {
	lab := make([][]int, m+1)
	for a := 0; a <= m; a++ {
		lab[a] = make([]int, m+1-a)
		for b := 0; a+b <= m; b++ {
			lab[a][b] = c.Label(a, b, m)
		}
	}
	full := func(p, q, r [2]int) bool {
		var seen [3]bool
		for _, v := range [][2]int{p, q, r} {
			l := lab[v[0]][v[1]]
			if l < 0 {
				return false
			}
			seen[l] = true
		}
		return seen[0] && seen[1] && seen[2]
	}
	var out [][3][2]int
	for a := 0; a < m; a++ {
		for b := 0; a+b < m; b++ {
			up := [3][2]int{{a, b}, {a + 1, b}, {a, b + 1}}
			if full(up[0], up[1], up[2]) {
				out = append(out, up)
			}
			if a+b+2 <= m {
				down := [3][2]int{{a + 1, b}, {a, b + 1}, {a + 1, b + 1}}
				if full(down[0], down[1], down[2]) {
					out = append(out, down)
				}
			}
		}
	}
	return out
}

// RandomCover draws a valid cover with n >= 2 and k >= 4. Each colour forbids one of the faces A_1, B_1 and one of
// A_2, B_2; the colours 0 to 3 take the four kinds, and the others take a random kind. Each cell then takes a colour,
// uniformly among the colours that its sides on the boundary allow.
func RandomCover(n, k int, r *rand.Rand) *Cover {
	c := New(n, k)
	noLeft, noBottom := make([]bool, k), make([]bool, k)
	for col := 0; col < k; col++ {
		if col < 4 {
			noLeft[col], noBottom[col] = col&1 == 1, col&2 == 2
		} else {
			noLeft[col], noBottom[col] = r.IntN(2) == 1, r.IntN(2) == 1
		}
	}
	allowed := make([]int, 0, k)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			allowed = allowed[:0]
			for col := 0; col < k; col++ {
				if (i == 0 && noLeft[col]) || (i == n-1 && !noLeft[col]) {
					continue
				}
				if (j == 0 && noBottom[col]) || (j == n-1 && !noBottom[col]) {
					continue
				}
				allowed = append(allowed, col)
			}
			c.Cell[i][j] = allowed[r.IntN(len(allowed))]
		}
	}
	return c
}

// FourSets returns the cover of Example 6.4 (four rectangles) on the grid with N = 6: F_1 = [0, 2/3] x [0, 1/2],
// F_2 = [2/3, 1] x [0, 1/2], F_3 = [0, 1/3] x [1/2, 1] and F_4 = [1/3, 1] x [1/2, 1], as the colours 0 to 3.
func FourSets() *Cover {
	c := New(6, 4)
	for i := 0; i < 6; i++ {
		for j := 0; j < 6; j++ {
			switch {
			case j < 3 && i < 4:
				c.Cell[i][j] = 0
			case j < 3:
				c.Cell[i][j] = 1
			case i < 2:
				c.Cell[i][j] = 2
			default:
				c.Cell[i][j] = 3
			}
		}
	}
	return c
}
