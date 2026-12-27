package interactive

import "math/rand/v2"

// Quantifiers and linearizations as operators on polynomials.
const (
	ForAll = 'A'
	Exists = 'E'
	Linear = 'L'
)

// region shen

// Step is one operator: Op is ForAll, Exists or Linear, and Var is its variable. Deg bounds the degree
// in Var of the polynomial to which the operator is applied.
type Step struct {
	Op       rune
	Var, Deg int
}

// join gives the value of the operator from the values a and b at 0 and 1. The point x of the variable
// matters only for Linear.
func (s Step) join(p Field, a, b, x int64) int64 {
	switch s.Op {
	case ForAll:
		return p.Norm(a * b)
	case Exists:
		return p.Norm(a + b - p.Norm(a*b))
	}
	return p.Norm(p.Norm((1-x)*a) + p.Norm(x*b))
}

// Shen checks the claim that all steps applied to g give the value 1. The prover gets the number of the
// step, the point and the claim, and returns values at 0, 1, ..., Deg.
func Shen(p Field, steps []Step, g Poly, prove func(j int, r []int64, c int64) []int64, rng *rand.Rand) bool {
	r, c := make([]int64, len(g.Deg)), int64(1)
	for j, step := range steps {
		s := prove(j, r, c)
		if len(s) != step.Deg+1 || step.join(p, s[0], s[1], r[step.Var]) != c {
			return false
		}
		r[step.Var] = rng.Int64N(int64(p))
		c = p.At(s, r[step.Var])
	}
	return g.At(r) == c
}

// endregion shen

// Steps is the row of operators for the quantifiers q[0], q[1], ... in front of g, from the outside to
// the inside: after each quantifier one linearization for each variable up to its own. All linearizations
// but the last row meet a polynomial of degree at most 2.
func Steps(q string, g Poly) []Step {
	var out []Step
	for k, op := range q {
		out = append(out, Step{op, k, 1})
		for i := range k + 1 {
			d := 2
			if k == len(q)-1 {
				d = max(1, g.Deg[i])
			}
			out = append(out, Step{Linear, i, d})
		}
	}
	return out
}

// Value is the value at r of the polynomial that the steps from number j on give from g.
func Value(p Field, steps []Step, g Poly, j int, r []int64) int64 {
	if j == len(steps) {
		return g.At(r)
	}
	s, x := steps[j], append([]int64(nil), r...)
	x[s.Var] = 0
	a := Value(p, steps, g, j+1, x)
	x[s.Var] = 1
	return s.join(p, a, Value(p, steps, g, j+1, x), r[s.Var])
}

// HonestShen is the prover that sends the true polynomials.
func HonestShen(p Field, steps []Step, g Poly) func(int, []int64, int64) []int64 {
	return func(j int, r []int64, _ int64) []int64 {
		x := append([]int64(nil), r...)
		s := make([]int64, steps[j].Deg+1)
		for v := range s {
			x[steps[j].Var] = int64(v)
			s[v] = Value(p, steps, g, j+1, x)
		}
		return s
	}
}

// LiarShen sends the true polynomial of the step with one more term, such that the check of the step
// holds. If no constant term helps, it sends the true polynomial.
func LiarShen(p Field, steps []Step, g Poly) func(int, []int64, int64) []int64 {
	honest := HonestShen(p, steps, g)
	return func(j int, r []int64, c int64) []int64 {
		s := honest(j, r, c)
		for e := range int64(p) { // the first correction a + e, b + e that passes
			if steps[j].join(p, s[0]+e, s[1]+e, r[steps[j].Var]) == c {
				for i := range s {
					s[i] = p.Norm(s[i] + e)
				}
				return s
			}
		}
		return s
	}
}
