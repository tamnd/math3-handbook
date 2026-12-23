// Package subgroups computes with closed subgroups of Lie groups: the dimension
// of an orbit from the action of the Lie algebra, and the polar factor of a
// matrix by the iteration of Newton (G12, Chapter 3).
package subgroups

import (
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/G12/liealgebra"
)

// Matrix is a matrix with rational entries.
type Matrix = liealgebra.Matrix

// OrbitDimension returns the dimension of the orbit of v. The matrices xs are
// the action of the elements of a basis of the Lie algebra.
//
// region orbit
func OrbitDimension(xs []Matrix, v []*big.Rat) int {
	rows := liealgebra.New(len(xs), len(v))
	for i, x := range xs {
		for r := range v {
			for c := range v {
				p := new(big.Rat).Mul(x[r][c], v[c])
				rows[i][r].Add(rows[i][r], p)
			}
		}
	}
	return len(v) - len(liealgebra.NullSpace(rows, len(v)))
}

// endregion

// Form is a homogeneous polynomial in the variables x, y, z (or x, y): the
// coefficient of each monomial, given by its exponents.
type Form map[[3]int]int64

// monomials returns the exponents of the monomials of degree d in n variables, n = 2 or 3.
func monomials(n, d int) [][3]int {
	var ms [][3]int
	for a := d; a >= 0; a-- {
		for b := d - a; b >= 0; b-- {
			if c := d - a - b; n == 3 || c == 0 {
				ms = append(ms, [3]int{a, b, c})
			}
		}
	}
	return ms
}

// formAction returns the action of a matrix a on the forms of degree d in n
// variables, as a matrix in the basis of the monomials. The group acts by
// (g f)(x) = f(g^-1 x), so a acts by minus the sum of a[i][j] x_j times the
// derivative by x_i.
func formAction(a [][]int64, n, d int) Matrix {
	ms := monomials(n, d)
	at := map[[3]int]int{}
	for i, m := range ms {
		at[m] = i
	}
	x := liealgebra.New(len(ms), len(ms))
	for c, m := range ms {
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				if a[i][j] == 0 || m[i] == 0 {
					continue
				}
				t := m
				t[i]--
				t[j]++
				e := x[at[t]][c]
				e.Sub(e, big.NewRat(a[i][j]*int64(m[i]), 1))
			}
		}
	}
	return x
}

// slBasis returns a basis of the matrices of trace 0.
func slBasis(n int) [][][]int64 {
	var basis [][][]int64
	unit := func() [][]int64 {
		a := make([][]int64, n)
		for i := range a {
			a[i] = make([]int64, n)
		}
		return a
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if i != j {
				a := unit()
				a[i][j] = 1
				basis = append(basis, a)
			}
		}
	}
	for i := 0; i+1 < n; i++ {
		a := unit()
		a[i][i], a[i+1][i+1] = 1, -1
		basis = append(basis, a)
	}
	return basis
}

// FormOrbitDimension returns the dimension of the orbit of the form f of degree
// d in n variables under SL(n, R).
func FormOrbitDimension(f Form, n, d int) int {
	var xs []Matrix
	for _, a := range slBasis(n) {
		xs = append(xs, formAction(a, n, d))
	}
	ms := monomials(n, d)
	v := make([]*big.Rat, len(ms))
	for i, m := range ms {
		v[i] = big.NewRat(f[m], 1)
	}
	return OrbitDimension(xs, v)
}

// Return returns the height n*slope modulo 1, between -1/2 and 1/2, at which
// the line of the given slope meets the left side of the torus at the time n.
func Return(slope float64, n int) float64 {
	h := slope * float64(n)
	return h - math.Round(h)
}

// StiefelDimension returns the dimension of the manifold of the orthonormal
// k-frames in R^n (complex false) or C^n (complex true).
func StiefelDimension(n, k int, complex bool) int {
	if complex {
		return n*n - (n-k)*(n-k)
	}
	return n*(n-1)/2 - (n-k)*(n-k-1)/2
}

// FlagDimension returns the dimension of the manifold of the flags with steps
// of the dimensions ns in R^n or C^n, where n is the sum of ns.
func FlagDimension(ns []int, complex bool) int {
	n, block := 0, 0
	for _, k := range ns {
		n += k
		if complex {
			block += k * k
		} else {
			block += k * (k - 1) / 2
		}
	}
	if complex {
		return n*n - block
	}
	return n*(n-1)/2 - block
}
