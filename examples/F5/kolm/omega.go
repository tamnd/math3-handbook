package kolm

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// RunV is the prefix-free machine V of the text. On the program
// Code(Str(e)) it runs the register program P_e on the empty input (all
// registers 0) and prints Str of its output, R0. It has no output on a program
// that is not a code, or on which P_e runs past limit steps. Run for all
// steps, V has as domain the codes of the e for which P_e halts, a
// prefix-free set.
func RunV(p string, limit int) (string, bool) {
	s, rest, ok := DecodeCode(p)
	if !ok || rest != "" {
		return "", false
	}
	r := regm.Run(regm.ProgramOf(Num(s)), limit)
	if !r.Halted {
		return "", false
	}
	return Str(r.Out), true
}

// Weight is the length 2|Str(e)| + 1 of the program of V for P_e: the
// program has the weight 2^−Weight(e).
func Weight(e int) int { return 2*len(Str(e)) + 1 }

// HaltTime is the number of steps after which P_e halts on the empty
// input, or −1 when it runs for more than limit steps.
func HaltTime(e, limit int) int {
	r := regm.Run(regm.ProgramOf(e), limit)
	if !r.Halted {
		return -1
	}
	return r.Steps
}

// OmegaStages returns Ω_{V,s} for s = 0, 1, ..., stages (alg:kolm-omega):
// the sum of 2^−Weight(e) over the e < s whose program P_e halts within s
// steps on the empty input. The sums are exact.
func OmegaStages(stages int) []*big.Rat {
	// region omega
	enter := make([]int, stages)
	for e := range enter {
		enter[e] = -1
		if t := HaltTime(e, stages); t >= 0 {
			enter[e] = max(e+1, t)
		}
	}
	out := make([]*big.Rat, stages+1)
	sum := new(big.Rat)
	for s := 0; s <= stages; s++ {
		for e, t := range enter {
			if t == s {
				sum.Add(sum, new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Lsh(big.NewInt(1), uint(Weight(e)))))
			}
		}
		out[s] = new(big.Rat).Set(sum)
	}
	return out
	// endregion omega
}
