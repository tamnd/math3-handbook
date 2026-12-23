// Package models tests formulas of set theory in finite transitive sets, for F9, Chapter 1. A hereditarily finite set
// is given by its Ackermann code, as in package hfset of F3: the set with code a is a member of the set with code b
// when bit a of b is 1. A model M is a set of codes below 64, given by its own code, and the quantifiers of a formula
// run over the members of M.
package models

import (
	"fmt"
	"math/bits"

	"github.com/tamnd/math3-handbook/examples/F3/hfset"
)

// A Formula is a formula of set theory. The variables are numbered, and Var, Left, Right and Bound are numbers of
// variables.
type Formula interface{}

type (
	// Member is the atomic formula "variable Left is a member of variable Right".
	Member struct{ Left, Right int }
	// Equal is the atomic formula "variable Left equals variable Right".
	Equal struct{ Left, Right int }
	// Not is the negation of F.
	Not struct{ F Formula }
	// And is the conjunction of F and G.
	And struct{ F, G Formula }
	// ExistsIn is "there is Var in Bound with F", a bounded quantifier.
	ExistsIn struct {
		Var, Bound int
		F          Formula
	}
	// Exists is "there is Var with F". In a model M it runs over all members of M.
	Exists struct {
		Var int
		F   Formula
	}
)

// Or, Implies, Iff, ForallIn and Forall are abbreviations, as in the text.
func Or(f, g Formula) Formula      { return Not{And{Not{f}, Not{g}}} }
func Implies(f, g Formula) Formula { return Not{And{f, Not{g}}} }
func Iff(f, g Formula) Formula     { return And{Implies(f, g), Implies(g, f)} }

// ForallIn is "for each v in the set b, f".
func ForallIn(v, b int, f Formula) Formula { return Not{ExistsIn{v, b, Not{f}}} }

// Forall is "for each v, f".
func Forall(v int, f Formula) Formula { return Not{Exists{v, Not{f}}} }

// Eval reports whether f is true in the model with code m, when variable i has the value a[i]. The entries of a for
// the bound variables are overwritten. Steps counts the atomic formulas that the search looks at.
func Eval(m uint64, f Formula, a []uint64, steps *int) bool {
	// region evaluate
	switch g := f.(type) {
	case Member:
		*steps++
		return hfset.In(a[g.Left], a[g.Right])
	case Equal:
		*steps++
		return a[g.Left] == a[g.Right]
	case Not:
		return !Eval(m, g.F, a, steps)
	case And:
		return Eval(m, g.F, a, steps) && Eval(m, g.G, a, steps)
	case ExistsIn: // the values are the members of a[g.Bound] that are in m
		return search(m, a[g.Bound]&m, g.Var, g.F, a, steps)
	case Exists: // the values are all members of m
		return search(m, m, g.Var, g.F, a, steps)
	}
	// endregion
	panic(fmt.Sprintf("models: unknown formula %T", f))
}

// search tries the members of the set with code s, one after the other, as the value of variable v.
func search(m, s uint64, v int, f Formula, a []uint64, steps *int) bool {
	// region search
	for ; s != 0; s &= s - 1 { // remove the lowest bit of s after each step
		a[v] = uint64(bits.TrailingZeros64(s))
		if Eval(m, f, a, steps) {
			return true
		}
	}
	return false
	// endregion
}

// Variables of the formulas below. The first letters are free variables, the others are bound.
const (
	X = iota
	Y
	Z
	U
	V
	W
	P
	Q
	R
	S
	NumVars
)

// Bounded formulas. The letters in their names are the free variables.

// Empty is "x is empty". It uses the bound variable w.
func Empty(x, w int) Formula { return Not{ExistsIn{w, x, Equal{w, w}}} }

// Subset is "x is a subset of y". It uses the bound variable w.
func Subset(x, y, w int) Formula { return ForallIn(w, x, Member{w, y}) }

// IsPair is "z = {x, y}". It uses the bound variable w.
func IsPair(z, x, y, w int) Formula {
	return And{And{Member{x, z}, Member{y, z}}, ForallIn(w, z, Or(Equal{w, x}, Equal{w, y}))}
}

// IsSuccessor is "y is x with x added as a member". It uses the bound variable w.
func IsSuccessor(y, x, w int) Formula {
	return And{And{Subset(x, y, w), Member{x, y}}, ForallIn(w, y, Or(Member{w, x}, Equal{w, x}))}
}

// IsOrderedPair is "z = (x, y)", that is, z = {{x}, {x, y}}. It uses the bound variables p, q, w.
func IsOrderedPair(z, x, y, p, q, w int) Formula {
	return ExistsIn{p, z, And{IsPair(p, x, x, w), ExistsIn{q, z, And{IsPair(q, x, y, w), IsPair(z, p, q, w)}}}}
}

// OrderedPair is "variable Z is an ordered pair", with bounded quantifiers only.
func OrderedPair() Formula {
	return ExistsIn{U, Z, ExistsIn{X, U, ExistsIn{V, Z, ExistsIn{Y, V, IsOrderedPair(Z, X, Y, P, Q, W)}}}}
}

// OrderedPairUnbounded is the same statement with two quantifiers over the whole model.
func OrderedPairUnbounded() Formula {
	return Exists{X, Exists{Y, IsOrderedPair(Z, X, Y, P, Q, W)}}
}

