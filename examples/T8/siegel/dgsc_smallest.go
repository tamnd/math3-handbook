// Package siegel finds the smallest integer solutions of small linear systems,
// and it checks the numbers of the chapter on the Gelfond-Schneider theorem.
package siegel

import (
	"math/big"
	"slices"
)

// region search

// Smallest returns a nonzero integer solution x of the system ax = 0 for which
// the largest |x_j| is as small as possible. There must be more unknowns than
// independent equations, and the coefficients must be small.
func Smallest(a [][]int64) []int64 {
	basis := kernel(a)
	shorten(basis)
	width := widths(basis) // x = sum c_i basis[i] has |c_i| <= width[i] max|x_j|
	best := basis[0]
	for _, b := range basis {
		if size(b) < size(best) {
			best = b
		}
	}
	var try func(i int, x []int64)
	try = func(i int, x []int64) {
		if i == len(basis) {
			if s := size(x); s > 0 && s < size(best) {
				best = x
			}
			return
		}
		limit := floor(new(big.Rat).Mul(width[i], big.NewRat(size(best)-1, 1)))
		for c := -limit; c <= limit; c++ {
			try(i+1, addMul(x, c, basis[i]))
		}
	}
	try(0, make([]int64, len(best)))
	return best
}

// endregion

// kernel returns a basis of the lattice of all integer solutions of ax = 0. It
// starts with the unit vectors. For each row it runs the Euclidean algorithm on
// the values of the row, until at most one vector has a nonzero value.
func kernel(a [][]int64) [][]int64 {
	vs := make([][]int64, len(a[0]))
	for j := range vs {
		vs[j] = make([]int64, len(vs))
		vs[j][j] = 1
	}
	for _, row := range a {
		for {
			p, others := -1, false
			for i, v := range vs {
				if d := dot(row, v); d != 0 {
					others = p >= 0
					if p < 0 || abs(d) < abs(dot(row, vs[p])) {
						p = i
					}
				}
			}
			if p < 0 {
				break
			}
			if !others {
				vs = slices.Delete(vs, p, p+1)
				break
			}
			for i, v := range vs {
				if i != p {
					vs[i] = addMul(v, -dot(row, v)/dot(row, vs[p]), vs[p])
				}
			}
		}
	}
	return vs
}

// shorten subtracts multiples of basis vectors from the other ones as long as
// one of them gets shorter.
func shorten(basis [][]int64) {
	for again := true; again; {
		again = false
		for i := range basis {
			for j := range basis {
				if i == j {
					continue
				}
				n := dot(basis[j], basis[j])
				c := floor(big.NewRat(2*dot(basis[i], basis[j])+n, 2*n))
				if v := addMul(basis[i], -c, basis[j]); dot(v, v) < dot(basis[i], basis[i]) {
					basis[i], again = v, true
				}
			}
		}
	}
}

// widths returns the sums of the |d_ij| for the rows d_i of G^(-1)B. Here B has
// the basis as rows, and G is its Gram matrix. If x = sum c_i b_i, then c_i is
// the scalar product of d_i and x.
func widths(basis [][]int64) []*big.Rat {
	k := len(basis)
	m := make([][]*big.Rat, k) // the matrix (G | B)
	for i := range m {
		for j := range k {
			m[i] = append(m[i], big.NewRat(dot(basis[i], basis[j]), 1))
		}
		for _, x := range basis[i] {
			m[i] = append(m[i], big.NewRat(x, 1))
		}
	}
	for c := range k { // G is positive definite, so each pivot is positive
		inv := new(big.Rat).Inv(m[c][c])
		for j := range m[c] {
			m[c][j].Mul(m[c][j], inv)
		}
		for i := range m {
			if i == c {
				continue
			}
			q := new(big.Rat).Set(m[i][c])
			for j := range m[i] {
				m[i][j].Sub(m[i][j], new(big.Rat).Mul(q, m[c][j]))
			}
		}
	}
	out := make([]*big.Rat, k)
	for i := range out {
		out[i] = new(big.Rat)
		for _, x := range m[i][k:] {
			out[i].Add(out[i], new(big.Rat).Abs(x))
		}
	}
	return out
}

// floor returns the largest integer that is at most x.
func floor(x *big.Rat) int64 {
	return new(big.Int).Div(x.Num(), x.Denom()).Int64()
}

// addMul returns x + cy as a new vector.
func addMul(x []int64, c int64, y []int64) []int64 {
	z := slices.Clone(x)
	for i := range z {
		z[i] += c * y[i]
	}
	return z
}

func dot(x, y []int64) int64 {
	var s int64
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func abs(x int64) int64 { return max(x, -x) }

// size returns the largest |x_j|.
func size(x []int64) int64 {
	var s int64
	for _, c := range x {
		s = max(s, abs(c))
	}
	return s
}
