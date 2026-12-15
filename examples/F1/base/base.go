// Package base writes natural numbers in a base b >= 2 and reads them back,
// as Section 8.6 of F1 Proofs does: the digits come from repeated division
// with remainder, and Horner's rule turns digits into the number.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package base

// ToBase returns the digits of n in base b, the most significant digit
// first. ToBase(0, b) is the single digit 0. It panics if b < 2.
func ToBase(n uint64, b uint64) []uint64 {
	if b < 2 {
		panic("base must be at least 2")
	}
	// region to-base
	digits := []uint64{n % b}
	for n >= b {
		n /= b
		digits = append(digits, n%b) // the next digit, from the right
	}
	// reverse, so that the most significant digit comes first
	for i, j := 0, len(digits)-1; i < j; i, j = i+1, j-1 {
		digits[i], digits[j] = digits[j], digits[i]
	}
	return digits
	// endregion
}

// FromBase returns the number with the given digits in base b, the most
// significant digit first, by Horner's rule.
func FromBase(digits []uint64, b uint64) uint64 {
	// region from-base
	var n uint64
	for _, d := range digits {
		n = n*b + d // shift one place left, then add the digit
	}
	return n
	// endregion
}
