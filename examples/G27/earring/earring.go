// Package earring has the programs of G27 Chapter 9. It works with reduced words in the free groups F_n of the
// finite stages W_n = C_1 u ... u C_n of the Hawaiian earring, with the maps F_m -> F_n (m >= n) that the retractions
// rho_n of W onto W_n induce, and with the images in F_n of two kinds of loops in W: the loops l_S that run once
// round each circle C_k with k in a set S, and the commutator loop c that runs [a_k, a_{k+1}] for k = 1, 2, ...
package earring

import (
	"fmt"
	"strings"
)

// Word is a word in the letters a_1, a_2, ...: the entry k > 0 stands for a_k and the entry -k for its inverse.
// The entry 0 is not a letter.
type Word []int

// Reduce returns the reduced form of w. It cancels each pair x x^{-1} until no such pair is left. One pass with a
// stack is enough, since a cancellation can only make the two letters around it adjacent.
func Reduce(w Word) Word {
	out := Word{}
	for _, x := range w {
		if x == 0 {
			panic("earring: 0 is not a letter")
		}
		if n := len(out); n > 0 && out[n-1] == -x {
			out = out[:n-1]
		} else {
			out = append(out, x)
		}
	}
	return out
}

// IsReduced reports whether w has no pair x x^{-1} of adjacent letters.
func IsReduced(w Word) bool {
	for i := 1; i < len(w); i++ {
		if w[i] == -w[i-1] {
			return false
		}
	}
	return true
}

// Concat returns the reduced form of the product of the words.
func Concat(ws ...Word) Word {
	all := Word{}
	for _, w := range ws {
		all = append(all, w...)
	}
	return Reduce(all)
}

// Inverse returns the inverse of w: the letters in the reverse order, each inverted.
func Inverse(w Word) Word {
	out := make(Word, len(w))
	for i, x := range w {
		out[len(w)-1-i] = -x
	}
	return out
}

// Truncate returns the image of w in F_n under the map that the retraction rho_n induces: it deletes each letter
// a_k or a_k^{-1} with k > n and reduces the rest.
func Truncate(w Word, n int) Word {
	kept := Word{}
	for _, x := range w {
		if x <= n && x >= -n {
			kept = append(kept, x)
		}
	}
	return Reduce(kept)
}

// Commutator returns the word [a_k, a_l] = a_k a_l a_k^{-1} a_l^{-1}.
func Commutator(k, l int) Word { return Word{k, l, -k, -l} }

// CommutatorLoopImage returns the image in F_n of the class of the commutator loop c. The loop runs [a_k, a_{k+1}]
// on the interval J_k for each k >= 1, and rho_n kills the letters a_k with k > n, so the image is the reduced form
// of [a_1, a_2] [a_2, a_3] ... [a_n, a_{n+1}] with a_{n+1} deleted.
func CommutatorLoopImage(n int) Word {
	w := Word{}
	for k := 1; k <= n; k++ {
		w = append(w, Commutator(k, k+1)...)
	}
	return Truncate(w, n)
}

// SubsetLoopImage returns the image in F_n of the class of the loop l_S: the letters a_k with k in S and k <= n,
// in increasing order. The set S is given by its indicator function.
func SubsetLoopImage(inS func(int) bool, n int) Word {
	w := Word{}
	for k := 1; k <= n; k++ {
		if inS(k) {
			w = append(w, k)
		}
	}
	return w
}

// String writes a word as a1 a2 A1 for a_1 a_2 a_1^{-1}, and 1 for the empty word.
func (w Word) String() string {
	if len(w) == 0 {
		return "1"
	}
	parts := make([]string, len(w))
	for i, x := range w {
		if x > 0 {
			parts[i] = fmt.Sprintf("a%d", x)
		} else {
			parts[i] = fmt.Sprintf("A%d", -x)
		}
	}
	return strings.Join(parts, " ")
}
