package priority

import (
	"maps"
	"slices"

	"github.com/tamnd/math3-handbook/examples/F5/hier"
	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// The four oracle programs that the text uses in place of φ_0, φ_1, φ_2
// and φ_3 in the runs of Sections 11.5 and 11.6. Register 2 stays 0, so
// dec(2, k) is a jump to k.
var (
	// Wait asks about x, x + 1, x + 2, ... until the oracle says yes, and
	// then halts with output 0. It runs forever when the oracle has no
	// element ≥ x.
	Wait = hier.MustParse("1 ask(1, 3)\n2 dec(2, 5)\n3 inc(1)\n4 dec(2, 1)")
	// Zero is the empty program: it halts at once with output 0.
	Zero = regm.Program{}
	// NextIn is the program of Chapter 10: it outputs the least y ≥ x in
	// the oracle.
	NextIn = hier.NextIn
	// Loop runs forever.
	Loop = hier.MustParse("1 dec(2, 1)")
)

// Opponents is the list Wait, Zero, NextIn, Loop, and Names their names.
var (
	Opponents = []regm.Program{Wait, Zero, NextIn, Loop}
	Names     = []string{"Wait", "Zero", "NextIn", "Loop"}
)

// First returns the oracle programs with the numbers 0, ..., n − 1.
func First(n int) []regm.Program {
	ps := make([]regm.Program, n)
	for e := range ps {
		ps[e] = hier.ProgramOf(e)
	}
	return ps
}

// Use is the use of a run: one more than the largest number asked, and 0
// when the run asks nothing.
func Use(r hier.Result) int {
	u := 0
	for _, q := range r.Queries {
		u = max(u, q.X+1)
	}
	return u
}

// Extend searches for a halting run of p on x whose answers agree with the
// string known: known[i] is 1 when i is in the oracle, for i < len(known).
// A question about a number beyond the string is tried with the answer 0
// first and then 1. The search takes runs of at most 0, 1, ..., limit steps
// in turn, so it finds a shortest halting run. It returns the output and the
// string known extended up to the largest number asked, with 0 for the
// numbers in between that the run does not ask.
func Extend(p regm.Program, known []int, x, limit int) (out int, ext []int, ok bool) {
	for t := 0; t <= limit; t++ {
		ans := map[int]int{}
		for i, b := range known {
			ans[i] = b
		}
		out, ans, ok := search(p, regm.Start(p, x), 0, t, ans)
		if !ok {
			continue
		}
		ext = slices.Clone(known)
		for i := len(known); i <= slices.Max(append(keys(ans), -1)); i++ {
			ext = append(ext, ans[i]) // 0 when i is not asked
		}
		return out, ext, true
	}
	return 0, nil, false
}

// search runs p from c, at step t, up to step limit, and branches on each
// question that ans does not answer.
func search(p regm.Program, c regm.Config, t, limit int, ans map[int]int) (int, map[int]int, bool) {
	for ; !p.Halted(c); t++ {
		if t == limit {
			return 0, nil, false
		}
		ins := p[c.L-1]
		if ins.Op != hier.Ask {
			p.Step(&c)
			continue
		}
		y := c.Reg(ins.R)
		if b, known := ans[y]; known {
			c.L = jump(c.L, ins, b)
			continue
		}
		for _, b := range []int{0, 1} {
			a := maps.Clone(ans)
			a[y] = b
			d := regm.Config{L: jump(c.L, ins, b), R: slices.Clone(c.R)}
			if out, a, ok := search(p, d, t+1, limit, a); ok {
				return out, a, true
			}
		}
		return 0, nil, false
	}
	return c.Reg(0), ans, true
}

// jump is the next instruction after ask(r, k) at l with the answer b.
func jump(l int, ins regm.Instr, b int) int {
	if b == 1 {
		return l + 1
	}
	return ins.K
}

func keys(m map[int]int) []int {
	var ks []int
	for k := range m {
		ks = append(ks, k)
	}
	return ks
}

// KPStep is one step of the Kleene-Post construction: requirement Req
// fixes the bit at X of its own string. Found tells whether Extend found a
// halting run, with output Out; Len is the length of the other string after
// the step.
type KPStep struct {
	Req, X  int
	Found   bool
	Out     int
	Len     int
	Strings [2][]int // σ and τ after the step
}

// KleenePost runs the finite-extension construction (alg:tdeg-kleene-post)
// against the oracle programs opp, which stand for φ_0, φ_1, .... Step 2e
// works for R_2e, χ_A ≠ φ_e^B, on the strings σ of A and τ of B; step
// 2e + 1 works for R_2e+1 with the roles swapped. The bounded search of
// Extend stands for the question to ∅′.
func KleenePost(opp []regm.Program, limit int) [2][]int {
	s, _ := KleenePostSteps(opp, limit)
	return s
}

// KleenePostSteps is KleenePost with the steps.
func KleenePostSteps(opp []regm.Program, limit int) ([2][]int, []KPStep) {
	var str [2][]int // str[0] = σ, str[1] = τ
	var steps []KPStep
	for i := 0; i < 2*len(opp); i++ {
		own, other := i%2, 1-i%2
		x := len(str[own])
		// region extend
		out, ext, ok := Extend(opp[i/2], str[other], x, limit)
		bit := 0 // no run halts: φ(x) is undefined on every extension
		if ok {
			str[other] = ext // keep the run of φ(x) on every later extension
			if out == 0 {
				bit = 1 // so that χ(x) = 1 ≠ 0 = φ(x)
			}
		}
		str[own] = append(str[own], bit)
		// endregion extend
		steps = append(steps, KPStep{Req: i, X: x, Found: ok, Out: out, Len: len(str[other]),
			Strings: [2][]int{slices.Clone(str[0]), slices.Clone(str[1])}})
	}
	return str, steps
}

// Event is one action in a run of the Friedberg-Muchnik construction: at
// Stage the requirement Req puts its witness X into A (Req even) or B (Req
// odd) and sets the restraint Use. Injured lists the requirements of lower
// priority that had acted and lose their witness.
type Event struct {
	Stage, Req, X, Use int
	Injured            []int
}

// FMRun is the record of a run: the sets A and B in increasing order, the
// actions, every witness of each requirement in the order chosen, and the
// number of actions and of injuries of each requirement.
type FMRun struct {
	A, B           []int
	Events         []Event
	Witnesses      [][]int // all witnesses of R_i in the order chosen
	Acts, Injuries []int
	Acted          []bool // R_i has acted since its last initialization
}

// FriedbergMuchnik runs the finite-injury construction
// (alg:tdeg-friedberg-muchnik) for stages stages against the oracle
// programs opp, which stand for φ_0, φ_1, .... Requirement R_2e asks
// χ_A ≠ φ_e^B and R_2e+1 asks χ_B ≠ φ_e^A. At stage s the requirements R_i
// with i < s take part; the first one that requires attention acts, and
// every requirement of lower priority is initialized.
func FriedbergMuchnik(opp []regm.Program, stages int) FMRun {
	n := 2 * len(opp)
	sets := [2]map[int]bool{{}, {}} // sets[0] = A, sets[1] = B
	wit := make([]int, n)           // 0 for no witness
	run := FMRun{Witnesses: make([][]int, n), Acts: make([]int, n), Injuries: make([]int, n),
		Acted: make([]bool, n)}
	fresh := 0 // the largest number used so far
	for s := 1; s <= stages; s++ {
		for i := 0; i < min(s, n); i++ {
			if wit[i] == 0 {
				fresh++
				wit[i] = fresh
				run.Witnesses[i] = append(run.Witnesses[i], fresh)
			}
		}
		for i := 0; i < min(s, n); i++ {
			if run.Acted[i] {
				continue
			}
			// region act
			own, oracle := sets[i%2], sets[1-i%2]
			r := hier.Run(opp[i/2], func(y int) bool { return oracle[y] }, s, wit[i])
			if !r.Halted || r.Out != 0 {
				continue // R_i does not require attention
			}
			own[wit[i]] = true // now χ(x) = 1 ≠ 0 = φ(x) for x = wit[i]
			ev := Event{Stage: s, Req: i, X: wit[i], Use: Use(r)}
			fresh = max(fresh, ev.Use) // later witnesses lie above the use
			// initialize the lower requirements
			for j := i + 1; j < n; j++ {
				if run.Acted[j] {
					ev.Injured = append(ev.Injured, j) // R_j is injured
				}
				wit[j], run.Acted[j] = 0, false
			}
			// endregion act
			run.Acted[i], run.Acts[i] = true, run.Acts[i]+1
			for _, j := range ev.Injured {
				run.Injuries[j]++
			}
			run.Events = append(run.Events, ev)
			break
		}
	}
	for k, set := range sets {
		var xs []int
		for x := range set {
			xs = append(xs, x)
		}
		slices.Sort(xs)
		if k == 0 {
			run.A = xs
		} else {
			run.B = xs
		}
	}
	return run
}
