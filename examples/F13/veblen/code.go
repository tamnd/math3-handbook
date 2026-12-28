// Package veblen has the codes of Chapter 11 of F13 for the ordinals below Gamma_0: comparison, sums, the functions
// phi_a and the list of all codes up to a size. The file jump.go has the order of Section 11.4 for a table of a function.
//
// The fields of a code are not exported. So every code that another package can get is in normal form: it is the code 0,
// or it comes from FromTerms, which refuses all other lists, or from a function of this package.
package veblen

import (
	"cmp"
	"errors"
	"fmt"
	"strconv"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

// Term is a value phi_Index(Arg).
type Term struct{ Index, Arg Code }

// Code is a code for an ordinal below Gamma_0 (def:pdic-code), a sum of terms that do not go up. The zero value is 0.
type Code struct{ terms []Term }

// MaxSize is the largest size for which Codes makes the list of all codes.
const MaxSize = 8

// Errors for wrong input.
var (
	ErrOrder = errors.New("a term is larger than the term before it")
	ErrFixed = errors.New("a term phi_a(b) is equal to its argument b")
	ErrSize  = errors.New("the size is negative or too large")
)

// Zero is the code 0, One is phi_0(0), Omega is phi_0(1), and Epsilon0 is phi_1(0).
var (
	Zero     = Code{}
	One      = Phi(Zero, Zero)
	Omega    = Phi(Zero, One)
	Epsilon0 = Phi(One, Zero)
)

// region compare

// Compare returns -1, 0 or 1 if a is smaller than b, equal to b or larger than b (alg:pdic-compare).
func Compare(a, b Code) int {
	for i := 0; i < len(a.terms) && i < len(b.terms); i++ {
		if c := compareTerms(a.terms[i], b.terms[i]); c != 0 {
			return c // the first terms that differ decide
		}
	}
	return cmp.Compare(len(a.terms), len(b.terms))
}

// compareTerms compares two values with the three cases of prop:pdic-compare.
func compareTerms(s, t Term) int {
	switch c := Compare(s.Index, t.Index); {
	case c < 0:
		return Compare(s.Arg, single(t))
	case c > 0:
		return Compare(single(s), t.Arg)
	default:
		return Compare(s.Arg, t.Arg)
	}
}

// endregion

// single returns the sum with the one term t.
func single(t Term) Code { return Code{[]Term{t}} }

// isFixed tells if phi_a(b) = b: then b is one term with an index larger than a.
func isFixed(a, b Code) bool {
	return len(b.terms) == 1 && Compare(b.terms[0].Index, a) > 0
}

// FromTerms returns the code with these terms. It refuses a list that goes up and a term phi_a(b) with phi_a(b) = b.
func FromTerms(terms ...Term) (Code, error) {
	for i, t := range terms {
		if isFixed(t.Index, t.Arg) {
			return Zero, fmt.Errorf("term %d: %w", i, ErrFixed)
		}
		if i > 0 && compareTerms(terms[i-1], t) < 0 {
			return Zero, fmt.Errorf("term %d: %w", i, ErrOrder)
		}
	}
	return Code{append([]Term(nil), terms...)}, nil
}

// Terms returns a copy of the list of the terms of a.
func (a Code) Terms() []Term { return append([]Term(nil), a.terms...) }

// Phi returns the code of the value phi_a(b).
func Phi(a, b Code) Code {
	if isFixed(a, b) {
		return b
	}
	return single(Term{a, b})
}

// Add returns the code of a + b: the terms of a that are smaller than the first term of b vanish.
func Add(a, b Code) Code {
	if len(b.terms) == 0 {
		return a
	}
	k := len(a.terms)
	for k > 0 && compareTerms(a.terms[k-1], b.terms[0]) < 0 {
		k--
	}
	return Code{append(append([]Term(nil), a.terms[:k]...), b.terms...)}
}

// Size returns the number of signs phi in a.
func (a Code) Size() int {
	n := 0
	for _, t := range a.terms {
		n += 1 + t.Index.Size() + t.Arg.Size()
	}
	return n
}

// FromOrdinals returns the code of an ordinal below epsilon_0 that is given by a code of Chapter 3: each w^e becomes
// phi_0(e). It refuses a list that is not a code there.
func FromOrdinals(c ordinals.Code) (Code, error) {
	terms := make([]Term, len(c))
	for i, e := range c {
		arg, err := FromOrdinals(e)
		if err != nil {
			return Zero, err
		}
		terms[i] = Term{Zero, arg}
	}
	return FromTerms(terms...)
}

// Codes returns all codes of the given size.
func Codes(size int) ([]Code, error) {
	if size < 0 || size > MaxSize {
		return nil, fmt.Errorf("%d: %w", size, ErrSize)
	}
	all := [][]Code{{Zero}}
	for n := 1; n <= size; n++ {
		var list []Code
		for k := 1; k <= n; k++ { // the first term has k signs phi
			for i := 0; i < k; i++ {
				for _, a := range all[i] {
					for _, b := range all[k-1-i] {
						for _, rest := range all[n-k] {
							if c, err := FromTerms(append([]Term{{a, b}}, rest.terms...)...); err == nil {
								list = append(list, c)
							}
						}
					}
				}
			}
		}
		all = append(all, list)
	}
	return all[size], nil
}

// String writes a code with numbers for the finite sums and equal terms collected, as in phi(1,0)*2+phi(0,1)+3.
func (a Code) String() string {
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
		switch {
		case len(t.Index.terms) == 0 && len(t.Arg.terms) == 0:
			parts = append(parts, n)
		case j-i > 1:
			parts = append(parts, fmt.Sprintf("phi(%v,%v)*%s", t.Index, t.Arg, n))
		default:
			parts = append(parts, fmt.Sprintf("phi(%v,%v)", t.Index, t.Arg))
		}
		i = j
	}
	return strings.Join(parts, "+")
}
