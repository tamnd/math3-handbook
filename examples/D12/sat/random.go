package sat

import "math/rand"

// Random3CNF returns m clauses over n >= 3 variables, each with three literals on
// different variables, chosen uniformly at random.
func Random3CNF(r *rand.Rand, n, m int) CNF {
	f := CNF{N: n}
	for range m {
		p := r.Perm(n)[:3]
		f.Clauses = append(f.Clauses, []int{2*p[0] + r.Intn(2), 2*p[1] + r.Intn(2), 2*p[2] + r.Intn(2)})
	}
	return f
}

// SatisfiableFraction returns the fraction of trials random formulas with n
// variables and about ratio*n clauses that are satisfiable.
func SatisfiableFraction(r *rand.Rand, n int, ratio float64, trials int) float64 {
	// region random-3sat
	m := int(ratio*float64(n) + 0.5)
	yes := 0
	for range trials {
		if _, ok := DPLL(Random3CNF(r, n, m)); ok {
			yes++
		}
	}
	return float64(yes) / float64(trials)
	// endregion random-3sat
}
