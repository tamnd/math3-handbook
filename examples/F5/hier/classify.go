// Package hier is the arithmetical hierarchy of F5 Chapter 10. Classify reads
// the level of a prenex formula of arithmetic from its blocks of unbounded
// quantifiers (alg:ahier-classify) and Contract merges each block into one
// quantifier by the pairing function; the file oracle.go has the register
// machine with an oracle (alg:ahier-oracle), and limit.go has the guesses of
// the limit lemma (alg:ahier-limit).
package hier

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F2/arith"
	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

// Level is a level of the hierarchy: Σ_N when Sigma holds and Π_N when it
// does not. Level 0 is printed Δ0.
type Level struct {
	Sigma bool
	N     int
}

func (l Level) String() string {
	switch {
	case l.N == 0:
		return "Δ0"
	case l.Sigma:
		return fmt.Sprintf("Σ%d", l.N)
	}
	return fmt.Sprintf("Π%d", l.N)
}

// Prefix splits a prenex formula into its unbounded quantifiers and its Δ₀
// matrix. It returns an error when the formula is not of that shape.
func Prefix(f *fol.Formula) ([]*fol.Formula, *fol.Formula, error) {
	var qs []*fol.Formula
	for !arith.IsDeltaZero(f) {
		if !f.Kind.IsQuantifier() {
			return nil, nil, fmt.Errorf("hier: %v is not a block of quantifiers in front of a Δ₀ formula", f)
		}
		qs = append(qs, f)
		f = f.A
	}
	return qs, f, nil
}

// Classify is the level of a prenex formula (alg:ahier-classify): the number
// of blocks of like unbounded quantifiers, Σ when the first block is ∃.
func Classify(f *fol.Formula) (Level, error) {
	// region classify
	qs, _, err := Prefix(f)
	if err != nil || len(qs) == 0 {
		return Level{}, err
	}
	l := Level{Sigma: qs[0].Kind == fol.Ex, N: 1}
	for i := 1; i < len(qs); i++ {
		if qs[i].Kind != qs[i-1].Kind {
			l.N++ // a new block starts here
		}
	}
	return l, nil
	// endregion classify
}

// PairAtom is the Δ₀ formula z + z = (x + y)·S(x + y) + (y + y), which holds
// exactly when z = π(x, y) (alg:rgm-pair).
func PairAtom(z, x, y string) *fol.Formula {
	s := fol.F("+", fol.V(x), fol.V(y))
	return fol.Equals(fol.F("+", fol.V(z), fol.V(z)),
		fol.F("+", fol.F("·", s, fol.F("S", s)), fol.F("+", fol.V(y), fol.V(y))))
}

// Contract merges two like quantifiers Qx Qy at the front of f into one,
// with the bounded pairing formula: ∃x∃y θ becomes
// ∃z ∃x<S(z) ∃y<S(z) (PairAtom ∧ θ), and ∀x∀y θ becomes
// ∀z ∀x<S(z) ∀y<S(z) (PairAtom → θ). The name z must be new.
func Contract(f *fol.Formula, z string) (*fol.Formula, error) {
	if !f.Kind.IsQuantifier() || f.A.Kind != f.Kind {
		return nil, fmt.Errorf("hier: %v does not start with two like quantifiers", f)
	}
	x, y, theta := f.Var, f.A.Var, f.A.A
	lt := func(v string) *fol.Formula { return fol.R("<", fol.V(v), fol.F("S", fol.V(z))) }
	if f.Kind == fol.Ex {
		inner := fol.Exists(y, fol.Conj(lt(y), fol.Conj(PairAtom(z, x, y), theta)))
		return fol.Exists(z, fol.Exists(x, fol.Conj(lt(x), inner))), nil
	}
	inner := fol.Forall(y, fol.Impl(lt(y), fol.Impl(PairAtom(z, x, y), theta)))
	return fol.Forall(z, fol.Forall(x, fol.Impl(lt(x), inner))), nil
}
