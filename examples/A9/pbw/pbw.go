// Package pbw computes in the universal enveloping algebra of a Lie algebra with a finite ordered basis. It rewrites
// words into ordered monomials, counts the ordered monomials of bounded degree, and finds the dimensions of the
// homogeneous parts of a free Lie algebra. All arithmetic is exact, with big.Rat and big.Int.
package pbw

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
	"github.com/tamnd/math3-handbook/examples/A9/killing"
)

// This file serves A9, Chapter 10, "The universal enveloping algebra and the PBW theorem".

// Element is an element of the tensor algebra as a sum of words: the word "\x02\x00" stands for x_2 x_0, and the value
// is its coefficient. No coefficient is 0.
type Element map[string]*big.Rat

// Word returns the element with the one word x_{i_1} x_{i_2} ... and the coefficient 1.
func Word(letters ...byte) Element {
	return Element{string(letters): big.NewRat(1, 1)}
}

// add puts c times the word w into the element.
func (u Element) add(w string, c *big.Rat) {
	s := new(big.Rat).Set(c)
	if old, ok := u[w]; ok {
		s.Add(s, old)
	}
	if s.Sign() == 0 {
		delete(u, w)
		return
	}
	u[w] = s
}

// Sum returns u + c v.
func Sum(u, v Element, c *big.Rat) Element {
	s := Element{}
	for w, a := range u {
		s.add(w, a)
	}
	for w, a := range v {
		s.add(w, new(big.Rat).Mul(a, c))
	}
	return s
}

// Product returns the product uv in the tensor algebra: it writes the words one after the other.
func Product(u, v Element) Element {
	p := Element{}
	for w, a := range u {
		for x, b := range v {
			p.add(w+x, new(big.Rat).Mul(a, b))
		}
	}
	return p
}

// Rewrite returns the sum of ordered monomials that equals u in the enveloping algebra. The entry c[i][j] lists the
// coordinates of the bracket [x_i, x_j]. The words of u are used up.
func Rewrite(u Element, c killing.Constants) Element {
	out := Element{}
	// region rewrite
	for len(u) > 0 {
		for w, a := range u {
			delete(u, w)
			i := descent(w) // the first i with w[i] > w[i+1], or -1
			if i < 0 {
				out.add(w, a)
				continue
			}
			x, y := w[i], w[i+1]
			u.add(w[:i]+string([]byte{y, x})+w[i+2:], a) // the swap
			for l, b := range c[x][y] {                  // the bracket
				if b.Sign() != 0 {
					v := w[:i] + string([]byte{byte(l)}) + w[i+2:]
					u.add(v, new(big.Rat).Mul(a, b))
				}
			}
		}
	}
	return out
	// endregion
}

// descent returns the first place where the word goes down, or -1 for an ordered word.
func descent(w string) int {
	for i := 0; i+1 < len(w); i++ {
		if w[i] > w[i+1] {
			return i
		}
	}
	return -1
}

// SL2 returns the structure constants of sl_2 in the ordered basis f, h, e.
func SL2() killing.Constants {
	f := algebras.Unit(2, 2, 1)
	h := algebras.FromInts([][]int64{{1, 0}, {0, -1}})
	e := algebras.Unit(2, 1, 2)
	return killing.StructureConstants(algebras.Algebra{Basis: []algebras.Matrix{f, h, e}})
}

// Count returns the numbers of ordered monomials in d letters of the degrees at most 0, 1, ..., top.
func Count(d, top int) []*big.Int {
	// region count
	n := make([]*big.Int, top+1) // with no letter there is only the monomial 1
	for k := range n {
		n[k] = big.NewInt(1)
	}
	for range d { // one more letter: use it no time, or once more
		for k := 1; k <= top; k++ {
			n[k].Add(n[k], n[k-1])
		}
	}
	return n
	// endregion
}

// FreeDims returns the dimensions l_1, ..., l_top of the homogeneous parts of the free Lie algebra on n letters.
// The entry 0 of the result is not used.
func FreeDims(n int64, top int) []*big.Int {
	// region witt
	l := make([]*big.Int, top+1)
	power := big.NewInt(1)
	for m := 1; m <= top; m++ {
		power.Mul(power, big.NewInt(n)) // n^m, the number of words
		rest := new(big.Int).Set(power)
		for d := 1; d < m; d++ {
			if m%d == 0 { // take away d l_d for the proper divisors
				rest.Sub(rest, new(big.Int).Mul(big.NewInt(int64(d)), l[d]))
			}
		}
		l[m] = rest.Div(rest, big.NewInt(int64(m)))
	}
	return l
	// endregion
}
