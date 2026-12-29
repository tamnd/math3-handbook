package finitetopos

// Sieves returns the sieves on c. A sieve is a set of arrows into c, closed
// under composition on the right, and here it is a bit mask over the arrows.
func (C *Cat) Sieves(c int) []uint64 {
	into := C.Into(c)
	var out []uint64
	for m := 0; m < 1<<len(into); m++ {
		var S uint64
		for i, f := range into {
			if m>>i&1 == 1 {
				S |= 1 << f
			}
		}
		if C.isSieve(S) {
			out = append(out, S)
		}
	}
	return out
}

func (C *Cat) isSieve(S uint64) bool {
	for f := range C.Dom {
		if S>>f&1 == 0 {
			continue
		}
		for g := range C.Dom {
			if fg := C.Comp[f][g]; fg != None && S>>fg&1 == 0 {
				return false
			}
		}
	}
	return true
}

// region implies
// Implies returns the sieve S ⇒ T on c. It holds the arrows f into c such
// that, for each arrow g with fg defined, fg in S gives fg in T.
func (C *Cat) Implies(c int, S, T uint64) uint64 {
	var out uint64
	for _, f := range C.Into(c) {
		ok := true
		for g := range C.Dom {
			fg := C.Comp[f][g]
			if fg != None && S>>fg&1 == 1 && T>>fg&1 == 0 {
				ok = false
			}
		}
		if ok {
			out |= 1 << f
		}
	}
	return out
}

// endregion implies

// Meet and Join are the intersection and the union of two sieves.
func Meet(S, T uint64) uint64 { return S & T }

// Join is the union of two sieves.
func Join(S, T uint64) uint64 { return S | T }

// Leq reports whether the sieve S is contained in T.
func Leq(S, T uint64) bool { return S&^T == 0 }
