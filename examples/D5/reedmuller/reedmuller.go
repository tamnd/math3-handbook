// Package reedmuller holds the programs of D5 Coding Theory, Chapter 9 (Reed-Muller codes).
//
// The point x = (x_1, ..., x_m) of F_2^m has the number x_1 + 2 x_2 + ... + 2^(m-1) x_m, so the points with x_m = 0
// come first. A word of length 2^m is a slice of bits, one for each point in this order. A set S of variables is the
// number with the bit i-1 for each i in S, and it stands for the monomial x_S, the product of the x_i with i in S.
//
// The interface:
//
//   - polynomials and words: Encode, Monomials, Dimension, Matrix, Pack, Unpack
//   - two codes into one: Plotkin
//   - decoding by votes: Votes, Majority
//   - the transform: Transform, DirectTransform, Signs, Nearest
//   - matrices with entries 1 and -1: Sylvester, Paley, IsHadamard
//   - one bit from two letters: LocalBit
//   - polynomials over a field with q elements: Distance
//
// The text prints the parts of this file between a line "// region <name>" and the next line "// endregion".
package reedmuller

import (
	"math/bits"
	"math/rand"
	"slices"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
)

// Encode returns the values of the polynomial with the coefficients a[S] at all points. The value at x is the sum of
// a[S] over the subsets S of x. The same function takes the values back to the coefficients.
func Encode(a []int) []int {
	c := slices.Clone(a)
	// region encode
	for h := 1; h < len(c); h *= 2 { // h is the step of one variable
		for x := range c {
			if x&h != 0 {
				c[x] ^= c[x-h]
			}
		}
	}
	// endregion
	return c
}

// Monomials returns the sets S of at most r of the m variables, by size and then by number.
func Monomials(r, m int) []int {
	var list []int
	for s := 0; s <= r; s++ {
		for S := 0; S < 1<<m; S++ {
			if bits.OnesCount(uint(S)) == s {
				list = append(list, S)
			}
		}
	}
	return list
}

// Dimension returns the dimension of RM(r, m), the sum of the binomial coefficients C(m, i) with i <= r.
func Dimension(r, m int) int {
	k, c := 0, 1
	for i := 0; i <= r; i++ {
		k += c
		c = c * (m - i) / (i + 1)
	}
	return k
}

// Matrix returns the generator matrix of RM(r, m) for m <= 6, with one row for each monomial.
func Matrix(r, m int) []uint64 {
	var g []uint64
	for _, S := range Monomials(r, m) {
		a := make([]int, 1<<m)
		a[S] = 1
		g = append(g, Pack(Encode(a)))
	}
	return g
}

// Pack writes a word of length at most 64 as a number. The letter at the point x is the bit x.
func Pack(c []int) uint64 {
	var w uint64
	for x, b := range c {
		w |= uint64(b) << x
	}
	return w
}

// Unpack is the inverse of Pack for words of length n.
func Unpack(w uint64, n int) []int {
	c := make([]int, n)
	for x := range c {
		c[x] = int(w >> x & 1)
	}
	return c
}

// Plotkin returns the generator matrix of the code of all (u, u + v), with u in the code of g1 and v in the code of
// g2. Both have length n.
func Plotkin(g1, g2 []uint64, n int) []uint64 {
	var g []uint64
	for _, u := range g1 {
		g = append(g, u|u<<n)
	}
	for _, v := range g2 {
		g = append(g, v<<n)
	}
	return g
}

// Votes returns the sums of y over the translates of the subcube of S. There is one for each point b with x_i = 0 for
// all i in S.
func Votes(y []int, S int) []int {
	var list []int
	for b := range y {
		if b&S != 0 {
			continue
		}
		vote := 0
		for x := S; ; x = (x - 1) & S { // all subsets x of S
			vote ^= y[b|x]
			if x == 0 {
				break
			}
		}
		list = append(list, vote)
	}
	return list
}

// Majority decodes the received word y of length 2^m in RM(r, m) by Reed's algorithm and returns the coefficients of
// the polynomial. A tie counts as 0.
func Majority(y []int, r int) []int {
	m := bits.Len(uint(len(y))) - 1
	a := make([]int, len(y))
	y = slices.Clone(y)
	// region majority
	for s := r; s >= 0; s-- {
		top := make([]int, len(y)) // the part of degree s
		for S := range y {
			if bits.OnesCount(uint(S)) != s {
				continue
			}
			ones := 0
			for _, v := range Votes(y, S) {
				ones += v
			}
			if 2*ones > 1<<(m-s) {
				a[S], top[S] = 1, 1
			}
		}
		for x, v := range Encode(top) { // subtract this part
			y[x] ^= v
		}
	}
	// endregion
	return a
}

