package arith

import (
	"github.com/tamnd/math3-handbook/examples/F2/arith"
	"github.com/tamnd/math3-handbook/examples/F2/fol"
	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// Search looks for a witness of the Σ₁ sentence ∃x1 ... ∃xn φ, with φ Δ₀. It
// tries z = 0, 1, 2, ... below limit, reads z as the tuple (x1, ..., xn) by
// unpairing n − 1 times, and decides φ with the Δ₀ check of F2. It returns the
// tuple and z, or false when no z below limit works. A true sentence has a
// witness, so the search halts on it (thm:ginc-sigma-one-complete).
func Search(f *fol.Formula, limit int) ([]uint64, int, bool) {
	xs, body := Matrix(f)
	for z := 0; z < limit; z++ {
		tuple := make([]uint64, len(xs))
		rest := z
		for i := range xs {
			if i == len(xs)-1 {
				tuple[i] = uint64(rest)
			} else {
				a, b := regm.Unpair(rest)
				tuple[i], rest = uint64(a), b
			}
		}
		s := map[string]uint64{}
		for i, x := range xs {
			s[x] = tuple[i]
		}
		if ok, err := arith.Sat(body, s); err == nil && ok {
			return tuple, z, true
		}
	}
	return nil, 0, false
}

// Race runs a search for a proof against a search for a refutation, stage by
// stage (alg:ginc-rosser). At stage s it asks proof(s) and then refute(s),
// each true when a proof or a refutation with the code s has been checked.
// It returns 1 when a proof comes first, 0 when a refutation comes first, and
// −1 when neither comes before limit, with the stage.
func Race(proof, refute func(s int) bool, limit int) (int, int) {
	// region race
	for s := 0; s < limit; s++ {
		if proof(s) {
			return 1, s
		}
		if refute(s) {
			return 0, s
		}
	}
	return -1, limit
	// endregion race
}

// Toy is a theory with the sentences σe, read "φe(e) = 0", and their
// negations. A proof of σe with the code s is a run of Pe on e that halts
// within s steps with output 0; a refutation is one that halts within s steps
// with another output. So the proofs can be checked, the theorems form a c.e.
// set, and Toy is consistent.
func Toy(e int) (proof, refute func(s int) bool) {
	run := func(s int) (int, bool) {
		r := regm.Run(regm.ProgramOf(e), s, e)
		return r.Out, r.Halted
	}
	proof = func(s int) bool { out, ok := run(s); return ok && out == 0 }
	refute = func(s int) bool { out, ok := run(s); return ok && out != 0 }
	return proof, refute
}
