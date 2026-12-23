// Package hyperbolic runs Dehn's algorithm with one relator and computes the constant of the condition with four points
// for a finite metric space (Chapter 4 of G17).
package hyperbolic

import "strings"

// Surface is the relator [a, b][c, d] of the surface group of genus 2. A capital letter is an inverse.
const Surface = "abABcdCD"

// Inverse returns the inverse word.
func Inverse(w string) string {
	v := make([]byte, len(w))
	for i := range v {
		v[i] = w[len(w)-1-i] ^ 0x20
	}
	return string(v)
}

// region dehn

// Dehn shortens the word w with the relator r and returns the last word and the number of replacements. A letter is a
// byte, and s^0x20 is the inverse of s. A part u of w with at least run letters is replaced if uv is a cyclic
// conjugate of r or of its inverse.
func Dehn(w, r string, run int) (string, int) {
	table := r + r + "|" + Inverse(r+r)
	left, right := []byte{}, []byte{} // the tops of both stacks are at the end
	for i := len(w) - 1; i >= 0; i-- {
		right = append(right, w[i])
	}
	count := 0
	for len(right) > 0 {
		s := right[len(right)-1]
		right = right[:len(right)-1]
		if n := len(left); n > 0 && left[n-1] == s^0x20 {
			left = left[:n-1]
			continue
		}
		left = append(left, s)
		for k := min(len(r), len(left)); k >= run; k-- {
			cut := len(left) - k
			i := strings.Index(table, string(left[cut:]))
			if i < 0 {
				continue
			}
			for _, x := range []byte(table[i+k : i+len(r)]) {
				right = append(right, x^0x20)
			}
			left = left[:cut]
			count++
			break
		}
	}
	return string(left), count
}

// endregion
