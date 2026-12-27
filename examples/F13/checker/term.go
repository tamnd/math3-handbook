// Package checker gives the programs of F13, Chapter 1. Term and Parse handle the closed terms of the calculus of
// Section sec:hilp-opening. Check is the proof checker for that calculus (Algorithm alg:hilp-check), and Search finds
// the equations that have a derivation inside a bound. CheckValues and Prove do the same for the equations f(n) = m of
// primitive recursive arithmetic, as in the proof of Theorem thm:hilp-provable-completeness.
package checker

import "fmt"

// Term is a closed term. The operation Op is '0', 'S' or '+'; a sum uses L and R, a successor uses L.
type Term struct {
	Op   byte
	L, R *Term
}

// Zero is the term 0.
var Zero = &Term{Op: '0'}

// S gives the term S(t).
func S(t *Term) *Term { return &Term{Op: 'S', L: t} }

// Add gives the term (t + u).
func Add(t, u *Term) *Term { return &Term{Op: '+', L: t, R: u} }

// Num gives the numeral of n, the term with n signs S before 0.
func Num(n int) *Term {
	t := Zero
	for ; n > 0; n-- {
		t = S(t)
	}
	return t
}

// String writes a term without spaces, with brackets around each sum: S(S0+0) is written "S(S0+0)".
func (t *Term) String() string {
	switch t.Op {
	case 'S':
		return "S" + t.L.String()
	case '+':
		return "(" + t.L.String() + "+" + t.R.String() + ")"
	}
	return "0"
}

// Same reports whether t and u are the same string.
func Same(t, u *Term) bool {
	if t.Op != u.Op {
		return false
	}
	return t.Op == '0' || Same(t.L, u.L) && (t.Op == 'S' || Same(t.R, u.R))
}

// Signs counts the signs 0, S and + of a term. Brackets are not counted.
func (t *Term) Signs() int {
	switch t.Op {
	case 'S':
		return 1 + t.L.Signs()
	case '+':
		return 1 + t.L.Signs() + t.R.Signs()
	}
	return 1
}

// CountS counts the signs S of a term. This is the property that every rule of the calculus keeps.
func (t *Term) CountS() int {
	switch t.Op {
	case 'S':
		return 1 + t.L.CountS()
	case '+':
		return t.L.CountS() + t.R.CountS()
	}
	return 0
}

// Parse reads a term. A sum needs its brackets, except for one sum on the outside: "SS0+SS0" is allowed.
func Parse(s string) (*Term, error) {
	t, rest, err := parse(s)
	if err == nil && rest != "" && rest[0] == '+' {
		var u *Term
		if u, rest, err = parse(rest[1:]); err == nil {
			t = Add(t, u)
		}
	}
	if err == nil && rest != "" {
		err = fmt.Errorf("checker: %q is left over in %q", rest, s)
	}
	return t, err
}

func parse(s string) (*Term, string, error) {
	if s == "" {
		return nil, "", fmt.Errorf("checker: a term is missing")
	}
	switch s[0] {
	case '0':
		return Zero, s[1:], nil
	case 'S':
		t, rest, err := parse(s[1:])
		if err != nil {
			return nil, "", err
		}
		return S(t), rest, nil
	case '(':
		t, rest, err := parse(s[1:])
		if err != nil {
			return nil, "", err
		}
		if rest == "" || rest[0] != '+' {
			return nil, "", fmt.Errorf("checker: a + is missing in %q", s)
		}
		u, rest, err := parse(rest[1:])
		if err != nil {
			return nil, "", err
		}
		if rest == "" || rest[0] != ')' {
			return nil, "", fmt.Errorf("checker: a closing bracket is missing in %q", s)
		}
		return Add(t, u), rest[1:], nil
	}
	return nil, "", fmt.Errorf("checker: no term starts with %q", s[:1])
}

// Terms lists all closed terms with at most n signs, the shorter terms first.
func Terms(n int) []*Term {
	by := make([][]*Term, n+1)
	var all []*Term
	for k := 1; k <= n; k++ {
		if k == 1 {
			by[1] = []*Term{Zero}
		}
		for _, t := range by[k-1] {
			by[k] = append(by[k], S(t))
		}
		for i := 1; i <= k-2; i++ {
			for _, t := range by[i] {
				for _, u := range by[k-1-i] {
					by[k] = append(by[k], Add(t, u))
				}
			}
		}
		all = append(all, by[k]...)
	}
	return all
}
