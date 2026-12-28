// Package collapse has the notations of Section 12.4 of F13 for the ordinals that are built from 0 and Omega with sums,
// powers of omega and the function psi: their normal form, their order and the list of all notations of a size.
//
// The fields of a notation are not exported. So every notation that another package can get is normal: it is the zero
// value 0, or it comes from Pow, Psi, Add or FromTerms, and these refuse or simplify all other expressions.
package collapse

import (
	"cmp"
	"errors"
	"fmt"
	"strconv"
	"strings"
)

// kind says which of the three signs a term begins with.
type kind int

const (
	power kind = iota // w^arg, the zero value of kind, so the term Term{} is w^0 = 1
	psi               // psi(arg)
	omega             // Omega, with arg = 0
)

// Term is Omega, a power w^a or a value psi(a) (def:impd-notation).
type Term struct {
	kind kind
	arg  Notation
}

// Notation is a sum of terms that do not go up (def:impd-notation). The zero value is 0.
type Notation struct{ terms []Term }

// MaxSize is the largest size for which All makes the list.
const MaxSize = 7

// Errors for wrong input.
var (
	ErrOrder     = errors.New("a term is larger than the term before it")
	ErrNotNormal = errors.New("psi(a) is not normal: a value psi(b) with b >= a occurs in a outside of any other psi")
	ErrSize      = errors.New("the size is negative or too large")
)

// Zero is 0, One is w^0, Omega is the sign for the first uncountable ordinal.
var (
	Zero  = Notation{}
	One   = Pow(Zero)
	Omega = single(Term{kind: omega})
)

// single returns the sum with the one term t.
func single(t Term) Notation { return Notation{[]Term{t}} }

// region compare

// Compare returns -1, 0 or 1 if a is smaller than b, equal to b or larger than b (alg:impd-compare).
func Compare(a, b Notation) int {
	for i := 0; i < len(a.terms) && i < len(b.terms); i++ {
		if c := compareTerms(a.terms[i], b.terms[i]); c != 0 {
			return c // the first terms that differ decide
		}
	}
	return cmp.Compare(len(a.terms), len(b.terms))
}

// compareTerms compares two terms. Omega and each psi(b) are fixed points of the power of w.
func compareTerms(s, t Term) int {
	switch {
	case s.kind == t.kind:
		return Compare(s.arg, t.arg)
	case s.kind == power:
		return Compare(s.arg, single(t)) // w^a against t = w^t
	case t.kind == power:
		return Compare(single(s), t.arg)
	default:
		return cmp.Compare(s.kind, t.kind) // psi(b) < Omega
	}
}

// Normal tells if psi(a) is a notation: each psi(b) that occurs in a outside of any other psi has b < a.
func Normal(a Notation) bool {
	for _, b := range outer(a) {
		if Compare(b, a) >= 0 {
			return false
		}
	}
	return true
}

// outer returns the arguments b of all psi(b) that occur in a outside of any other psi.
func outer(a Notation) []Notation {
	var list []Notation
	for _, t := range a.terms {
		switch t.kind {
		case psi:
			list = append(list, t.arg)
		case power:
			list = append(list, outer(t.arg)...)
		}
	}
	return list
}

// endregion

// Pow returns the notation of w^a. If a is the single term Omega or psi(b), it is a itself.
func Pow(a Notation) Notation {
	if len(a.terms) == 1 && a.terms[0].kind != power {
		return a
	}
	return single(Term{power, a})
}

// Psi returns the term psi(a), or ErrNotNormal.
func Psi(a Notation) (Notation, error) {
	if !Normal(a) {
		return Zero, fmt.Errorf("psi(%v): %w", a, ErrNotNormal)
	}
	return single(Term{psi, a}), nil
}

// Add returns the notation of a + b: the terms of a that are smaller than the first term of b vanish.
func Add(a, b Notation) Notation {
	if len(b.terms) == 0 {
		return a
	}
	k := len(a.terms)
	for k > 0 && compareTerms(a.terms[k-1], b.terms[0]) < 0 {
		k--
	}
	return Notation{append(append([]Term(nil), a.terms[:k]...), b.terms...)}
}

// FromTerms returns the sum of these terms, or ErrOrder if they go up. A term of another package is always normal, since
// it comes from Terms or is the zero value w^0.
func FromTerms(terms ...Term) (Notation, error) {
	for i := 1; i < len(terms); i++ {
		if compareTerms(terms[i-1], terms[i]) < 0 {
			return Zero, fmt.Errorf("term %d: %w", i, ErrOrder)
		}
	}
	return Notation{append([]Term(nil), terms...)}, nil
}

// Terms returns a copy of the list of the terms of a.
func (a Notation) Terms() []Term { return append([]Term(nil), a.terms...) }

// Size returns the number of signs Omega, w^ and psi in a.
func (a Notation) Size() int {
	n := 0
	for _, t := range a.terms {
		n += 1 + t.arg.Size()
	}
	return n
}

// All returns all notations of the given size.
func All(size int) ([]Notation, error) {
	if size < 0 || size > MaxSize {
		return nil, fmt.Errorf("%d: %w", size, ErrSize)
	}
	all := [][]Notation{{Zero}}
	first := [][]Term{nil} // first[k] has all terms with k signs
	for n := 1; n <= size; n++ {
		var terms []Term
		if n == 1 {
			terms = append(terms, Term{kind: omega})
		}
		for _, a := range all[n-1] {
			if p := Pow(a); p.Size() == n {
				terms = append(terms, p.terms[0])
			}
			if Normal(a) {
				terms = append(terms, Term{psi, a})
			}
		}
		first = append(first, terms)
		var list []Notation
		for k := 1; k <= n; k++ {
			for _, t := range first[k] {
				for _, rest := range all[n-k] {
					if a, err := FromTerms(append([]Term{t}, rest.terms...)...); err == nil {
						list = append(list, a)
					}
				}
			}
		}
		all = append(all, list)
	}
	return all[size], nil
}

// String writes a notation with numbers for the finite sums and equal terms collected, as in O+psi(O)*2+w^(2)+3.
func (a Notation) String() string {
	if len(a.terms) == 0 {
		return "0"
	}
	var parts []string
	for i := 0; i < len(a.terms); {
		j := i
		for j < len(a.terms) && compareTerms(a.terms[i], a.terms[j]) == 0 {
			j++
		}
		t, n := a.terms[i], strconv.Itoa(j-i)
		i = j
		s := "O"
		switch {
		case t.kind == psi:
			s = fmt.Sprintf("psi(%v)", t.arg)
		case t.kind == power && len(t.arg.terms) == 0:
			parts = append(parts, n)
			continue
		case t.kind == power:
			s = fmt.Sprintf("w^(%v)", t.arg)
		}
		if n != "1" {
			s += "*" + n
		}
		parts = append(parts, s)
	}
	return strings.Join(parts, "+")
}
