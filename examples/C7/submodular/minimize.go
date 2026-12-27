package submodular

import "slices"

// Answer is a set with its value, and the point x = Sum / Weight of the base polytope that proves it.
type Answer struct {
	Set    []bool
	Value  int
	Sum    []int // a sum of Weight corners
	Weight int
	Rounds int
}

// region minimize

// Minimize finds a set with the smallest value of a submodular f with f(empty) = 0. It stops when the certificate is
// complete, or after the given number of rounds.
func Minimize(f Function, limit int) (a Answer, proved bool) {
	order := Falling(make([]int, f.N))
	a = Answer{Set: make([]bool, f.N), Sum: make([]int, f.N)}
	for a.Rounds < limit {
		a.Rounds++
		a.Weight += a.Rounds
		in, before := make([]bool, f.N), 0
		for _, e := range order {
			in[e] = true
			after := f.Value(in)
			if after < a.Value {
				a.Value, a.Set = after, slices.Clone(in)
			}
			a.Sum[e] += a.Rounds * (after - before)
			before = after
		}
		if a.Value*a.Weight-Negative(a.Sum) < a.Weight {
			return a, true
		}
		slices.SortStableFunc(order, func(d, e int) int { return a.Sum[d] - a.Sum[e] })
	}
	return a, false
}

// endregion minimize

// Negative is the sum of the negative entries of x.
func Negative(x []int) (total int) {
	for _, xe := range x {
		total += min(xe, 0)
	}
	return total
}
