package operators

// Presheaf is a presheaf of finite sets on a finite category: P(c) is the
// set {0, ..., Size[c]-1}, and Act[f][x] is x·f for x in P(Cod[f]).
type Presheaf struct {
	Size []int
	Act  [][]int
}

// Sub is a subpresheaf: A[c][x] reports whether x in P(c) lies in A.
type Sub [][]bool

// region closure

// Chi returns the truth value of "x is in A" for x in P(c): the sieve of
// the arrows f into c with x·f in A.
func (C *Cat) Chi(P Presheaf, A Sub, c, x int) Sieve {
	var T Sieve
	for _, f := range C.Into(c) {
		if A[C.Dom[f]][P.Act[f][x]] {
			T |= 1 << uint(f)
		}
	}
	return T
}

// Closure returns the closure of A for the operator j: x is in it when
// j_c(Chi(x)) is the maximal sieve on c.
func (C *Cat) Closure(j Op, P Presheaf, A Sub) Sub {
	B := make(Sub, C.Objects)
	for c := range B {
		B[c] = make([]bool, P.Size[c])
		for x := range B[c] {
			B[c][x] = j[c][C.Chi(P, A, c, x)] == C.Max(c)
		}
	}
	return B
}

// endregion

// IsSub reports whether A is closed under the action of the arrows.
func (C *Cat) IsSub(P Presheaf, A Sub) bool {
	for f := range C.Dom {
		for x, ok := range A[C.Cod[f]] {
			if ok && !A[C.Dom[f]][P.Act[f][x]] {
				return false
			}
		}
	}
	return true
}

// Glue tests P against the sieve S on c and reports whether each matching
// family has at most one amalgamation, and whether it has exactly one.
func (C *Cat) Glue(P Presheaf, c int, S Sieve) (separated, sheaf bool) {
	separated, sheaf = true, true
	for _, x := range C.families(P, S) {
		n := 0
		for y := 0; y < P.Size[c]; y++ {
			ok := true
			for _, f := range S.Members() {
				if P.Act[f][y] != x[f] {
					ok = false
					break
				}
			}
			if ok {
				n++
			}
		}
		separated = separated && n <= 1
		sheaf = sheaf && n == 1
	}
	return separated, sheaf
}

// families returns the matching families of P on the sieve S. A family is
// indexed by arrows; entries outside S are -1.
func (C *Cat) families(P Presheaf, S Sieve) [][]int {
	fs := S.Members()
	x := make([]int, C.Arrows())
	for i := range x {
		x[i] = -1
	}
	var out [][]int
	var walk func(i int)
	walk = func(i int) {
		if i == len(fs) {
			for _, f := range fs {
				for _, g := range C.Into(C.Dom[f]) {
					if P.Act[g][x[f]] != x[C.Comp[f][g]] {
						return
					}
				}
			}
			out = append(out, append([]int(nil), x...))
			return
		}
		f := fs[i]
		for v := 0; v < P.Size[C.Dom[f]]; v++ {
			x[f] = v
			walk(i + 1)
		}
	}
	walk(0)
	return out
}

// IsSheaf reports whether P is a sheaf for each covering sieve of j.
func (C *Cat) IsSheaf(j Op, P Presheaf) bool {
	for c, Jc := range C.Covering(j) {
		for S := range Jc {
			if _, ok := C.Glue(P, c, S); !ok {
				return false
			}
		}
	}
	return true
}

// IsSeparated reports whether P is separated for each covering sieve of j.
func (C *Cat) IsSeparated(j Op, P Presheaf) bool {
	for c, Jc := range C.Covering(j) {
		for S := range Jc {
			if ok, _ := C.Glue(P, c, S); !ok {
				return false
			}
		}
	}
	return true
}

// region quotient

// Quotient returns the first step of the associated sheaf: P divided by the
// closure of its diagonal. The pair (x, y) lies in the closure at c when
// j_c sends the sieve of the arrows f with x·f = y·f to the maximal sieve.
// The second result maps each element to its class.
func (C *Cat) Quotient(j Op, P Presheaf) (Presheaf, [][]int) {
	cls := make([][]int, C.Objects)
	rep := make([][]int, C.Objects)
	for c := range cls {
		cls[c] = make([]int, P.Size[c])
		for x := range cls[c] {
			cls[c][x] = -1
			for k, y := range rep[c] {
				if C.closeDiag(j, P, c, x, y) {
					cls[c][x] = k
					break
				}
			}
			if cls[c][x] < 0 {
				cls[c][x] = len(rep[c])
				rep[c] = append(rep[c], x)
			}
		}
	}
	Q := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for c := range rep {
		Q.Size[c] = len(rep[c])
	}
	for f := range C.Dom {
		for _, x := range rep[C.Cod[f]] {
			Q.Act[f] = append(Q.Act[f], cls[C.Dom[f]][P.Act[f][x]])
		}
	}
	return Q, cls
}

// endregion

// region diag

func (C *Cat) closeDiag(j Op, P Presheaf, c, x, y int) bool {
	var T Sieve
	for _, f := range C.Into(c) {
		if P.Act[f][x] == P.Act[f][y] {
			T |= 1 << uint(f)
		}
	}
	return j[c][T] == C.Max(c)
}

// endregion

// region plus

// Plus returns the plus construction of Chapter 3 for the topology of j:
// at c, the matching families on covering sieves, where two families are
// equal when they agree on a covering sieve.
func (C *Cat) Plus(j Op, P Presheaf) Presheaf {
	J := C.Covering(j)
	type elem struct {
		S Sieve
		x []int
	}
	reps := make([][]elem, C.Objects)
	same := func(c int, a, b elem) bool {
		var A Sieve
		for _, f := range (a.S & b.S).Members() {
			if a.x[f] == b.x[f] {
				A |= 1 << uint(f)
			}
		}
		return J[c][A]
	}
	find := func(c int, a elem) int {
		for k, b := range reps[c] {
			if same(c, a, b) {
				return k
			}
		}
		return -1
	}
	for c := range reps {
		for _, S := range C.Sieves(c) {
			if !J[c][S] {
				continue
			}
			for _, x := range C.families(P, S) {
				if a := (elem{S, x}); find(c, a) < 0 {
					reps[c] = append(reps[c], a)
				}
			}
		}
	}
	Q := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for c := range reps {
		Q.Size[c] = len(reps[c])
	}
	for f := range C.Dom {
		d := C.Dom[f]
		for _, a := range reps[C.Cod[f]] {
			b := elem{C.Pullback(a.S, f), make([]int, C.Arrows())}
			for g := range b.x {
				b.x[g] = -1
			}
			for _, g := range b.S.Members() {
				b.x[g] = a.x[C.Comp[f][g]]
			}
			Q.Act[f] = append(Q.Act[f], find(d, b))
		}
	}
	return Q
}

// endregion

// Associated returns the associated sheaf by the two steps of Chapter 8:
// the quotient by the closed diagonal, which is separated, and then the
// plus construction, which makes a separated presheaf a sheaf.
func (C *Cat) Associated(j Op, P Presheaf) Presheaf {
	Q, _ := C.Quotient(j, P)
	return C.Plus(j, Q)
}
