package bruteforce

// Value returns the smallest cost of a feasible set for the costs c, and false if there is no feasible set. A routine
// of this type is all that SelfReduce needs to know about the family.
type Value func(c []int) (int, bool)

// ValueOf returns the routine for the optimal value that runs through the family.
func ValueOf(family Family) Value {
	return func(c []int) (int, bool) {
		_, v, ok := Best(family, c)
		return v, ok
	}
}

// SelfReduce returns an optimal solution with len(c)+1 calls of the routine value. The list answers has the value of
// each call, the first one for the costs c. The third result is false if there is no feasible set.
func SelfReduce(c []int, value Value) (solution, answers []int, ok bool) {
	c = append([]int(nil), c...)
	// region self-reduction
	opt, ok := value(c)
	if !ok {
		return nil, nil, false // the family is empty
	}
	answers = append(answers, opt)
	for e := range c {
		c[e]++ // raise the cost of e
		v, _ := value(c)
		answers = append(answers, v)
		if v != opt { // each optimal solution that is left contains e
			c[e]--
			solution = append(solution, e)
		}
	}
	// endregion self-reduction
	return solution, answers, true
}
