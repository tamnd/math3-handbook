package hierarchy

// region sigma2
// Sigma2 decides the formula "there is a value of the variables 0, ..., a-1 such that for all
// values of the variables a, ..., a+b-1 the formula f is true", where f is in disjunctive normal
// form. The bit i of x and of y is the value of the variable i and of a+i.
func Sigma2(a, b int, f DNF) bool {
	for x := uint64(0); x < 1<<a; x++ {
		all := true
		for y := uint64(0); y < 1<<b && all; y++ {
			all = f.Eval(x | y<<a)
		}
		if all {
			return true
		}
	}
	return false
}

// endregion sigma2

// Quantified evaluates the formula with the quantifiers q[0], q[1], ... on the variables 0, 1, ...
// in this order, where q[i] is true for "there is" and false for "for all". It is the slow
// recursive method, used by the tests.
func Quantified(q []bool, f DNF) bool {
	var eval func(i int, a uint64) bool
	eval = func(i int, a uint64) bool {
		if i == len(q) {
			return f.Eval(a)
		}
		v0, v1 := eval(i+1, a), eval(i+1, a|1<<i)
		if q[i] {
			return v0 || v1
		}
		return v0 && v1
	}
	return eval(0, 0)
}
