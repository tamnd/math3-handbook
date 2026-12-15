// Package decimals computes the decimal expansion of a fraction p/q by long
// division, as in Section 11.4 of F1 Proofs.
//
// Long division keeps a remainder r with 0 <= r < q. Each step writes the
// digit 10r div q and keeps the remainder 10r mod q. There are only q
// possible remainders, so a remainder comes back, and from then on the digits
// repeat. The text prints the regions between a line "// region <name>" and
// the next line "// endregion".
package decimals

// region expand
// Expand gives the digits of p/q after the point, for 0 <= p < q, split into
// the part before the repeating block and the repeating block itself. A
// terminating decimal has the repeating block "0".
func Expand(p, q int) (head, block string) {
	digits := []byte{}
	seen := map[int]int{} // the remainder -> the place where it first came
	r := p
	for {
		if at, ok := seen[r]; ok { // r came before, at place at
			return string(digits[:at]), string(digits[at:])
		}
		seen[r] = len(digits)
		digits = append(digits, byte('0'+10*r/q)) // the next digit
		r = 10 * r % q                            // the next remainder
	}
}
// endregion
