// Package easton computes with the cardinals of the models of Easton's theorem. A cardinal aleph_a is stored as its
// index a.
package easton

import (
	"fmt"
	"strings"
)

// An Index is an ordinal below omega_omega of the form w_k*c[k+1] + ... + w_1*c[2] + w*c[1] + c[0], where w_j is the
// initial ordinal number j and w = w_0. The coefficients are natural numbers, and the last one is not 0.
type Index []int

// Ix makes an index from its coefficients, the finite part first.
func Ix(c ...int) Index {
	n := len(c)
	for n > 0 && c[n-1] == 0 {
		n--
	}
	return append(Index(nil), c[:n]...)
}

func (a Index) at(i int) int {
	if i < len(a) {
		return a[i]
	}
	return 0
}

// Cmp compares two ordinals: the largest term that differs decides.
func (a Index) Cmp(b Index) int {
	for i := max(len(a), len(b)) - 1; i >= 0; i-- {
		if d := a.at(i) - b.at(i); d != 0 {
			return d
		}
	}
	return 0
}

// Less reports whether a < b.
func (a Index) Less(b Index) bool { return a.Cmp(b) < 0 }

// Plus gives a + n for a natural number n.
func (a Index) Plus(n int) Index {
	b := append(Index(nil), a...)
	if len(b) == 0 {
		b = Index{0}
	}
	b[0] += n
	return Ix(b...)
}

// Cof gives the index of the cofinality of aleph_a. If the last term of a is w_j*c, then aleph_a is a limit of w_j
// smaller cardinals, and its cofinality is aleph_j.
func (a Index) Cof() Index {
	if len(a) == 0 || a[0] > 0 {
		return a
	}
	j := 1
	for a[j] == 0 {
		j++
	}
	return Ix(j - 1)
}

// Regular reports whether aleph_a is a regular cardinal.
func (a Index) Regular() bool { return a.Cof().Cmp(a) == 0 }

// String writes the ordinal with w for omega, as in w_1*2+w+3.
func (a Index) String() string {
	var terms []string
	for i := len(a) - 1; i >= 0; i-- {
		if a[i] == 0 {
			continue
		}
		if i == 0 {
			terms = append(terms, fmt.Sprint(a[0]))
			continue
		}
		s := "w"
		if i > 1 {
			s = fmt.Sprintf("w_%d", i-1)
		}
		if a[i] > 1 {
			s += fmt.Sprintf("*%d", a[i])
		}
		terms = append(terms, s)
	}
	if len(terms) == 0 {
		return "0"
	}
	return strings.Join(terms, "+")
}
