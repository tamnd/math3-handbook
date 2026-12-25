// Package harmonic solves the discrete Dirichlet problem on a grid of squares
// and counts the discrete harmonic 1-forms of a surface glued from squares,
// the algorithms of G6 Chapter 4. Relax repeats the averaging over the four
// neighbours (alg:hodg-relax). HarmonicDim computes a dimension as a corank
// with exact fractions (alg:hodg-discrete-hodge).
package harmonic

import (
	"fmt"
	"math"
	"math/big"
)

// region relax

// Relax changes the values u[i][j] at the inner points of a rectangular grid
// until no value moves by more than tol in a sweep. The values at the
// boundary stay. It returns the number of sweeps.
func Relax(u [][]float64, tol float64) int {
	for sweep := 1; ; sweep++ {
		move := 0.0
		for i := 1; i < len(u)-1; i++ {
			for j := 1; j < len(u[i])-1; j++ {
				m := (u[i-1][j] + u[i+1][j] + u[i][j-1] + u[i][j+1]) / 4
				move = max(move, math.Abs(m-u[i][j]))
				u[i][j] = m
			}
		}
		if move <= tol {
			return sweep
		}
	}
}

// endregion

// Energy returns the discrete Dirichlet energy, the sum of the squares of the
// differences along the edges of the grid.
func Energy(u [][]float64) float64 {
	e := 0.0
	for i := range u {
		for j := range u[i] {
			if i+1 < len(u) {
				e += (u[i+1][j] - u[i][j]) * (u[i+1][j] - u[i][j])
			}
			if j+1 < len(u[i]) {
				e += (u[i][j+1] - u[i][j]) * (u[i][j+1] - u[i][j])
			}
		}
	}
	return e
}

// Surface is a closed surface glued from squares. Edge e runs from the vertex
// Edges[e][0] to Edges[e][1]. The boundary of a square is a list of four
// sides: k stands for the edge k in its direction, and ^k for the edge k
// against its direction.
type Surface struct {
	Vertices int
	Edges    [][2]int
	Squares  [][4]int
}

// region hodge

// HarmonicDim returns the dimension of the space of the discrete harmonic
// 1-forms: the number of edges minus the rank of d_1 stacked on the
// transpose of d_0.
func HarmonicDim(s Surface) (int, error) {
	m := make([][]*big.Rat, len(s.Squares)+s.Vertices)
	for i := range m {
		m[i] = make([]*big.Rat, len(s.Edges))
		for e := range m[i] {
			m[i][e] = new(big.Rat)
		}
	}
	add := func(row, e int, v int64) {
		m[row][e].Add(m[row][e], big.NewRat(v, 1))
	}
	for i, sq := range s.Squares {
		sum := make([]int, s.Vertices) // d_0^T applied to row i of d_1
		for _, k := range sq {
			e, sign := k, 1
			if k < 0 {
				e, sign = ^k, -1
			}
			add(i, e, int64(sign))
			sum[s.Edges[e][1]] += sign
			sum[s.Edges[e][0]] -= sign
		}
		for _, v := range sum {
			if v != 0 {
				return 0, fmt.Errorf("harmonic: the sides of square %d do not close up", i)
			}
		}
	}
	for e, ends := range s.Edges {
		add(len(s.Squares)+ends[1], e, 1)
		add(len(s.Squares)+ends[0], e, -1)
	}
	return len(s.Edges) - rank(m), nil
}

// endregion

// rank returns the rank of m by elimination. It changes m.
func rank(m [][]*big.Rat) int {
	r := 0
	for c := 0; r < len(m) && c < len(m[0]); c++ {
		p := r
		for p < len(m) && m[p][c].Sign() == 0 {
			p++
		}
		if p == len(m) {
			continue
		}
		m[r], m[p] = m[p], m[r]
		for i := r + 1; i < len(m); i++ {
			if m[i][c].Sign() == 0 {
				continue
			}
			q := new(big.Rat).Quo(m[i][c], m[r][c])
			for j := c; j < len(m[i]); j++ {
				if m[r][j].Sign() != 0 {
					m[i][j].Sub(m[i][j], new(big.Rat).Mul(q, m[r][j]))
				}
			}
		}
		r++
	}
	return r
}

// Translation returns the surface glued from n unit squares by translations:
// right[i] is the square to the right of square i, and up[i] the square above
// it. Both must be permutations of {0, ..., n-1}. The bottom edge of square i
// is the edge 2i, from left to right, and its left edge is 2i+1, upwards.
func Translation(right, up []int) (Surface, error) {
	n := len(right)
	if !isPerm(right) || !isPerm(up) || len(up) != n {
		return Surface{}, fmt.Errorf("harmonic: right and up must be permutations of the same set")
	}
	// The corners of square i are 4i (lower left), 4i+1 (lower right),
	// 4i+2 (upper right) and 4i+3 (upper left). Glue them along the sides.
	id := make([]int, 4*n)
	for i := range id {
		id[i] = i
	}
	find := func(i int) int {
		for id[i] != i {
			i = id[i]
		}
		return i
	}
	for i := range n {
		r, u := right[i], up[i]
		for _, p := range [][2]int{{4*i + 1, 4 * r}, {4*i + 2, 4*r + 3}, {4*i + 3, 4 * u}, {4*i + 2, 4*u + 1}} {
			id[find(p[0])] = find(p[1])
		}
	}
	name := map[int]int{}
	vertex := func(c int) int {
		c = find(c)
		if _, ok := name[c]; !ok {
			name[c] = len(name)
		}
		return name[c]
	}
	var s Surface
	for i := range n {
		s.Edges = append(s.Edges,
			[2]int{vertex(4 * i), vertex(4*i + 1)},
			[2]int{vertex(4 * i), vertex(4*i + 3)})
		s.Squares = append(s.Squares, [4]int{2 * i, 2*right[i] + 1, ^(2 * up[i]), ^(2*i + 1)})
	}
	s.Vertices = len(name)
	return s, nil
}

func isPerm(p []int) bool {
	seen := make([]bool, len(p))
	for _, v := range p {
		if v < 0 || v >= len(p) || seen[v] {
			return false
		}
		seen[v] = true
	}
	return true
}
