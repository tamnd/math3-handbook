// Package golay holds the programs of D5 Coding Theory, Chapter 3 (Hamming and Golay codes): the q-ary Hamming codes
// and their decoder, the extended Golay codes, the change of a code at one position, and the weight distribution of a
// linear code by a Gray code.
//
// All fields are prime fields: a letter is an int in {0, ..., p-1} with p prime, and a matrix is a slice of rows. A
// binary word of length n <= 64 is a uint64, and position i of the word (i = 1, ..., n) is bit i-1. The text prints
// the parts of these files between a line "// region <name>" and the next line "// endregion".
package golay

import "math/bits"

// Inverse returns the inverse of a nonzero residue a modulo the prime p, as a^(p-2).
func Inverse(a, p int) int {
	a, r := a%p, 1
	for e := p - 2; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = r * a % p
		}
		a = a * a % p
	}
	return r
}

// HammingLength returns (p^r - 1)/(p - 1), the length of the Hamming code of redundancy r.
func HammingLength(p, r int) int {
	n := 0
	for range r {
		n = n*p + 1
	}
	return n
}

// HammingCheck returns the check matrix of the Hamming code of redundancy r over the field with p elements. Its
// columns are the vectors whose last nonzero entry is 1. They are sorted by the number that they are in base p, with
// the lowest digit on top. For p = 2 column j is the number j in base two, as in A1.
func HammingCheck(p, r int) [][]int {
	h := make([][]int, r)
	for x, limit := 1, 1; len(h[0]) < HammingLength(p, r); x++ {
		if x == 2*limit { // the leading digit would become 2: go to 1 followed by zeros
			limit *= p
			x = limit
		}
		for i, y := 0, x; i < r; i, y = i+1, y/p {
			h[i] = append(h[i], y%p)
		}
	}
	return h
}

// Syndrome returns h y^T modulo p.
func Syndrome(h [][]int, y []int, p int) []int {
	s := make([]int, len(h))
	for i, row := range h {
		for j, a := range row {
			s[i] += a * y[j]
		}
		s[i] %= p
	}
	return s
}

// HammingError returns the position j and the value a of the error that the syndrome s names, so that s is a times
// column j of HammingCheck. For s = 0 it returns (0, 0).
func HammingError(s []int, p int) (j, a int) {
	// region hamming
	m := len(s) - 1
	for m >= 0 && s[m] == 0 {
		m--
	}
	if m < 0 {
		return 0, 0 // the syndrome is zero
	}
	a = s[m] // the column has a 1 here
	b := Inverse(a, p)
	j = 1
	for i, power := 0, 1; i < m; i, power = i+1, power*p {
		j += power + s[i]*b%p*power
	}
	return j, a
	// endregion
}

// HammingDecode returns the codeword of the Hamming code at distance at most 1 from y.
func HammingDecode(h [][]int, y []int, p int) []int {
	c := append([]int(nil), y...)
	if j, a := HammingError(Syndrome(h, y, p), p); j > 0 {
		c[j-1] = (c[j-1] + p - a) % p
	}
	return c
}

// Golay24 returns the 12 rows of the generator matrix [I | B] of the extended binary Golay code.
func Golay24() []uint64 {
	g := make([]uint64, 12)
	// region golay
	var square [11]bool // 0 and the squares 1, 3, 4, 5, 9 modulo 11
	for x := range 11 {
		square[x*x%11] = true
	}
	for i := range 12 {
		g[i] = 1 << i // the identity matrix
		for j := range 12 {
			border := (i == 0) != (j == 0)
			circulant := i > 0 && j > 0 && square[(j-i+11)%11]
			if border || circulant {
				g[i] |= 1 << (12 + j)
			}
		}
	}
	// endregion
	return g
}

// Golay23 returns the rows of a generator matrix of the binary Golay code: Golay24 without position 24.
func Golay23() []uint64 {
	g := Golay24()
	for i := range g {
		g[i] &= 1<<23 - 1
	}
	return g
}

// Golay12 returns the generator matrix [I | S] of the extended ternary Golay code.
func Golay12() [][]int {
	chi := [5]int{0, 1, 2, 2, 1} // 1 at the squares 1 and 4 modulo 5, and -1 = 2 at 2 and 3
	g := make([][]int, 6)
	for i := range 6 {
		g[i] = make([]int, 12)
		g[i][i] = 1
		for j := range 6 {
			switch {
			case (i == 0) != (j == 0):
				g[i][6+j] = 1
			case i > 0:
				g[i][6+j] = chi[(j-i+5)%5]
			}
		}
	}
	return g
}

// BinaryWeights returns the weight distribution of the binary code of length n that the independent rows g generate.
// It adds one row in each step.
func BinaryWeights(g []uint64, n int) []int {
	count := make([]int, n+1)
	// region gray
	word := uint64(0)
	count[0] = 1
	for i := uint64(1); i < 1<<len(g); i++ {
		word ^= g[bits.TrailingZeros64(i)]
		count[bits.OnesCount64(word)]++
	}
	// endregion
	return count
}

// Weights returns the weight distribution of the code that the independent rows g generate over the field with p
// elements. Step i adds row t+1 once, where p^t is the largest power of p that divides i.
func Weights(g [][]int, p int) []int {
	n, size := len(g[0]), 1
	for range g {
		size *= p
	}
	word, count := make([]int, n), make([]int, n+1)
	count[0] = 1
	for i := 1; i < size; i++ {
		t := 0
		for m := i; m%p == 0; m /= p {
			t++
		}
		w := 0
		for j, a := range g[t] {
			word[j] = (word[j] + a) % p
			if word[j] != 0 {
				w++
			}
		}
		count[w]++
	}
	return count
}

// Extend adds to each row the letter that makes the sum of the row 0 modulo p.
func Extend(g [][]int, p int) [][]int {
	out := make([][]int, len(g))
	for i, row := range g {
		s := 0
		for _, a := range row {
			s += a
		}
		out[i] = append(append([]int(nil), row...), (p-s%p)%p)
	}
	return out
}

// Puncture deletes position j (counted from 1) from each row.
func Puncture(g [][]int, j int) [][]int {
	out := make([][]int, len(g))
	for i, row := range g {
		out[i] = append(append([]int(nil), row[:j-1]...), row[j:]...)
	}
	return out
}

// Shorten returns a generator matrix of the code shortened at position j (counted from 1). It returns nil when all
// codewords are 0 at position j, since then no row is lost and the code is only punctured.
func Shorten(g [][]int, j, p int) [][]int {
	pivot := -1
	for i, row := range g {
		if row[j-1] != 0 {
			pivot = i
			break
		}
	}
	if pivot < 0 {
		return nil
	}
	b := Inverse(g[pivot][j-1], p)
	var rest [][]int
	for i, row := range g {
		if i == pivot {
			continue
		}
		f := row[j-1] * b % p
		clean := make([]int, len(row))
		for l := range row {
			clean[l] = (row[l] + (p-f)*g[pivot][l]) % p
		}
		rest = append(rest, clean)
	}
	return Puncture(rest, j)
}
