// Package affine counts the points of affine varieties over a prime field and
// finds the equation of a plane curve that is given by polynomials in t. It
// goes with Chapter 1 of volume G7, Algebraic Varieties.
package affine

import (
	"math/bits"
	"slices"
)

// A Func is a polynomial with integer coefficients, as a function of a point.
type Func func(a []int) int

// Points returns the points of the variety fs = 0 in n variables over Z/p.
func Points(fs []Func, n, p int) [][]int {
	var out [][]int
	// region points
	a := make([]int, n) // the point (0, ..., 0)
	for {
		if allZero(fs, a, p) {
			out = append(out, slices.Clone(a))
		}
		i := n - 1
		for i >= 0 && a[i] == p-1 {
			a[i] = 0
			i--
		}
		if i < 0 {
			return out
		}
		a[i]++
	}
	// endregion
}

// allZero reports whether every f in fs is 0 modulo p at the point a.
func allZero(fs []Func, a []int, p int) bool {
	for _, f := range fs {
		if f(a)%p != 0 {
			return false
		}
	}
	return true
}

// A Poly is a polynomial in x and y. The key {i, j} holds the coefficient of
// x^i y^j, and a coefficient 0 is not stored.
type Poly map[[2]int]int64

// addMul adds c*a*b to p.
func (p Poly) addMul(c int64, a, b Poly) {
	for e, s := range a {
		for f, t := range b {
			k := [2]int{e[0] + f[0], e[1] + f[1]}
			p[k] += c * s * t
			if p[k] == 0 {
				delete(p, k)
			}
		}
	}
}

// Eval returns the value of p at (x, y).
func (p Poly) Eval(x, y int64) int64 {
	var s int64
	for e, c := range p {
		for range e[0] {
			c *= x
		}
		for range e[1] {
			c *= y
		}
		s += c
	}
	return s
}

// sylvester returns the Sylvester matrix of u(t) - x and v(t) - y. The slices
// u and v hold the coefficients from the constant term up.
func sylvester(u, v []int64) [][]Poly {
	m, n := len(u)-1, len(v)-1
	mat := make([][]Poly, m+n)
	fill := func(row int, w []int64, shift int, z [2]int) {
		mat[row] = make([]Poly, m+n)
		d := len(w) - 1
		for i, c := range w {
			q := Poly{}
			if c != 0 {
				q[[2]int{0, 0}] = c
			}
			if i == 0 {
				q[z] = -1
			}
			mat[row][shift+d-i] = q
		}
	}
	for r := range n {
		fill(r, u, r, [2]int{1, 0})
	}
	for r := range m {
		fill(n+r, v, r, [2]int{0, 1})
	}
	return mat
}

// Implicit returns the resultant of u(t) - x and v(t) - y with respect to t.
// Its zero set is the image of t -> (u(t), v(t)). Both u and v must have
// degree at least 1 and a nonzero leading coefficient.
func Implicit(u, v []int64) Poly {
	// region implicit
	mat := sylvester(u, v) // the entries are polynomials in x and y
	size := len(mat)
	minor := make([]Poly, 1<<size) // S is a set of columns, as a bit mask
	minor[0] = Poly{{0, 0}: 1}
	for S := 1; S < 1<<size; S++ {
		row := mat[bits.OnesCount(uint(S))-1] // the last row of the minor
		d, sign := Poly{}, int64(1)
		for j := size - 1; j >= 0; j-- {
			if S>>j&1 == 1 {
				d.addMul(sign, row[j], minor[S&^(1<<j)])
				sign = -sign
			}
		}
		minor[S] = d
	}
	return minor[1<<size-1]
	// endregion
}
