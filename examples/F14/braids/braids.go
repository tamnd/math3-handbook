// Package braids computes with words in the braid group B_n, the subject of
// Chapter 5 of F14. The generator s_i lets the strand at place i cross over the
// strand at place i+1. A picture is read from top to bottom, and a product ab
// means first b, then a, as for all morphisms of the volume. So the last letter
// of a word is the highest crossing of its picture.
package braids

import (
	"fmt"
	"strings"
)

// Word is a word in the generators: i stands for s_i and -i for its inverse.
type Word []int

// Mul returns the product of the words, the last one applied first.
func Mul(ws ...Word) Word {
	out := Word{}
	for _, w := range ws {
		out = append(out, w...)
	}
	return out
}

// Inverse returns the inverse word.
func (w Word) Inverse() Word {
	out := make(Word, len(w))
	for i, x := range w {
		out[len(w)-1-i] = -x
	}
	return out
}

// Power returns the k-fold product of w, for k ≥ 0.
func (w Word) Power(k int) Word {
	out := Word{}
	for range k {
		out = append(out, w...)
	}
	return out
}

// Run returns the word s_i s_{i+1} … s_j. It is empty for i > j.
func Run(i, j int) Word {
	out := Word{}
	for ; i <= j; i++ {
		out = append(out, i)
	}
	return out
}

// FullTwist returns (s_1 … s_{n-1})^n.
func FullTwist(n int) Word { return Run(1, n-1).Power(n) }

// Block returns the braid in which m strands on the left cross over n strands
// on the right. It is the braiding of the objects m and n of the category of
// braids.
func Block(m, n int) Word {
	out := Word{}
	for i := 1; i <= m; i++ {
		for j := i + n - 1; j >= i; j-- {
			out = append(out, j)
		}
	}
	return out
}

// Shift returns the word with k strands added on the left.
func (w Word) Shift(k int) Word {
	out := make(Word, len(w))
	for i, x := range w {
		out[i] = x + k
		if x < 0 {
			out[i] = x - k
		}
	}
	return out
}

// ExponentSum returns the sum of the exponents.
func (w Word) ExponentSum() int {
	sum := 0
	for _, x := range w {
		if x > 0 {
			sum++
		} else {
			sum--
		}
	}
	return sum
}

// Perm returns the permutation of w: the strand that begins at place i at the
// top ends at place Perm(n)[i-1] at the bottom.
func (w Word) Perm(n int) []int {
	p := make([]int, n)
	for i := range p {
		p[i] = i + 1
	}
	for k := len(w) - 1; k >= 0; k-- { // from the top to the bottom
		i := max(w[k], -w[k])
		for j := range p {
			switch p[j] {
			case i:
				p[j] = i + 1
			case i + 1:
				p[j] = i
			}
		}
	}
	return p
}

// Matrix is a 2 × 2 matrix with integer entries, by rows.
type Matrix [2][2]int

// Times returns the product of the matrices a and b.
func (a Matrix) Times(b Matrix) Matrix {
	var c Matrix
	for i := range c {
		for j := range c {
			c[i][j] = a[i][0]*b[0][j] + a[i][1]*b[1][j]
		}
	}
	return c
}

// SL2 returns the image in SL_2(Z) of a word in B_3.
func (w Word) SL2() Matrix {
	// region sl2
	image := map[int]Matrix{
		1: {{1, 1}, {0, 1}}, -1: {{1, -1}, {0, 1}},
		2: {{1, 0}, {-1, 1}}, -2: {{1, 0}, {1, 1}},
	}
	m := Matrix{{1, 0}, {0, 1}}
	for _, x := range w {
		m = m.Times(image[x])
	}
	// endregion
	return m
}

// SVG draws the braid with n strands. The last letter of the word is at the
// top. At a crossing the strand below has a gap.
func (w Word) SVG(n int) string {
	const d, h = 40, 50
	var b strings.Builder
	fmt.Fprintf(&b, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d">`, d*(n+1), h*len(w)+20)
	line := func(x0, y0, x1, y1 int, colour string, width int) {
		fmt.Fprintf(&b, `<path d="M%d %d C%d %d %d %d %d %d" fill="none" stroke="%s" stroke-width="%d"/>`,
			x0, y0, x0, (y0+y1)/2, x1, (y0+y1)/2, x1, y1, colour, width)
	}
	for r := range w {
		x := w[len(w)-1-r]
		i, y := max(x, -x), 10+h*r
		for j := 1; j <= n; j++ {
			if j != i && j != i+1 {
				line(d*j, y, d*j, y+h, "black", 2)
			}
		}
		down, up := [2]int{i, i + 1}, [2]int{i + 1, i} // the strands to the right and to the left
		over, under := down, up
		if x < 0 {
			over, under = up, down
		}
		line(d*under[0], y, d*under[1], y+h, "black", 2)
		line(d*over[0], y, d*over[1], y+h, "white", 10)
		line(d*over[0], y, d*over[1], y+h, "black", 2)
	}
	b.WriteString("</svg>")
	return b.String()
}
