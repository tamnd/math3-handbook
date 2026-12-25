// Package dynkin computes with Cartan matrices: the matrix and the diagram of a base, the matrices of finite type of
// small rank, and the positive roots and the highest root that a Cartan matrix determines. All arithmetic is exact.
package dynkin

import (
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A9/rootsys"
)

// This file serves A9, Chapter 9, "Dynkin diagrams and the classification".

// Matrix is a square matrix of integers. Place (i, j) of a Cartan matrix has <alpha_i, alpha_j>, where the pairing
// <v, a> = 2(v, a)/(a, a) is linear in the first argument.
type Matrix [][]int

// Cartan returns the Cartan matrix of a base.
func Cartan(base []rootsys.Vec) Matrix {
	n := len(base)
	c := make(Matrix, n)
	// region cartan
	for i := range base {
		c[i] = make([]int, n)
		for j := range base {
			c[i][j] = int(rootsys.Pairing(base[i], base[j]).Num().Int64())
		}
	}
	// endregion
	return c
}

// Edge joins the vertices From and To of a Dynkin diagram, numbered from 1, with Lines lines. If Lines > 1, the arrow
// points from From to To, and To is the shorter root. If Lines = 1, then From < To.
type Edge struct{ From, To, Lines int }

// Diagram returns the edges of the Dynkin diagram of a Cartan matrix.
func Diagram(c Matrix) []Edge {
	var edges []Edge
	// region diagram
	for i := range c {
		for j := range i {
			switch lines := c[i][j] * c[j][i]; {
			case lines == 0:
			case c[i][j] < -1: // the root j+1 is shorter
				edges = append(edges, Edge{i + 1, j + 1, lines})
			default:
				edges = append(edges, Edge{j + 1, i + 1, lines})
			}
		}
	}
	// endregion
	return edges
}

// Det returns the determinant of a matrix of integers, by elimination with fractions.
func Det(c Matrix) *big.Rat {
	n := len(c)
	m := make([][]*big.Rat, n)
	for i := range c {
		m[i] = make([]*big.Rat, n)
		for j, x := range c[i] {
			m[i][j] = big.NewRat(int64(x), 1)
		}
	}
	d := big.NewRat(1, 1)
	for i := range m {
		p := i
		for p < n && m[p][i].Sign() == 0 {
			p++
		}
		if p == n {
			return new(big.Rat)
		}
		if p != i {
			m[i], m[p] = m[p], m[i]
			d.Neg(d)
		}
		d.Mul(d, m[i][i])
		for k := i + 1; k < n; k++ {
			q := new(big.Rat).Quo(m[k][i], m[i][i])
			for j := i; j < n; j++ {
				m[k][j] = new(big.Rat).Sub(m[k][j], new(big.Rat).Mul(q, m[i][j]))
			}
		}
	}
	return d
}

// positive reports whether all principal minors of c that use the last row and column are positive.
func positive(c Matrix) bool {
	n := len(c)
	for set := range 1 << (n - 1) {
		var idx []int
		for i := range n - 1 {
			if set>>i&1 == 1 {
				idx = append(idx, i)
			}
		}
		idx = append(idx, n-1)
		minor := make(Matrix, len(idx))
		for a, i := range idx {
			for _, j := range idx {
				minor[a] = append(minor[a], c[i][j])
			}
		}
		if Det(minor).Sign() <= 0 {
			return false
		}
	}
	return true
}

// border returns the matrices with c in the upper left corner and one more row and column, with 2 in the corner and
// with entries 0, -1, -2, -3 that are 0 in pairs.
func border(c Matrix) []Matrix {
	pairs := [][2]int{{0, 0}}
	for a := 1; a <= 3; a++ {
		for b := 1; b <= 3; b++ {
			pairs = append(pairs, [2]int{-a, -b})
		}
	}
	n := len(c)
	rows := []Matrix{{}} // the lists of the first k pairs
	for range n {
		var next []Matrix
		for _, r := range rows {
			for _, p := range pairs {
				next = append(next, append(r[:len(r):len(r)], []int{p[0], p[1]}))
			}
		}
		rows = next
	}
	var out []Matrix
	for _, r := range rows {
		d := make(Matrix, n+1)
		for i := range n {
			d[i] = append(append([]int{}, c[i]...), r[i][0])
			d[n] = append(d[n], r[i][1])
		}
		d[n] = append(d[n], 2)
		out = append(out, d)
	}
	return out
}

