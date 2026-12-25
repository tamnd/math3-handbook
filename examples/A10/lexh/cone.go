package lexh

import "github.com/tamnd/math3-handbook/examples/A10/chcx"

// Cone returns the cone of a morphism a -> b of complexes, whose matrix in
// degree i is f(i). The term of degree i has the basis of the term of degree
// i+1 of a, followed by the basis of the term of degree i of b.
func Cone(a, b chcx.Complex, f func(int) Matrix) chcx.Complex {
	low, high := min(a.Low-1, b.Low), max(a.High()-1, b.High())
	c := chcx.Complex{Low: low}
	for i := low; i <= high; i++ {
		c.Dims = append(c.Dims, a.Dim(i+1)+b.Dim(i))
		if i == high {
			break
		}
		d := chcx.Zero(a.Dim(i+2)+b.Dim(i+1), a.Dim(i+1)+b.Dim(i))
		// region cone
		put(d, 0, 0, -1, a.D(i+1))
		put(d, a.Dim(i+2), 0, 1, f(i+1))
		put(d, a.Dim(i+2), a.Dim(i+1), 1, b.D(i))
		// endregion
		c.Diff = append(c.Diff, d)
	}
	return c
}

// put adds c b to the block of m whose first row and first column are given.
func put(m Matrix, row, col int, c int64, b Matrix) {
	for i := range b {
		for j, x := range b[i] {
			m[row+i][col+j] += c * x
		}
	}
}

// Iota returns the matrix of the morphism b -> cone(f) in degree i.
func Iota(a, b chcx.Complex, i int) Matrix {
	m := chcx.Zero(a.Dim(i+1)+b.Dim(i), b.Dim(i))
	put(m, a.Dim(i+1), 0, 1, chcx.Identity(b.Dim(i)))
	return m
}

// Pi returns the matrix of the morphism cone(f) -> a[1] in degree i.
func Pi(a, b chcx.Complex, i int) Matrix {
	m := chcx.Zero(a.Dim(i+1), a.Dim(i+1)+b.Dim(i))
	put(m, 0, 0, 1, chcx.Identity(a.Dim(i+1)))
	return m
}
