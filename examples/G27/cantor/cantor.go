// Package cantor has the programs of G27 Chapter 5. It works with finite words of zeros and ones, the cylinders of
// the Cantor cube. It computes the interval of the Cantor set that the cylinder of a word gives, the alternate-digit
// map that splits a word into its even and its odd letters, the inverse map that merges two words, and the clopen
// cover of the Cantor set by the cylinders of one length.
package cantor

import "fmt"

// region words

// Word is a finite word of the letters '0' and '1', the name of a cylinder [w] of the Cantor cube.
type Word string

// valid reports whether w has only the letters '0' and '1'.
func valid(w Word) bool {
	for i := 0; i < len(w); i++ {
		if w[i] != '0' && w[i] != '1' {
			return false
		}
	}
	return true
}

func mustValid(w Word) {
	if !valid(w) {
		panic(fmt.Sprintf("cantor: %q is not a word of zeros and ones", string(w)))
	}
}

// Cover returns the 2^L words of length L in lexicographic order. Their cylinders are disjoint, clopen, and cover
// the Cantor cube.
func Cover(L int) []Word {
	if L < 0 || L > 30 {
		panic("cantor: the length must be between 0 and 30")
	}
	out := make([]Word, 0, 1<<uint(L))
	for n := 0; n < 1<<uint(L); n++ {
		b := make([]byte, L)
		for i := 0; i < L; i++ {
			if n>>uint(L-1-i)&1 == 1 {
				b[i] = '1'
			} else {
				b[i] = '0'
			}
		}
		out = append(out, Word(b))
	}
	return out
}

// endregion

// region interval

// Interval returns the interval [lo/den, hi/den] whose intersection with the Cantor set C is h([w]), where
// h(a) = sum of 2 a_k 3^-(k+1). The denominator is den = 3^L for L = len(w), and hi = lo + 1.
func Interval(w Word) (lo, hi, den int64) {
	mustValid(w)
	if len(w) > 39 {
		panic("cantor: the word is too long for int64")
	}
	den = 1
	for i := 0; i < len(w); i++ {
		lo = 3 * lo
		den = 3 * den
		if w[i] == '1' {
			lo += 2
		}
	}
	return lo, lo + 1, den
}

// endregion

// region alpha

// Split returns the word of the letters of w at the even places 0, 2, 4, ... and the word of the letters at the odd
// places 1, 3, 5, .... On cylinders it is the alternate-digit map: alpha([w]) = [x] x [y] for (x, y) = Split(w).
func Split(w Word) (x, y Word) {
	mustValid(w)
	bx := make([]byte, 0, (len(w)+1)/2)
	by := make([]byte, 0, len(w)/2)
	for i := 0; i < len(w); i++ {
		if i%2 == 0 {
			bx = append(bx, w[i])
		} else {
			by = append(by, w[i])
		}
	}
	return Word(bx), Word(by)
}

// Merge is the inverse of Split: it interleaves x and y, starting with x. It needs len(x) = len(y) or
// len(x) = len(y) + 1.
func Merge(x, y Word) Word {
	mustValid(x)
	mustValid(y)
	if len(x) != len(y) && len(x) != len(y)+1 {
		panic("cantor: Merge needs len(x) = len(y) or len(y) + 1")
	}
	b := make([]byte, 0, len(x)+len(y))
	for i := 0; i < len(x); i++ {
		b = append(b, x[i])
		if i < len(y) {
			b = append(b, y[i])
		}
	}
	return Word(b)
}

// endregion
