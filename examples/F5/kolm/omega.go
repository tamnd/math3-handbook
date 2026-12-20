package kolm

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// RunH is the prefix-free machine H of the text. On the program
// Code(Str(e)) it runs the register program P_e on the empty input (all
// registers 0) and prints Str of its output, R0. It has no output on a program
// that is not a code, or on which P_e runs past limit steps. Run for all
// steps, H has as domain the codes of the e for which P_e halts, a
// prefix-free set.
func RunH(p string, limit int) (string, bool) {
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

// Weight is the length 2|Str(e)| + 1 of the program of H for P_e: the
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

// OmegaStages returns Ω_{H,s} for s = 0, 1, ..., stages (alg:kolm-omega):
// the sum of 2^−Weight(e) over the e < s whose program P_e halts within s
// steps on the empty input. The sums are exact.
func OmegaStages(stages int) []*big.Rat {
	// region omega
	enter := make([]int, stages) // the stage at which e enters, or -1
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
				sum.Add(sum, Measure(Weight(e)))
			}
		}
		out[s] = new(big.Rat).Set(sum)
	}
	// endregion omega
	return out
}

// Measure is 2^−w, the measure of a program of length w.
func Measure(w int) *big.Rat {
	return new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Lsh(big.NewInt(1), uint(w)))
}

// Pending is the number of e < s for which P_e has not halted within s
// steps on the empty input: the programs still missing from Ω_{H,s}.
func Pending(s int) int {
	n := 0
	for e := 0; e < s; e++ {
		if HaltTime(e, s) < 0 {
			n++
		}
	}
	return n
}