// FiniteType returns the matrices of rank n with 2 on the diagonal, entries 0, -1, -2, -3 that are 0 in pairs, and all
// principal minors positive.
func FiniteType(n int) []Matrix {
	// region posdef
	found := []Matrix{{{2}}}
	for range n - 1 {
		var next []Matrix
		for _, c := range found {
			for _, d := range border(c) { // one more row and column
				if positive(d) { // the new principal minors
					next = append(next, d)
				}
			}
		}
		found = next
	}
	return found
	// endregion
}

// Connected reports whether the diagram of c is connected.
func Connected(c Matrix) bool {
	seen := make([]bool, len(c))
	seen[0] = true
	queue := []int{0}
	for k := 0; k < len(queue); k++ {
		for j := range c {
			if c[queue[k]][j] != 0 && !seen[j] {
				seen[j] = true
				queue = append(queue, j)
			}
		}
	}
	return len(queue) == len(c)
}

// permutations calls f with each permutation of 0, ..., n-1.
func permutations(n int, f func([]int)) {
	p := make([]int, 0, n)
	used := make([]bool, n)
	var rec func()
	rec = func() {
		if len(p) == n {
			f(p)
			return
		}
		for i := range n {
			if !used[i] {
				used[i] = true
				p = append(p, i)
				rec()
				p = p[:len(p)-1]
				used[i] = false
			}
		}
	}
	rec()
}

// Canonical returns the smallest string among the matrices that arise from c by one reordering of rows and columns.
func Canonical(c Matrix) string {
	best := ""
	permutations(len(c), func(p []int) {
		s := ""
		for _, i := range p {
			for _, j := range p {
				s += fmt.Sprint(-c[i][j], ",")
			}
		}
		if best == "" || s < best {
			best = s
		}
	})
	return best
}

// Roots holds the positive roots of a Cartan matrix as vectors of coefficients, level by level: Level[k] has the roots
// of height k+1.
type Roots struct {
	Level [][][]int
	in    map[string]bool
}

func key(b []int) string { return fmt.Sprint(b) }

func add(b []int, i, s int) []int {
	d := append([]int{}, b...)
	d[i] += s
	return d
}

// Has reports whether the vector of coefficients b is a positive root.
func (r Roots) Has(b []int) bool { return r.in[key(b)] }

// Count returns the number of positive roots.
func (r Roots) Count() int { return len(r.in) }

// PositiveRoots finds the positive roots from the Cartan matrix, as in the proof that the matrix determines them.
func PositiveRoots(c Matrix) Roots {
	n := len(c)
	r := Roots{in: map[string]bool{}}
	var level [][]int
	for i := range n {
		b := add(make([]int, n), i, 1)
		r.in[key(b)] = true
		level = append(level, b)
	}
	for len(level) > 0 {
		r.Level = append(r.Level, level)
		var next [][]int
		for _, b := range level {
			for i := range n {
				if len(r.Level) == 1 && b[i] == 1 {
					continue // 2 alpha_i is not a root
				}
				down, pairing := 0, 0
				for r.Has(add(b, i, -down-1)) {
					down++
				}
				for j := range n {
					pairing += b[j] * c[j][i]
				}
				if up := add(b, i, 1); down > pairing && !r.Has(up) {
					r.in[key(up)] = true
					next = append(next, up)
				}
			}
		}
		level = next
	}
	return r
}

// Highest returns the highest root of a connected Cartan matrix.
func Highest(c Matrix) []int {
	roots := PositiveRoots(c)
	beta := add(make([]int, len(c)), 0, 1)
	// region highest
	for grown := true; grown; {
		grown = false
		for i := range beta {
			if up := add(beta, i, 1); roots.Has(up) {
				beta, grown = up, true
			}
		}
	}
	// endregion
	return beta
}

// Dim returns the dimension of the semisimple Lie algebra with the Cartan matrix c: the rank and the number of roots.
func Dim(c Matrix) int { return len(c) + 2*PositiveRoots(c).Count() }

// Tree returns the matrix of the tree T(p, q, r), with three arms of p, q and r vertices that share their last vertex.
// All edges are single. The common vertex is the first one.
func Tree(p, q, r int) Matrix {
	n := p + q + r - 2
	c := make(Matrix, n)
	for i := range c {
		c[i] = make([]int, n)
		c[i][i] = 2
	}
	v := 1
	for _, arm := range []int{p, q, r} {
		last := 0
		for range arm - 1 {
			c[last][v], c[v][last] = -1, -1
			last, v = v, v+1
		}
	}
	return c
}
