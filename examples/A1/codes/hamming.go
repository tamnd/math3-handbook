// Package codes holds the listings of A1 Linear Algebra, Chapter 4
// (Vector spaces and subspaces): the Hamming code over the field of two
// elements.
//
// The text prints the parts of these files between a line
// "// region <name>" and the next line "// endregion".
package codes

// Word is a word of 7 bits, each 0 or 1. Place i of the book is w[i-1].
type Word [7]uint8

// Encode puts the 4 data bits at the places 3, 5, 6 and 7, and chooses
// the check bits at the places 1, 2 and 4 so that the word is in the
// null space of the check matrix H.
func Encode(d [4]uint8) Word {
	var w Word
	// region encode
	w[2], w[4], w[5], w[6] = d[0], d[1], d[2], d[3]
	w[0] = (w[2] + w[4] + w[6]) % 2 // row 1 of H: places 1, 3, 5, 7
	w[1] = (w[2] + w[5] + w[6]) % 2 // row 2 of H: places 2, 3, 6, 7
	w[3] = (w[4] + w[5] + w[6]) % 2 // row 3 of H: places 4, 5, 6, 7
	// endregion
	return w
}

// Syndrome returns H w read as a number in base two: 0 for a code word,
// and the place of the error when one bit is wrong.
func Syndrome(w Word) int {
	// region syndrome
	s := 0
	for i := 0; i < 7; i++ {
		if w[i] == 1 {
			s ^= i + 1 // column i+1 of H is the number i+1 in base two
		}
	}
	return s
	// endregion
}

// Correct flips the bit that the syndrome names, if any, and returns the
// 4 data bits.
func Correct(w Word) [4]uint8 {
	if s := Syndrome(w); s != 0 {
		w[s-1] ^= 1
	}
	return [4]uint8{w[2], w[4], w[5], w[6]}
}
