package operators

// Op is a map j: Omega -> Omega given stage by stage: Op[c][S] is j_c(S)
// for each sieve S on c.
type Op []map[Sieve]Sieve

// region rules

// IsOperator tests the three rules of a Lawvere-Tierney topology at each
// stage, j(true) = true, j(j(S)) = j(S) and j(S and R) = j(S) and j(R),
// and the naturality of j: j(f*S) = f*(j(S)) for each arrow f.
func (C *Cat) IsOperator(j Op) bool {
	for c := 0; c < C.Objects; c++ {
		if !localRules(C.Sieves(c), C.Max(c), j[c]) {
			return false
		}
		for _, f := range C.Into(c) {
			for _, S := range C.Sieves(c) {
				if j[C.Dom[f]][C.Pullback(S, f)] != C.Pullback(j[c][S], f) {
					return false
				}
			}
		}
	}
	return true
}

// endregion

// region local

func localRules(sv []Sieve, top Sieve, m map[Sieve]Sieve) bool {
	if m[top] != top {
		return false
	}
	for _, S := range sv {
		if m[m[S]] != m[S] {
			return false
		}
		for _, R := range sv {
			if m[S&R] != m[S]&m[R] {
				return false
			}
		}
	}
	return true
}

// endregion

// region search

// Operators returns all operators on the truth values of presheaves on C.
// It lists at each object the maps on the sieves that satisfy the three
// rules there, and then keeps the choices that are natural.
func (C *Cat) Operators() []Op {
	local := make([][]map[Sieve]Sieve, C.Objects)
	for c := range local {
		local[c] = localMaps(C.Sieves(c), C.Max(c))
	}
	var out []Op
	j := make(Op, C.Objects)
	var walk func(c int)
	walk = func(c int) {
		if c == C.Objects {
			if C.IsOperator(j) {
				out = append(out, append(Op(nil), j...))
			}
			return
		}
		for _, m := range local[c] {
			j[c] = m
			if C.naturalSoFar(j, c) {
				walk(c + 1)
			}
		}
	}
	walk(0)
	return out
}

// naturalSoFar tests naturality for the arrows between objects 0, ..., c.
func (C *Cat) naturalSoFar(j Op, c int) bool {
	for f := range C.Dom {
		a, b := C.Dom[f], C.Cod[f]
		if a > c || b > c {
			continue
		}
		for _, S := range C.Sieves(b) {
			if j[a][C.Pullback(S, f)] != C.Pullback(j[b][S], f) {
				return false
			}
		}
	}
	return true
}

// localMaps returns the maps m on sv with m(top) = top, m(m(S)) = m(S) and
// m(S and R) = m(S) and m(R).
func localMaps(sv []Sieve, top Sieve) []map[Sieve]Sieve {
	k := len(sv)
	total := 1
	for i := 0; i < k; i++ {
		total *= k
		if total > 10_000_000 {
			panic("operators: too many sieves on one object")
		}
	}
	var out []map[Sieve]Sieve
	idx := make([]int, k)
	for n := 0; n < total; n++ {
		r := n
		for i := range idx {
			idx[i] = r % k
			r /= k
		}
		m := make(map[Sieve]Sieve, k)
		for i, S := range sv {
			m[S] = sv[idx[i]]
		}
		if localRules(sv, top, m) {
			out = append(out, m)
		}
	}
	return out
}

// endregion

// region translate

// FromTopology returns the operator of a Grothendieck topology J: j_c(S) is
// the set of arrows f into c with f*S covering.
func (C *Cat) FromTopology(J Topology) Op {
	j := make(Op, C.Objects)
	for c := range j {
		j[c] = map[Sieve]Sieve{}
		for _, S := range C.Sieves(c) {
			var T Sieve
			for _, f := range C.Into(c) {
				if J[C.Dom[f]][C.Pullback(S, f)] {
					T |= 1 << uint(f)
				}
			}
			j[c][S] = T
		}
	}
	return j
}

// Covering returns the topology of an operator: S covers c when
// j_c(S) is the maximal sieve.
func (C *Cat) Covering(j Op) Topology {
	J := make(Topology, C.Objects)
	for c := range J {
		J[c] = map[Sieve]bool{}
		for S, T := range j[c] {
			if T == C.Max(c) {
				J[c][S] = true
			}
		}
	}
	return J
}

// endregion

// Equal reports whether j and k agree at each stage.
func Equal(j, k Op) bool {
	for c := range j {
		for S, T := range j[c] {
			if k[c][S] != T {
				return false
			}
		}
	}
	return true
}

// Leq reports whether j(S) is contained in k(S) for each sieve S.
func Leq(j, k Op) bool {
	for c := range j {
		for S, T := range j[c] {
			if T&^k[c][S] != 0 {
				return false
			}
		}
	}
	return true
}

// Meet returns the operator S -> j(S) and k(S).
func Meet(j, k Op) Op {
	m := make(Op, len(j))
	for c := range j {
		m[c] = map[Sieve]Sieve{}
		for S, T := range j[c] {
			m[c][S] = T & k[c][S]
		}
	}
	return m
}

// Index returns the position of j in the list all, or -1.
func Index(all []Op, j Op) int {
	for i, k := range all {
		if Equal(j, k) {
			return i
		}
	}
	return -1
}
