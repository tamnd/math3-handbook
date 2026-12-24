// Package hcobordism reduces the matrix of an h-cobordism by handle slides
// (Chapter 9 of volume G9). The slides are column operations over the
// integers. A list of them is a certificate that a second function checks.
package hcobordism

import (
	"math/big"
	"math/rand"
)

// Matrix is a square matrix of integers, given by its rows.
type Matrix [][]*big.Int

// Identity returns the unit matrix of size c.
func Identity(c int) Matrix {
	d := make(Matrix, c)
	for i := range d {
		d[i] = make([]*big.Int, c)
		for j := range d[i] {
			d[i][j] = new(big.Int)
		}
		d[i][i].SetInt64(1)
	}
	return d
}

// New returns the matrix with the given rows.
func New(rows ...[]int64) Matrix {
	d := Identity(len(rows))
	for i, row := range rows {
		for j, x := range row {
			d[i][j].SetInt64(x)
		}
	}
	return d
}

// Copy returns a copy that has no number in common with d.
func (d Matrix) Copy() Matrix {
	e := Identity(len(d))
	for i := range d {
		for j := range d {
			e[i][j].Set(d[i][j])
		}
	}
	return e
}

// Times returns the product d e.
func (d Matrix) Times(e Matrix) Matrix {
	p, t := Identity(len(d)), new(big.Int)
	for i := range d {
		for j := range d {
			p[i][j].SetInt64(0)
			for k := range d {
				p[i][j].Add(p[i][j], t.Mul(d[i][k], e[k][j]))
			}
		}
	}
	return p
}

// Equal says whether d and e have the same size and the same entries.
func (d Matrix) Equal(e Matrix) bool {
	if len(d) != len(e) {
		return false
	}
	for i := range d {
		for j := range d {
			if d[i][j].Cmp(e[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// Largest returns the largest absolute value of an entry.
func (d Matrix) Largest() *big.Int {
	m := new(big.Int)
	for i := range d {
		for j := range d {
			if d[i][j].CmpAbs(m) > 0 {
				m.Abs(d[i][j])
			}
		}
	}
	return m
}

// Random multiplies the unit matrix of size c by k random matrices of the
// form 1 + E or 1 - E, where E has one entry 1 outside of the diagonal. So
// the determinant is 1. The size must be at least 2.
func Random(rng *rand.Rand, c, k int) Matrix {
	d := Identity(c)
	for ; k > 0; k-- {
		i, j := rng.Intn(c), rng.Intn(c-1)
		if j >= i {
			j++
		}
		d.do(Slide{i, j, big.NewInt(int64(2*rng.Intn(2) - 1))})
	}
	return d
}
