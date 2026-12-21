// Package time counts the steps of the machines of F5, Chapter 14. It gives the
// step counts of Turing machines on growing inputs (alg:pnp-steps), register
// programs with arithmetic and their unit and logarithmic costs
// (prop:pnp-unit-cost), and the formula of a bounded run of a one-way machine
// (alg:pnp-tableau), solved by the DPLL program of F2.
package time

import "github.com/tamnd/math3-handbook/examples/F5/tm"

// Words lists the words of length n over {0, 1}, in the order of the binary
// numbers.
func Words(n int) []string {
	out := make([]string, 0, 1<<n)
	for v := 0; v < 1<<n; v++ {
		b := make([]byte, n)
		for i := range b {
			b[i] = '0' + byte(v>>(n-1-i)&1)
		}
		out = append(out, string(b))
	}
	return out
}

// Worst is the time complexity t_M(n) of def:pnp-time on the words over
// {0, 1}: the largest number of steps of m on a word of length n. It reports
// false when some run has not halted within limit steps.
func Worst(m *tm.Machine, n, limit int) (int, bool) {
	// region worst
	worst := 0
	for _, w := range Words(n) {
		r := m.Run(w, limit)
		if !r.Halted {
			return 0, false
		}
		worst = max(worst, r.Steps)
	}
	return worst, true
	// endregion worst
}

// StepRow holds the step counts of alg:pnp-steps on the palindrome 0^N: Pal
// with one tape, Pal2 with two tapes, and the one-tape simulation of Pal2 by
// alg:turm-multitape.
type StepRow struct{ N, One, Two, Sim int }

// StepTable runs the three machines on 0^n for each n of ns.
func StepTable(ns []int) []StepRow {
	pal, pal2 := tm.Pal(), tm.PalTwoTapes()
	var rows []StepRow
	for _, n := range ns {
		w := make([]byte, n)
		for i := range w {
			w[i] = '0'
		}
		one := pal.Run(string(w), 1<<30).Steps
		_, two, _ := pal2.Run(string(w), 1<<30)
		_, _, sim, _ := tm.SimulateOneTape(pal2, string(w), 1<<30)
		rows = append(rows, StepRow{n, one, two, sim})
	}
	return rows
}
