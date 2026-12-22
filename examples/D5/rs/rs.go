// Package rs holds the programs of D5 Coding Theory, Chapter 7 (Reed-Solomon and BCH codes). The letters are elements
// of a field f of the package gf, and a polynomial is its list of coefficients, lowest first.
//
// The interface:
//
//   - evaluation codes: Encode, Matrix, DualMultipliers
//   - cyclic codes from a run of zeros: Generator (Reed-Solomon), EncodeCyclic, BCH, Run
//   - a word through two codes: Concat
//   - the order of the letters: Interleave, Deinterleave
//
// The text prints the parts of this file between a line "// region <name>" and the next line "// endregion".
package rs

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/D5/cyclic"
	"github.com/tamnd/math3-handbook/examples/D5/gf"
)

// Encode returns the word (v_1 m(a_1), ..., v_n m(a_n)) of the message polynomial m, for the points a and the nonzero
// multipliers v.
func Encode(f *gf.Field, a, v, m []int) []int {
	c := make([]int, len(a))
	for i, x := range a {
		y := 0
		for j := len(m) - 1; j >= 0; j-- { // Horner's rule
			y = f.Add(f.Mul(y, x), m[j])
		}
		c[i] = f.Mul(v[i], y)
	}
	return c
}

// Matrix returns the k x n matrix with the entry v_i a_i^j in row j and column i, for 0 <= j < k. Its rows are the
// codewords of the messages 1, x, ..., x^(k-1).
func Matrix(f *gf.Field, a, v []int, k int) [][]int {
	g := make([][]int, k)
	for j := range g {
		m := make([]int, j+1)
		m[j] = 1
		g[j] = Encode(f, a, v, m)
	}
	return g
}

// Ones returns n multipliers equal to 1.
func Ones(n int) []int { return slices.Repeat([]int{1}, n) }

// DualMultipliers returns the multipliers u_i = 1/(v_i prod_{j != i} (a_i - a_j)) of the dual code.
func DualMultipliers(f *gf.Field, a, v []int) []int {
	u := make([]int, len(a))
	for i, x := range a {
		p := v[i]
		for j, y := range a {
			if j != i {
				p = f.Mul(p, f.Sub(x, y))
			}
		}
		u[i] = f.Inv(p)
	}
	return u
}

// Generator returns the product of the factors x - alpha^j for j = b, ..., b+r-1.
func Generator(f *gf.Field, alpha, b, r int) gf.Poly {
	roots := make([]int, r)
	for j := range roots {
		roots[j] = f.Pow(alpha, b+j)
	}
	return f.FromRoots(roots)
}

// EncodeCyclic returns the codeword of the cyclic Reed-Solomon code of dimension k = len(m) and length n, the order of
// alpha, whose last k letters are the message m. The zeros are alpha^1, ..., alpha^(n-k), and k < n.
func EncodeCyclic(f *gf.Field, alpha int, m []int) []int {
	n := f.Order(alpha)
	return cyclic.Encode(f, Generator(f, alpha, 1, n-len(m)), m)
}

// BCH returns the defining set and the generator polynomial of the BCH code of length n = the order of alpha over the
// subfield with q elements, with the designed distance delta and the first zero alpha^b.
func BCH(f *gf.Field, alpha, q, b, delta int) (zeros []int, g gf.Poly) {
	n := f.Order(alpha)
	// region bch
	g = gf.Poly{1}
	for i := b; i <= b+delta-2; i++ {
		s := i % n
		if slices.Contains(zeros, s) {
			continue // a conjugate of an earlier zero
		}
		g = f.PolyMul(g, f.MinPoly(f.Pow(alpha, s), q))
		for j := s; !slices.Contains(zeros, j); j = j * q % n {
			zeros = append(zeros, j)
		}
	}
	// endregion
	slices.Sort(zeros)
	return zeros, g
}

// Run returns the length of the longest run b, b+1, ... modulo n inside the set zeros, which has fewer than n elements.
func Run(zeros []int, n int) int {
	best := 0
	for _, b := range zeros {
		r := 0
		for slices.Contains(zeros, (b+r)%n) {
			r++
		}
		best = max(best, r)
	}
	return best
}

// Concat encodes the message m, K letters of the field f with p^m elements, with the outer Reed-Solomon code of the
// points a, and then each of the N letters with the inner code whose generator matrix over the prime field with p
// elements has m rows. A letter is the number d_0 + d_1 p + ... of its digits.
func Concat(f *gf.Field, a, message []int, inner [][]int) []int {
	p := f.P
	var word []int
	// region concat
	for _, s := range Encode(f, a, Ones(len(a)), message) {
		block := make([]int, len(inner[0]))
		for _, row := range inner {
			for i, x := range row {
				block[i] = (block[i] + s%p*x) % p
			}
			s /= p
		}
		word = append(word, block...)
	}
	// endregion
	return word
}

// Interleave returns the word that sends the first letters of all the codewords, then the second letters, and so on.
func Interleave(codewords [][]int) []int {
	depth, n := len(codewords), len(codewords[0])
	word := make([]int, depth*n)
	for i, c := range codewords {
		for j, x := range c {
			word[j*depth+i] = x
		}
	}
	return word
}

// Deinterleave is the inverse of Interleave for the given depth.
func Deinterleave(word []int, depth int) [][]int {
	rows := make([][]int, depth)
	for i := range rows {
		for j := i; j < len(word); j += depth {
			rows[i] = append(rows[i], word[j])
		}
	}
	return rows
}
