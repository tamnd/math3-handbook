// Package lieh computes the cohomology of a Lie algebra and the Hochschild
// cohomology of an algebra from their structure constants, as in Chapter 7
// of A10 Homological Algebra. The structure constants are integers. So each
// complex is a complex of free groups, and it can be read over the rational
// numbers and over F_p.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package lieh

import (
	"math/bits"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

// Matrix is an integer matrix as a list of rows.
type Matrix = chcx.Matrix

// Lie is a Lie algebra with the basis e_0, ..., e_{N-1}. The bracket of e_i
// and e_j is the sum of C[i][j][k] e_k.
type Lie struct {
	N int
	C [][][]int64
}

// Bracket says that the bracket of e_I and e_J has the coordinates V.
type Bracket struct {
	I, J int
	V    []int64
}

// NewLie returns the Lie algebra of dimension n with the given brackets of
// basis elements e_i, e_j with i < j. All others are 0.
func NewLie(n int, brackets ...Bracket) Lie {
	g := Lie{n, make([][][]int64, n)}
	for i := range g.C {
		g.C[i] = chcx.Zero(n, n)
	}
	for _, b := range brackets {
		for k, x := range b.V {
			g.C[b.I][b.J][k] = x
			g.C[b.J][b.I][k] = -x
		}
	}
	return g
}

// Jacobi reports whether the Jacobi identity holds on the basis.
func (g Lie) Jacobi() bool {
	for i := 0; i < g.N; i++ {
		for j := 0; j < g.N; j++ {
			for l := 0; l < g.N; l++ {
				for m := 0; m < g.N; m++ {
					s := int64(0)
					for k := 0; k < g.N; k++ {
						s += g.C[i][j][k]*g.C[k][l][m] + g.C[j][l][k]*g.C[k][i][m] + g.C[l][i][k]*g.C[k][j][m]
					}
					if s != 0 {
						return false
					}
				}
			}
		}
	}
	return true
}

// Trivial returns the trivial module of dimension 1.
func (g Lie) Trivial() []Matrix {
	rho := make([]Matrix, g.N)
	for i := range rho {
		rho[i] = chcx.Zero(1, 1)
	}
	return rho
}

// Adjoint returns the matrices of the adjoint module.
func (g Lie) Adjoint() []Matrix {
	rho := make([]Matrix, g.N)
	for i := range rho {
		rho[i] = chcx.Zero(g.N, g.N)
		for j := 0; j < g.N; j++ {
			for k := 0; k < g.N; k++ {
				rho[i][k][j] = g.C[i][j][k]
			}
		}
	}
	return rho
}

// subsets lists the subsets of {0, ..., n-1} with q elements as bit masks,
// and gives the place of each in the list.
func subsets(n, q int) ([]uint, map[uint]int) {
	var list []uint
	at := make(map[uint]int)
	for s := uint(0); s < 1<<n; s++ {
		if bits.OnesCount(s) == q {
			at[s] = len(list)
			list = append(list, s)
		}
	}
	return list, at
}

// below counts the elements of s that are smaller than i.
func below(s uint, i int) int { return bits.OnesCount(s & (1<<i - 1)) }

func sign(n int) int64 { return int64(1 - 2*(n&1)) }

// Cochains returns the Chevalley-Eilenberg complex of g with values in the
// module of dimension dim on which e_i acts by the matrix rho[i].
func Cochains(g Lie, rho []Matrix, dim int) chcx.Complex {
	c := chcx.Complex{Dims: []int{dim}}
	// region ce
	for q := 0; q < g.N; q++ {
		_, at := subsets(g.N, q)
		sets, _ := subsets(g.N, q+1)
		d := chcx.Zero(len(sets)*dim, len(at)*dim)
		add := func(row int, s uint, x int64) { // d gets x f(s) in row
			for a := 0; a < dim; a++ {
				d[row*dim+a][at[s]*dim+a] += x
			}
		}
		for row, t := range sets {
			for i := 0; i < g.N; i++ {
				if t>>i&1 == 0 {
					continue
				}
				s := t &^ (1 << i)
				for a := range dim { // the term e_i f(s)
					for b := range dim {
						d[row*dim+a][at[s]*dim+b] += sign(below(t, i)) * rho[i][a][b]
					}
				}
				for j := i + 1; j < g.N; j++ {
					if t>>j&1 == 0 {
						continue
					}
					r := s &^ (1 << j)
					for k, x := range g.C[i][j] { // the term f([e_i, e_j], r)
						if x != 0 && r>>k&1 == 0 {
							add(row, r|1<<k, x*sign(below(t, i)+below(t, j)+below(r, k)))
						}
					}
				}
			}
		}
		c.Dims = append(c.Dims, len(sets)*dim)
		c.Diff = append(c.Diff, d)
	}
	// endregion
	return c
}

// Betti returns the dimensions of the cohomology in the degrees 0, ..., top
// over F_p, or over the rational numbers for p = 0. The complex must have a
// term of degree top+1 or end in degree top.
func Betti(c chcx.Complex, top int, p int64) ([]int, error) {
	var h map[int]chcx.Group
	if p == 0 {
		var err error
		if h, err = chcx.Cohomology(c); err != nil {
			return nil, err
		}
	}
	b := make([]int, top+1)
	for i := range b {
		if p == 0 {
			b[i] = h[i].Rank
		} else {
			b[i] = c.Dim(i) - chcx.RankMod(c.D(i), p) - chcx.RankMod(c.D(i-1), p)
		}
	}
	return b, nil
}
