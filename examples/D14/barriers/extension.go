package barriers

import "slices"

// region extend

// Extend returns the value at x of the multilinear polynomial over F_p with the values f on the
// words. The entry f[i] belongs to the word that writes i in binary with len(x) letters.
func Extend(p int, f, x []int) int {
	v := slices.Clone(f)
	for _, a := range x {
		h := len(v) / 2
		for i := range h {
			v[i] = (v[i] + a*(v[h+i]-v[i]+p)) % p
		}
		v = v[:h]
	}
	return v[0]
}

// endregion extend
