// Package cellular computes cellular homology, the algorithms of G5
// Chapter 8. A cellular chain complex has one generator for each cell of a
// CW complex, and its boundary matrices hold the degrees of the attaching
// maps (thm:cell-boundary-formula). RPn, CPn and Lens build the complexes of
// the projective spaces and the lens spaces (alg:cell-projective), Word
// builds the complex of the surface of a word of a polygon, and Product
// builds the complex of a product of two complexes. EulerCells and
// EulerBetti compute the Euler characteristic in two ways (alg:cell-euler).
// The homology itself comes from the Smith normal form of package homology.
package cellular

import (
	"github.com/tamnd/math3-handbook/examples/G5/homology"
	"github.com/tamnd/math3-handbook/examples/G5/surfaces"
)

// Complex is a cellular chain complex. Counts[k] is the number of k-cells,
// and D[k] is the boundary matrix from dimension k to dimension k - 1, with
// Counts[k-1] rows and Counts[k] columns. D[0] is nil.
type Complex struct {
	Counts []int
	D      []homology.Matrix
}

func zero(rows, cols int) homology.Matrix {
	m := make(homology.Matrix, rows)
	for i := range m {
		m[i] = make([]int, cols)
	}
	return m
}

// RPn returns the cellular complex of real projective space RP^n: one cell
// in each dimension 0, ..., n, and the boundary of the k-cell is
// 1 + (-1)^k times the (k-1)-cell, so 0 for k odd and 2 for k even
// (prop:cell-rpn).
func RPn(n int) Complex {
	c := Complex{Counts: make([]int, n+1), D: make([]homology.Matrix, n+1)}
	for k := 0; k <= n; k++ {
		c.Counts[k] = 1
		if k >= 1 {
			c.D[k] = homology.Matrix{{1 + sign(k)}}
		}
	}
	return c
}

func sign(k int) int {
	if k%2 == 0 {
		return 1
	}
	return -1
}

// CPn returns the cellular complex of complex projective space CP^n: one
// cell in each even dimension 0, 2, ..., 2n and none in odd dimensions, so
// all boundaries are 0 (prop:cell-cpn).
func CPn(n int) Complex {
	c := Complex{Counts: make([]int, 2*n+1), D: make([]homology.Matrix, 2*n+1)}
	for k := 0; k <= 2*n; k++ {
		if k%2 == 0 {
			c.Counts[k] = 1
		}
		if k >= 1 {
			c.D[k] = zero(c.Counts[k-1], c.Counts[k])
		}
	}
	return c
}

// Lens returns the cellular complex of a lens space of dimension 2n - 1
// with the group Z/m: one cell in each dimension 0, ..., 2n - 1, with the
// boundary 0 on the odd cells and m on the even cells.
func Lens(m, n int) Complex {
	c := Complex{Counts: make([]int, 2*n), D: make([]homology.Matrix, 2*n)}
	for k := 0; k < 2*n; k++ {
		c.Counts[k] = 1
		if k >= 1 {
			d := 0
			if k%2 == 0 {
				d = m
			}
			c.D[k] = homology.Matrix{{d}}
		}
	}
	return c
}

// Sphere returns the cellular complex of S^n with one 0-cell and one n-cell,
// for n >= 1.
func Sphere(n int) Complex {
	c := Complex{Counts: make([]int, n+1), D: make([]homology.Matrix, n+1)}
	c.Counts[0], c.Counts[n] = 1, 1
	for k := 1; k <= n; k++ {
		c.D[k] = zero(c.Counts[k-1], c.Counts[k])
	}
	return c
}