// NaturalNumber is "variable X is a natural number", with bounded quantifiers only: X is transitive and linearly
// ordered by membership, and X and each member of X is empty or a successor.
func NaturalNumber() Formula {
	transitive := ForallIn(Y, X, Subset(Y, X, W))
	linear := ForallIn(Y, X, ForallIn(Z, X, Or(Member{Y, Z}, Or(Equal{Y, Z}, Member{Z, Y}))))
	low := func(v int) Formula { return Or(Empty(v, W), ExistsIn{P, v, IsSuccessor(v, P, W)}) }
	return And{And{transitive, linear}, And{low(X), ForallIn(Y, X, low(Y))}}
}

// The axioms that are one sentence. Separation and replacement have one axiom for each formula, and the functions
// Separation and Replacement below decide them for a finite model.

// Extensionality: sets with the same members are equal.
func Extensionality() Formula {
	return Forall(X, Forall(Y, Implies(Forall(Z, Iff(Member{Z, X}, Member{Z, Y})), Equal{X, Y})))
}

// Foundation: each nonempty set has a member that is disjoint from it.
func Foundation() Formula {
	return Forall(X, Implies(Not{Empty(X, W)}, ExistsIn{Y, X, Not{ExistsIn{Z, Y, Member{Z, X}}}}))
}

// Pairing: for all x and y some z contains both.
func Pairing() Formula { return Forall(X, Forall(Y, Exists{Z, And{Member{X, Z}, Member{Y, Z}}})) }

// Union: for each x some u contains each member of each member of x.
func Union() Formula { return Forall(X, Exists{U, ForallIn(Y, X, ForallIn(Z, Y, Member{Z, U}))}) }

// PowerSet: for each x some p contains each subset of x.
func PowerSet() Formula {
	return Forall(X, Exists{P, Forall(Y, Implies(Subset(Y, X, W), Member{Y, P}))})
}

// Infinity: there is an inductive set.
func Infinity() Formula {
	return Exists{X, And{ExistsIn{Y, X, Empty(Y, W)}, ForallIn(Y, X, ExistsIn{Z, X, IsSuccessor(Z, Y, W)})}}
}

// Choice: each set of nonempty sets has a choice function.
func Choice() Formula {
	family := ForallIn(Y, X, Not{Empty(Y, W)})
	// each member r of f is a pair (y, z) with y in x and z in y
	pairs := ForallIn(R, U, ExistsIn{Y, X, ExistsIn{Z, Y, IsOrderedPair(R, Y, Z, P, Q, W)}})
	// each y in x has exactly one z in y with (y, z) in f
	value := func(z, r int) Formula { return ExistsIn{r, U, IsOrderedPair(r, Y, z, P, Q, W)} }
	total := ForallIn(Y, X, ExistsIn{Z, Y, And{value(Z, R), ForallIn(V, Y, Implies(value(V, S), Equal{V, Z}))}})
	return Forall(X, Implies(family, Exists{U, And{pairs, total}}))
}

// Separation reports whether each axiom of separation is true in the finite transitive set m. Each member of m can be
// defined in m, so this is the same as: each subset of a member of m is a member of m.
func Separation(m uint64) bool {
	// region separation
	for _, x := range hfset.Members(m) {
		for s := x; s != 0; s = (s - 1) & x { // the nonempty subsets s of x
			if !hfset.In(s, m) {
				return false
			}
		}
	}
	return true // the empty set is in m, since m is transitive
	// endregion
}

// Replacement reports whether each axiom of replacement is true in the finite nonempty transitive set m. Each function
// from a member of m into m can be defined in m, so each set of at most |a| members of m must be included in a member
// of m, for each member a of m.
func Replacement(m uint64) bool {
	k := 0
	for _, a := range hfset.Members(m) {
		k = max(k, hfset.Size(a))
	}
	for s := m; s != 0; s = (s - 1) & m { // the nonempty subsets s of m
		if hfset.Size(s) <= k && !covered(s, m) {
			return false
		}
	}
	return true
}

// covered reports whether s is a subset of a member of m.
func covered(s, m uint64) bool {
	for _, b := range hfset.Members(m) {
		if s&^b == 0 {
			return true
		}
	}
	return false
}

// AxiomNames lists the axioms in the order of Axioms.
var AxiomNames = []string{"extensionality", "foundation", "separation", "pairing", "union", "power set", "replacement",
	"infinity", "choice"}

// Holds reports whether the sentence f is true in m.
func Holds(m uint64, f Formula) bool {
	steps := 0
	return Eval(m, f, make([]uint64, NumVars), &steps)
}

// Axioms reports which axioms of ZFC are true in the nonempty finite transitive set m, in the order of AxiomNames.
func Axioms(m uint64) []bool {
	return []bool{Holds(m, Extensionality()), Holds(m, Foundation()), Separation(m), Holds(m, Pairing()),
		Holds(m, Union()), Holds(m, PowerSet()), Replacement(m), Holds(m, Infinity()), Holds(m, Choice())}
}

// TransitiveSubsets returns the codes of the transitive subsets of V_n, for n at most 4.
func TransitiveSubsets(n int) []uint64 {
	// region transitive
	var ts []uint64
	size := uint64(1) << len(hfset.StageCodes(n)) // V_n has the codes 0, 1, 2, ... as members
	for m := uint64(0); m < size; m++ {           // each subset of V_n
		if hfset.IsTransitive(m) {
			ts = append(ts, m)
		}
	}
	return ts
	// endregion
}

// PairsInside counts the pairs {a, b} of members of V_n, with a = b allowed, and those that are members of V_n.
func PairsInside(n int) (inside, all int) {
	v := hfset.Stage(n).Uint64()
	for _, a := range hfset.Members(v) {
		for _, b := range hfset.Members(v) {
			if a <= b {
				all++
				if hfset.In(hfset.Pair(a, b), v) {
					inside++
				}
			}
		}
	}
	return inside, all
}