// Transform replaces F by its transform, the list of the sums of F(x)(-1)^(a.x) over x, in the order of the points a.
// It returns the number of additions and subtractions.
func Transform(F []int) int {
	count := 0
	// region fht
	for h := 1; h < len(F); h *= 2 {
		for x := range F {
			if x&h == 0 {
				F[x], F[x+h] = F[x]+F[x+h], F[x]-F[x+h]
				count += 2
			}
		}
	}
	// endregion
	return count
}

// DirectTransform computes each sum of the transform by its definition.
func DirectTransform(F []int) []int {
	G := make([]int, len(F))
	for a := range G {
		for x, v := range F {
			G[a] += v * sign(a&x)
		}
	}
	return G
}

// sign returns (-1)^w for the number w of ones of v.
func sign(v int) int { return 1 - 2*(bits.OnesCount(uint(v))&1) }

// Signs returns the list of the numbers (-1)^y(x).
func Signs(y []int) []int {
	F := make([]int, len(y))
	for x, b := range y {
		F[x] = 1 - 2*b
	}
	return F
}

// Nearest returns the first a and the bit b such that a.x + b is a nearest word of RM(1, m) to y. The number ties
// counts the nearest words.
func Nearest(y []int) (a, b, ties int) {
	F := Signs(y)
	Transform(F)
	best := 0
	for i, v := range F {
		switch {
		case abs(v) > best:
			a, best, ties = i, abs(v), 1
		case abs(v) == best:
			ties++
		}
	}
	if F[a] < 0 {
		b = 1
	}
	return a, b, ties
}

func abs(v int) int { return max(v, -v) }

// Affine returns the word of a.x + b of length n.
func Affine(a, b, n int) []int {
	c := make([]int, n)
	for x := range c {
		c[x] = bits.OnesCount(uint(a&x))&1 ^ b
	}
	return c
}

// Sylvester returns the matrix of order 2^m with the entry (-1)^(a.x) in row a and column x.
func Sylvester(m int) [][]int {
	h := make([][]int, 1<<m)
	for a := range h {
		h[a] = Signs(Affine(a, 0, 1<<m))
	}
	return h
}

// Paley returns a Hadamard matrix of order p + 1 for a prime p with p = 3 modulo 4. The entry in row i and column j of
// the lower right block is 1 when j - i is a nonzero square modulo p, and -1 when it is not.
func Paley(p int) [][]int {
	square := make([]bool, p)
	for x := 1; x < p; x++ {
		square[x*x%p] = true
	}
	h := make([][]int, p+1)
	for i := range h {
		h[i] = slices.Repeat([]int{1}, p+1)
		for j := 1; i > 0 && j <= p; j++ {
			if !square[(j-i+p)%p] {
				h[i][j] = -1
			}
		}
	}
	return h
}

// IsHadamard reports whether the rows have entries 1 and -1 and are orthogonal in pairs.
func IsHadamard(h [][]int) bool {
	for i, u := range h {
		if len(u) != len(h) || slices.ContainsFunc(u, func(x int) bool { return x != 1 && x != -1 }) {
			return false
		}
		for _, v := range h[:i] {
			s := 0
			for j := range u {
				s += u[j] * v[j]
			}
			if s != 0 {
				return false
			}
		}
	}
	return true
}

// LocalBit guesses the coefficient of the variable with the bit h from two letters of y.
func LocalBit(y []int, h int, rng *rand.Rand) int {
	x := rng.Intn(len(y))
	return y[x] ^ y[x^h]
}

// Exponents returns the exponents of the monomials in m variables with every exponent at most q-1 and the sum at
// most r.
func Exponents(q, r, m int) [][]int {
	if m == 0 {
		return [][]int{{}}
	}
	var list [][]int
	for e := 0; e <= min(r, q-1); e++ {
		for _, rest := range Exponents(q, r-e, m-1) {
			list = append(list, append([]int{e}, rest...))
		}
	}
	return list
}

// Distance returns the least number of nonzero values of a nonzero polynomial over f in m variables with total degree
// at most r and degree at most q-1 in each variable. It tries every polynomial whose first nonzero coefficient is 1.
func Distance(f *gf.Field, q, r, m int) int {
	n := 1
	for range m {
		n *= q
	}
	var rows [][]int
	for _, e := range Exponents(q, r, m) {
		row := make([]int, n)
		for x := range row {
			row[x] = 1
			for i, t := 0, x; i < m; i, t = i+1, t/q {
				if e[i] > 0 {
					row[x] = f.Mul(row[x], f.Pow(t%q, e[i]))
				}
			}
		}
		rows = append(rows, row)
	}
	best := n
	var walk func(j int, c []int)
	walk = func(j int, c []int) {
		if j == len(rows) {
			w := 0
			for _, v := range c {
				if v != 0 {
					w++
				}
			}
			best = min(best, w)
			return
		}
		for s := range q {
			d := slices.Clone(c)
			for x, v := range rows[j] {
				d[x] = f.Add(d[x], f.Mul(s, v))
			}
			walk(j+1, d)
		}
	}
	for j, row := range rows {
		walk(j+1, row)
	}
	return best
}