// Word returns the cellular complex of the surface X_w of a word of a
// polygon: the vertex classes, one 1-cell for each letter and one 2-cell.
// The boundary of the letter x is its end class minus its start class, and
// the boundary of the 2-cell has the coefficient of x equal to the sum of
// the exponents of x in w (prop:cell-surfaces).
func Word(w surfaces.Word) Complex {
	cls := w.Classes()
	k := len(w)
	letters := map[int]int{}
	var order []int
	for _, x := range w {
		a := x
		if a < 0 {
			a = -a
		}
		if _, ok := letters[a]; !ok {
			letters[a] = len(order)
			order = append(order, a)
		}
	}
	V, E := w.Vertices(), len(order)
	d1, d2 := zero(V, E), zero(E, 1)
	done := map[int]bool{}
	for i, x := range w {
		a, e := x, 1
		if a < 0 {
			a, e = -a, -1
		}
		j := letters[a]
		d2[j][0] += e
		if done[a] {
			continue
		}
		done[a] = true
		s, t := cls[i], cls[(i+1)%k]
		if e < 0 {
			s, t = t, s
		}
		d1[t][j]++
		d1[s][j]--
	}
	return Complex{Counts: []int{V, E, 1}, D: []homology.Matrix{nil, d1, d2}}
}

// Product returns the cellular complex of the product of two complexes. A
// cell of dimension k is a pair of cells (e, f) with dim e + dim f = k, and
// the boundary is d(e x f) = de x f + (-1)^(dim e) e x df.
func Product(a, b Complex) Complex {
	na, nb := len(a.Counts)-1, len(b.Counts)-1
	N := na + nb
	type cell struct{ p, i, q, j int }
	cells := make([][]cell, N+1)
	index := make([]map[cell]int, N+1)
	for k := 0; k <= N; k++ {
		index[k] = map[cell]int{}
		for p := 0; p <= na; p++ {
			q := k - p
			if q < 0 || q > nb {
				continue
			}
			for i := 0; i < a.Counts[p]; i++ {
				for j := 0; j < b.Counts[q]; j++ {
					x := cell{p, i, q, j}
					index[k][x] = len(cells[k])
					cells[k] = append(cells[k], x)
				}
			}
		}
	}
	c := Complex{Counts: make([]int, N+1), D: make([]homology.Matrix, N+1)}
	for k := 0; k <= N; k++ {
		c.Counts[k] = len(cells[k])
	}
	for k := 1; k <= N; k++ {
		m := zero(c.Counts[k-1], c.Counts[k])
		for col, x := range cells[k] {
			if x.p >= 1 {
				for r := 0; r < a.Counts[x.p-1]; r++ {
					if v := a.D[x.p][r][x.i]; v != 0 {
						m[index[k-1][cell{x.p - 1, r, x.q, x.j}]][col] += v
					}
				}
			}
			if x.q >= 1 {
				for r := 0; r < b.Counts[x.q-1]; r++ {
					if v := b.D[x.q][r][x.j]; v != 0 {
						m[index[k-1][cell{x.p, x.i, x.q - 1, r}]][col] += sign(x.p) * v
					}
				}
			}
		}
		c.D[k] = m
	}
	return c
}

// Torus returns the cellular complex of the n-torus, the product of n
// circles, each with one 0-cell and one 1-cell.
func Torus(n int) Complex {
	c := Complex{Counts: []int{1}, D: []homology.Matrix{nil}}
	for i := 0; i < n; i++ {
		c = Product(c, Sphere(1))
	}
	return c
}

// Homology returns H_0, ..., H_N of the complex (alg:shom-homology).
func (c Complex) Homology() []homology.Group {
	return homology.Homology(c.Counts, c.D)
}

// DD reports whether each product D[k-1] D[k] is the zero matrix.
func (c Complex) DD() bool {
	for k := 2; k < len(c.D); k++ {
		if c.Counts[k] == 0 || c.Counts[k-1] == 0 || c.Counts[k-2] == 0 {
			continue
		}
		for _, row := range homology.Mul(c.D[k-1], c.D[k]) {
			for _, x := range row {
				if x != 0 {
					return false
				}
			}
		}
	}
	return true
}

// EulerCells returns the alternating sum of the numbers of cells, or of
// any list of face numbers f_0, f_1, ... (alg:cell-euler).
func EulerCells(counts []int) int {
	return homology.Euler(counts)
}

// EulerBetti returns the alternating sum of the ranks of the groups
// (alg:cell-euler).
func EulerBetti(h []homology.Group) int {
	chi := 0
	for n, g := range h {
		chi += sign(n) * g.Rank
	}
	return chi
}
