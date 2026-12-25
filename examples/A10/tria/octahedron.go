// Package tria computes the fourth triangle of the octahedral axiom for
// complexes over a field with p elements, as in Chapter 11 of A10
// Homological Algebra. The cones come from the package lexh.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package tria

import (
	"github.com/tamnd/math3-handbook/examples/A10/chcx"
	"github.com/tamnd/math3-handbook/examples/A10/lexh"
)

// Matrix is a matrix of integers, given by its rows.
type Matrix = chcx.Matrix

// Octahedron has the cones P, R and Q of u, vu and v, and the cone C of
// F: P -> R. A function gives the matrix of a morphism in each degree.
type Octahedron struct {
	P, R, Q, C chcx.Complex
	F, G, H    func(int) Matrix // P -> R -> Q -> P[1]
	Psi, Sigma func(int) Matrix // C -> Q and Q -> C
	S          func(int) Matrix // the homotopy from Sigma Psi to 1, of degree -1
}

// New returns the octahedron of the morphisms u: x -> y and v: y -> z.
func New(x, y, z chcx.Complex, u, v func(int) Matrix) Octahedron {
	vu := func(i int) Matrix { return chcx.Mul(v(i), u(i), x.Dim(i)) }
	o := Octahedron{P: lexh.Cone(x, y, u), R: lexh.Cone(x, z, vu), Q: lexh.Cone(y, z, v)}
	X, Y, Z, one := x.Dim, y.Dim, z.Dim, chcx.Identity
	// region octahedron
	o.F = func(i int) Matrix { // (x, y) -> (x, vy)
		return blocks([]int{X(i + 1), Z(i)}, []int{X(i + 1), Y(i)},
			one(X(i+1)), nil,
			nil, v(i))
	}
	o.G = func(i int) Matrix { // (x, z) -> (ux, z)
		return blocks([]int{Y(i + 1), Z(i)}, []int{X(i + 1), Z(i)},
			u(i+1), nil,
			nil, one(Z(i)))
	}
	o.H = func(i int) Matrix { // (y, z) -> (0, y)
		return blocks([]int{X(i + 2), Y(i + 1)}, []int{Y(i + 1), Z(i)},
			nil, nil,
			one(Y(i+1)), nil)
	}
	o.C = lexh.Cone(o.P, o.R, o.F)
	o.Psi = func(i int) Matrix { // (x', y', x, z) -> (y' + ux, z)
		return blocks([]int{Y(i + 1), Z(i)}, []int{X(i + 2), Y(i + 1), X(i + 1), Z(i)},
			nil, one(Y(i+1)), u(i+1), nil,
			nil, nil, nil, one(Z(i)))
	}
	// endregion
	o.Sigma = func(i int) Matrix { // (y, z) -> (0, y, 0, z)
		return blocks([]int{X(i + 2), Y(i + 1), X(i + 1), Z(i)}, []int{Y(i + 1), Z(i)},
			nil, nil,
			one(Y(i+1)), nil,
			nil, nil,
			nil, one(Z(i)))
	}
	o.S = func(i int) Matrix { // (x', y', x, z) -> (x, 0, 0, 0)
		return blocks([]int{X(i + 1), Y(i), X(i), Z(i - 1)}, []int{X(i + 2), Y(i + 1), X(i + 1), Z(i)},
			nil, nil, one(X(i+1)), nil)
	}
	return o
}

// blocks puts the matrices m, row by row, into a matrix whose blocks have the
// given numbers of rows and columns. A block that is nil or absent is 0.
func blocks(rows, cols []int, m ...Matrix) Matrix {
	r, c := 0, 0
	for _, n := range rows {
		r += n
	}
	for _, n := range cols {
		c += n
	}
	b := chcx.Zero(r, c)
	for k, a := range m {
		top, left := 0, 0
		for _, n := range rows[:k/len(cols)] {
			top += n
		}
		for _, n := range cols[:k%len(cols)] {
			left += n
		}
		for i := range a {
			copy(b[top+i][left:], a[i])
		}
	}
	return b
}
