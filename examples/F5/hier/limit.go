package hier

import "github.com/tamnd/math3-handbook/examples/F5/regm"

// GuessK is the guess at stage s for e ∈ K: 1 when P_e halts on e within s
// steps, and 0 otherwise. The guesses for one e change at most once, from 0
// to 1, so their limit is the characteristic function of K.
func GuessK(e, s int) int {
	if regm.Run(regm.ProgramOf(e), s, e).Halted {
		return 1
	}
	return 0
}

// Length is the length of agreement ℓ(p, s): the largest n ≤ s such that p
// halts within s steps on each input x < n.
func Length(p regm.Program, s int) int {
	n := 0
	for n < s && regm.Run(p, s, n).Halted {
		n++
	}
	return n
}

// CountDown is P_1298 = dec(1, 3), dec(0, 1). It is total and halts on x
// after 2x + 1 steps.
var CountDown = regm.MustParse("1 dec(1, 3)\n2 dec(0, 1)")

// Three is dec(1, 5), dec(1, 5), dec(1, 5), dec(0, 4). It halts on the
// inputs 0, 1 and 2 after 1, 2 and 3 steps, and loops on every other input.
var Three = regm.MustParse("1 dec(1, 5)\n2 dec(1, 5)\n3 dec(1, 5)\n4 dec(0, 4)")

// GuessTot is the guess at stage s for "p is total": 1 when s is an
// expansionary stage, ℓ(p, s) > ℓ(p, s−1), and 0 otherwise
// (alg:ahier-limit). The program is total exactly when the guess is 1 at
// infinitely many stages.
func GuessTot(p regm.Program, s int) int {
	// region guess
	if s > 0 && Length(p, s) > Length(p, s-1) {
		return 1
	}
	return 0
	// endregion guess
}

// Changes is the number of stages t with 0 < t ≤ s at which the guess g
// differs from its value at t − 1.
func Changes(g func(int) int, s int) int {
	c, prev := 0, g(0)
	for t := 1; t <= s; t++ {
		if v := g(t); v != prev {
			c++
			prev = v
		}
	}
	return c
}

// KStat sums up the guesses for K on the programs P_e with e < N up to
// stage S: how many reach the guess 1, how many of those change their guess
// (the others are 1 from stage 0 on), and the latest stage of a change, at
// the program P_At.
type KStat struct{ N, S, Halted, Changed, Latest, At int }

// KStats runs the guesses for K on the programs P_e with e < n up to stage s.
// GuessK(e, t) = 1 exactly for t ≥ the steps of the halting run, so the
// change is at that stage, and there is none when the run takes no step.
func KStats(n, s int) KStat {
	k := KStat{N: n, S: s}
	for e := 0; e < n; e++ {
		r := regm.Run(regm.ProgramOf(e), s, e)
		if !r.Halted {
			continue
		}
		k.Halted++
		if r.Steps > 0 {
			k.Changed++
		}
		if r.Steps > k.Latest {
			k.Latest, k.At = r.Steps, e
		}
	}
	return k
}
