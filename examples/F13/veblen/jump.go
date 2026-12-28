package veblen

import (
	"cmp"
	"errors"
	"fmt"
	"math"
)

// Table is the beginning f(0), ..., f(N-1) of a one-to-one function on the numbers.
type Table struct{ f []int }

// Errors for wrong tables and places.
var (
	ErrTable = errors.New("not the table of a one-to-one function on the numbers")
	ErrPlace = errors.New("the number is outside of the table")
)

// NewTable returns the table with the given values. It refuses negative values, values that occur twice, and
// math.MaxInt, since a coefficient in Falling can be the value plus 1.
func NewTable(values ...int) (Table, error) {
	seen := map[int]bool{}
	for i, v := range values {
		if v < 0 || v == math.MaxInt || seen[v] {
			return Table{}, fmt.Errorf("value %d at %d: %w", v, i, ErrTable)
		}
		seen[v] = true
	}
	return Table{append([]int(nil), values...)}, nil
}

// check refuses numbers outside of the table.
func (t Table) check(ns ...int) error {
	for _, n := range ns {
		if n < 0 || n >= len(t.f) {
			return fmt.Errorf("%d: %w", n, ErrPlace)
		}
	}
	return nil
}

// region jump

// trueAt tells if n is true at s: f(k) > f(n) for all k with n < k <= s.
func (t Table) trueAt(n, s int) bool {
	for k := n + 1; k <= s; k++ {
		if t.f[k] < t.f[n] {
			return false
		}
	}
	return n <= s
}

// before tells if m comes before n in the order X of thm:pdic-girard-hirst.
func (t Table) before(m, n int) bool {
	if n < m {
		return t.trueAt(n, m)
	}
	return m < n && !t.trueAt(m, n)
}

// endregion

// TrueAt is trueAt for numbers n and s in the table.
func (t Table) TrueAt(n, s int) (bool, error) {
	if err := t.check(n, s); err != nil {
		return false, err
	}
	return t.trueAt(n, s), nil
}

// Before is before for numbers m and n in the table.
func (t Table) Before(m, n int) (bool, error) {
	if err := t.check(m, n); err != nil {
		return false, err
	}
	return t.before(m, n), nil
}

// Exponent is a member of the order X': the pair (N, I) with I = 0 or 1, or the member T on top.
type Exponent struct {
	Top  bool
	N, I int
}

// Power is a term w^Exp times Coeff with Coeff > 0.
type Power struct {
	Exp   Exponent
	Coeff int
}

// Falling returns the element a_s of w^(X') in the proof of thm:pdic-girard-hirst, with its largest exponent first.
func (t Table) Falling(s int) ([]Power, error) {
	if err := t.check(s); err != nil {
		return nil, err
	}
	a, last, value := []Power(nil), 0, -1 // the last number that is true at s, and f of it
	for n := 0; n <= s; n++ {
		if !t.trueAt(n, s) {
			continue
		}
		a = append(a, Power{Exponent{Top: value < 0, N: last}, t.f[n] - value})
		last, value = n, t.f[n]
	}
	return append(a, Power{Exponent{N: s, I: 1}, 1}), nil
}

// compareExponents compares two members of X'.
func (t Table) compareExponents(x, y Exponent) int {
	switch {
	case x.Top || y.Top:
		return cmp.Compare(b2i(x.Top), b2i(y.Top))
	case x.N == y.N:
		return cmp.Compare(x.I, y.I)
	case t.before(x.N, y.N):
		return -1
	default:
		return 1
	}
}

// ComparePowers compares two sums that come from Falling of the same table. It can panic if a number in them is
// outside of the table.
func (t Table) ComparePowers(a, b []Power) int {
	for i := 0; i < len(a) && i < len(b); i++ {
		if c := t.compareExponents(a[i].Exp, b[i].Exp); c != 0 {
			return c
		}
		if c := cmp.Compare(a[i].Coeff, b[i].Coeff); c != 0 {
			return c
		}
	}
	return cmp.Compare(len(a), len(b))
}

// b2i returns 1 for true and 0 for false.
func b2i(b bool) int {
	if b {
		return 1
	}
	return 0
}
