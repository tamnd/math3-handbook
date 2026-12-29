package operators

// region named

// Neg returns the negation of the sieve S on c: the arrows f into c with
// f*S empty.
func (C *Cat) Neg(c int, S Sieve) Sieve {
	var T Sieve
	for _, f := range C.Into(c) {
		if C.Pullback(S, f) == 0 {
			T |= 1 << uint(f)
		}
	}
	return T
}

// NotNot returns the operator "not not".
func (C *Cat) NotNot() Op {
	j := make(Op, C.Objects)
	for c := range j {
		j[c] = map[Sieve]Sieve{}
		for _, S := range C.Sieves(c) {
			j[c][S] = C.Neg(c, C.Neg(c, S))
		}
	}
	return j
}

// Part returns the sieve on c of the arrows whose domain lies in U. When U
// is a subterminal object, this is the truth value of U at the stage c.
func (C *Cat) Part(c int, U []bool) Sieve {
	var T Sieve
	for _, f := range C.Into(c) {
		if U[C.Dom[f]] {
			T |= 1 << uint(f)
		}
	}
	return T
}

// Implies returns the operator S -> (U => S) for a subterminal U: f is in
// (U => S) when fg is in S for each g with Dom[g] in U.
func (C *Cat) Implies(U []bool) Op {
	j := make(Op, C.Objects)
	for c := range j {
		j[c] = map[Sieve]Sieve{}
		for _, S := range C.Sieves(c) {
			var T Sieve
			for _, f := range C.Into(c) {
				ok := true
				for _, g := range C.Into(C.Dom[f]) {
					if U[C.Dom[g]] && !S.Has(C.Comp[f][g]) {
						ok = false
					}
				}
				if ok {
					T |= 1 << uint(f)
				}
			}
			j[c][S] = T
		}
	}
	return j
}

// Or returns the operator S -> (U or S) for a subterminal U.
func (C *Cat) Or(U []bool) Op {
	j := make(Op, C.Objects)
	for c := range j {
		j[c] = map[Sieve]Sieve{}
		for _, S := range C.Sieves(c) {
			j[c][S] = S | C.Part(c, U)
		}
	}
	return j
}

// endregion

// Subterminals returns the subterminal presheaves: the sets U of objects
// such that Dom[g] is in U whenever Cod[g] is in U.
func (C *Cat) Subterminals() [][]bool {
	var out [][]bool
	for mask := 0; mask < 1<<C.Objects; mask++ {
		U := make([]bool, C.Objects)
		for c := range U {
			U[c] = mask&(1<<c) != 0
		}
		ok := true
		for g := range C.Dom {
			if U[C.Cod[g]] && !U[C.Dom[g]] {
				ok = false
			}
		}
		if ok {
			out = append(out, U)
		}
	}
	return out
}
