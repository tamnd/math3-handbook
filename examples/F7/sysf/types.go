// Package sysf is System F, the polymorphic λ-calculus of F7 Type Theory,
// Chapter 5.
//
// It has the types of System F with ∀ (types.go), terms in the style of
// Church with type abstraction ΛX.M and type application M [A] and a parser
// that knows the encodings of the chapter by name (term.go), a checker that
// prints the typing derivation (check.go), reduction with type erasure and
// step counts (reduce.go), and the encodings of data with their decoding and
// the free theorem of lists (encode.go).
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package sysf

import (
	"fmt"
	"strings"
)

// TKind is the kind of a type.
type TKind int

// The kinds of types: a type variable X, A → B and ∀X.A.
const (
	TVar TKind = iota
	Arrow
	Forall
)

// Type is a type of System F. A ∀X.A has the bound variable in Name and the
// body in R.
type Type struct {
	Kind TKind
	Name string // of TVar and Forall
	L, R *Type  // L of Arrow; R of Arrow and Forall
}

// TV, Fn and All build types.
func TV(x string) *Type           { return &Type{Kind: TVar, Name: x} }
func Fn(a, b *Type) *Type         { return &Type{Kind: Arrow, L: a, R: b} }
func All(x string, a *Type) *Type { return &Type{Kind: Forall, Name: x, R: a} }

// FTV says whether the type variable x is free in a.
func FTV(x string, a *Type) bool {
	switch a.Kind {
	case TVar:
		return a.Name == x
	case Arrow:
		return FTV(x, a.L) || FTV(x, a.R)
	}
	return a.Name != x && FTV(x, a.R)
}

// fresh gives a name built from x that the test avoid rejects.
func fresh(x string, avoid func(string) bool) string {
	base := strings.TrimRight(x, "0123456789′")
	for i := 1; ; i++ {
		y := fmt.Sprintf("%s%d", base, i)
		if !avoid(y) {
			return y
		}
	}
}

// region sysf-tsubst
// TSubst gives a[x := b]. A bound variable of a that is free in b is renamed
// first, so that no free variable of b is captured.
func TSubst(a *Type, x string, b *Type) *Type {
	switch a.Kind {
	case TVar:
		if a.Name == x {
			return b
		}
		return a
	case Arrow:
		return Fn(TSubst(a.L, x, b), TSubst(a.R, x, b))
	}
	if a.Name == x || !FTV(x, a.R) {
		return a
	}
	y, body := a.Name, a.R
	if FTV(y, b) {
		z := fresh(y, func(z string) bool { return FTV(z, b) || FTV(z, body) })
		y, body = z, TSubst(body, a.Name, TV(z))
	}
	return All(y, TSubst(body, x, b))
}

// endregion

// TEqual says whether two types are equal up to the names of bound
// variables.
func TEqual(a, b *Type) bool { return tequal(a, b, nil, nil) }

func tequal(a, b *Type, ea, eb []string) bool {
	if a.Kind != b.Kind {
		return false
	}
	switch a.Kind {
	case TVar:
		i, j := lastIndex(ea, a.Name), lastIndex(eb, b.Name)
		if i < 0 && j < 0 {
			return a.Name == b.Name
		}
		return len(ea)-i == len(eb)-j && i >= 0 && j >= 0
	case Arrow:
		return tequal(a.L, b.L, ea, eb) && tequal(a.R, b.R, ea, eb)
	}
	return tequal(a.R, b.R, append(ea[:len(ea):len(ea)], a.Name), append(eb[:len(eb):len(eb)], b.Name))
}

func lastIndex(xs []string, x string) int {
	for i := len(xs) - 1; i >= 0; i-- {
		if xs[i] == x {
			return i
		}
	}
	return -1
}

// String prints a type with the fewest brackets. A type that has the shape of
// an encoding of the chapter is printed by its name: Bool, Nat, A × B, A + B
// and List A.
func (a *Type) String() string {
	s, _ := show(a)
	return s
}

// show prints a type and gives its level: 0 for ∀, 1 for →, 2 for +, 3 for ×,
// 4 for List A and 5 for a variable, Bool and Nat. A part is put in brackets
// when its level is below the level that its place needs.
func show(a *Type) (string, int) {
	if s, l, ok := short(a); ok {
		return s, l
	}
	switch a.Kind {
	case TVar:
		return a.Name, 5
	case Arrow:
		return part(a.L, 2) + " → " + part(a.R, 0), 1
	}
	return "∀" + a.Name + "." + part(a.R, 0), 0
}

func part(a *Type, need int) string {
	s, l := show(a)
	if l < need {
		return "(" + s + ")"
	}
	return s
}

// short gives the name and the level of a type that has the shape of an
// encoding.
func short(a *Type) (string, int, bool) {
	if a.Kind != Forall || a.R.Kind != Arrow {
		return "", 0, false
	}
	x, f, r := a.Name, a.R.L, a.R.R
	isX := func(t *Type) bool { return t.Kind == TVar && t.Name == x }
	free := func(ts ...*Type) bool {
		for _, t := range ts {
			if FTV(x, t) {
				return false
			}
		}
		return true
	}
	arrow := func(t *Type) bool { return t.Kind == Arrow }
	switch {
	case isX(f) && arrow(r) && isX(r.L) && isX(r.R): // ∀X.X → X → X
		return "Bool", 5, true
	case arrow(f) && arrow(r) && isX(r.L) && isX(r.R) && isX(f.L) && isX(f.R): // ∀X.(X → X) → X → X
		return "Nat", 5, true
	case arrow(f) && arrow(r) && isX(r.L) && isX(r.R) && arrow(f.R) && isX(f.R.L) && isX(f.R.R) && free(f.L):
		return "List " + part(f.L, 5), 4, true // ∀X.(A → X → X) → X → X
	case isX(r) && arrow(f) && arrow(f.R) && isX(f.R.R) && free(f.L, f.R.L): // ∀X.(A → B → X) → X
		return part(f.L, 4) + " × " + part(f.R.L, 4), 3, true
	case arrow(r) && isX(r.R) && arrow(f) && isX(f.R) && arrow(r.L) && isX(r.L.R) && free(f.L, r.L.L):
		return part(f.L, 3) + " + " + part(r.L.L, 3), 2, true // ∀X.(A → X) → (B → X) → X
	}
	return "", 0, false
}
