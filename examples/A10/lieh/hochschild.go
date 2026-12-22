package lieh

import "github.com/tamnd/math3-handbook/examples/A10/chcx"

// Algebra is an associative algebra with the basis e_0, ..., e_{N-1}. The
// product of e_i and e_j is the sum of M[i][j][k] e_k.
type Algebra struct {
	N int
	M [][][]int64
}

// NewAlgebra returns the algebra of dimension n whose product of basis
// elements is given by the function mul, which returns coordinates.
func NewAlgebra(n int, mul func(i, j int) []int64) Algebra {
	a := Algebra{n, make([][][]int64, n)}
	for i := range a.M {
		a.M[i] = make([][]int64, n)
		for j := range a.M[i] {
			a.M[i][j] = mul(i, j)
		}
	}
	return a
}

// Associative reports whether the product is associative on the basis.
func (a Algebra) Associative() bool {
	for i := 0; i < a.N; i++ {
		for j := 0; j < a.N; j++ {
			for l := 0; l < a.N; l++ {
				for m := 0; m < a.N; m++ {
					s := int64(0)
					for k := 0; k < a.N; k++ {
						s += a.M[i][j][k]*a.M[k][l][m] - a.M[j][l][k]*a.M[i][k][m]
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

// Hochschild returns the Hochschild complex of a with values in a, in the
// degrees 0, ..., top+1. A word of q basis elements is a number with q
// digits in base N, and the value of a cochain is one more digit.
func Hochschild(a Algebra, top int) chcx.Complex {
	c := chcx.Complex{Dims: []int{a.N}}
	n := a.N
	// region hochschild
	for q, words := 0, 1; q <= top; q, words = q+1, words*n {
		d := chcx.Zero(words*n*n, words*n) // words = n^q
		for w := range words * n {
			for m := range n {
				first, rest := w/words, w%words // w = first . rest
				front, last := w/n, w%n         // w = front . last
				for k := range n {
					// first f(rest) and f(front) last, for f(word) = e_m
					d[w*n+k][rest*n+m] += a.M[first][m][k]
					d[w*n+k][front*n+m] += sign(q+1) * a.M[m][last][k]
				}
				low := words // the number of words after the two digits
				for i := 1; i <= q; i++ {
					low /= n
					x, y, tail := w/(low*n)%n, w/low%n, w%low
					head := w / (low * n * n)
					for k := range n { // multiply digits i and i+1
						u := (head*n+k)*low + tail
						d[w*n+m][u*n+m] += sign(i) * a.M[x][y][k]
					}
				}
			}
		}
		c.Dims = append(c.Dims, words*n*n)
		c.Diff = append(c.Diff, d)
	}
	// endregion
	return c
}
