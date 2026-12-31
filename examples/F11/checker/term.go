// Package checker is a small checker for Martin-Löf type theory with
// Π, Σ, the types Bool and Nat, identity types and one universe U, for
// F11 Homotopy Type Theory, Chapter 12. It has based path induction (J)
// and no axiom K. Terms are checked by bidirectional rules, and types are
// compared by normalization by evaluation.
package checker

// Kind names the form of a term or of a value.
type Kind int

// The forms. Split, If, Ind and J are the eliminators of Σ, Bool, Nat and Id.
const (
	Var Kind = iota
	Ref
	U
	Pi
	Lam
	App
	Sigma
	Pair
	Split
	Bool
	False
	True
	If
	Nat
	Zero
	Succ
	Ind
	Id
	Refl
	J
	Ann
)

// A Term is a form with its arguments. I is the de Bruijn index of a
// variable, and N is the name of a definition.
type Term struct {
	K Kind
	I int
	N string
	A []Arg
}

// An Arg is an argument of a form, under the variables that it binds.
type Arg struct {
	Names []string
	T     *Term
}

// The principal argument of each eliminator, by its place.
var principal = map[Kind]int{App: 0, Split: 2, If: 3, Ind: 3, J: 2}
