// Package ce holds the computably enumerable sets of F5 Chapter 8.
// Enumerate and EnumerateK list W_e and K by the dovetailing of Chapter 6
// (alg:cenum-enumerate); Decide decides a set from a lister of it and a
// lister of its complement (alg:cenum-decide); quine.go is a Go program
// that prints its own text (alg:cenum-quine); and fixed.go computes the
// fixed point of the recursion theorem in a model where programs are Go
// values (alg:cenum-fixed-point).
package ce

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
	"github.com/tamnd/math3-handbook/examples/F5/univ"
)

// Enumerate lists the inputs on which p halts that dovetailing finds in
// the stages 0, 1, ..., stages, in the order in which it finds them.
func Enumerate(p regm.Program, stages int) []int {
	return xs(univ.Dovetail(p, stages))
}

// EnumerateK lists the members of K found in the stages 0, ..., stages.
func EnumerateK(stages int) []int {
	return xs(univ.DovetailK(stages))
}

func xs(found []univ.Found) []int {
	out := make([]int, len(found))
	for i, f := range found {
		out[i] = f.X
	}
	return out
}

// A Lister gives the members that a listing finds at the stage s.
type Lister func(s int) []int

// ListerOf lists the domain of p: at the stage s it gives each x <= s
// whose run halts after exactly s - x steps, so each member once, at the
// stage of prop:halt-dovetail.
func ListerOf(p regm.Program) Lister {
	return func(s int) []int {
		var out []int
		for x := 0; x <= s; x++ {
			if r := regm.Run(p, s-x, x); r.Halted && r.Steps == s-x {
				out = append(out, x)
			}
		}
		return out
	}
}

// Decide runs a lister of a set and a lister of its complement in turns
// and waits for x to appear in one of them (alg:cenum-decide). It returns
// the answer and the stage, or ok = false if x has not appeared by the
// stage maxStage.
func Decide(in, out Lister, x, maxStage int) (member bool, stage int, ok bool) {
	// region decide
	for s := 0; s <= maxStage; s++ {
		if slices.Contains(in(s), x) {
			return true, s, true
		}
		if slices.Contains(out(s), x) {
			return false, s, true
		}
	}
	return false, maxStage, false
	// endregion decide
}

// HaltsIfOdd halts exactly on the odd numbers: the mirror of
// regm.HaltsIfEven.
var HaltsIfOdd = regm.MustParse(`
1 dec(1, 5)
2 dec(1, 4)
3 dec(2, 1)
4 halt
5 dec(2, 5)
`)
