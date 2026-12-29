package sites

import "fmt"

// Presheaf is a presheaf of finite sets on a finite category: P(c) is the
// set {0, ..., Size[c]-1}, and Act[f][x] is x·f for x in P(Cod[f]).
type Presheaf struct {
	Size []int
	Act  [][]int
}

// CheckPresheaf returns nil when P is a presheaf on C: identities act as
// identities, and x·(fg) = (x·f)·g.
func (C *Cat) CheckPresheaf(P Presheaf) error {
	for f := range C.Dom {
		if len(P.Act[f]) != P.Size[C.Cod[f]] {
			return fmt.Errorf("sites: action of %d has the wrong length", f)
		}
		for x, y := range P.Act[f] {
			if y < 0 || y >= P.Size[C.Dom[f]] {
				return fmt.Errorf("sites: %d·%d is out of range", x, f)
			}
		}
	}
	for c, id := range C.Id {
		for x := 0; x < P.Size[c]; x++ {
			if P.Act[id][x] != x {
				return fmt.Errorf("sites: identity of %d moves %d", c, x)
			}
		}
	}
	for f := range C.Dom {
		for g := range C.Dom {
			fg := C.Comp[f][g]
			if fg == None {
				continue
			}
			for x := 0; x < P.Size[C.Cod[f]]; x++ {
				if P.Act[fg][x] != P.Act[g][P.Act[f][x]] {
					return fmt.Errorf("sites: x·(fg) differs from (x·f)·g at %d, %d", f, g)
				}
			}
		}
	}
	return nil
}

// Representable returns the presheaf y(c) = Hom(-, c). The elements of
// y(c)(d) are the arrows d -> c in increasing order, and x·f = xf.
func (C *Cat) Representable(c int) Presheaf {
	P := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	pos := make([]int, C.Arrows())
	elems := make([][]int, C.Objects)
	for _, x := range C.Into(c) {
		d := C.Dom[x]
		pos[x] = len(elems[d])
		elems[d] = append(elems[d], x)
	}
	for d := range elems {
		P.Size[d] = len(elems[d])
	}
	for f := range C.Dom {
		for _, x := range elems[C.Cod[f]] {
			P.Act[f] = append(P.Act[f], pos[C.Comp[x][f]])
		}
	}
	return P
}

// Constant returns the presheaf with P(c) = {0, ..., n-1} for each c, on
// which each arrow acts as the identity.
func (C *Cat) Constant(n int) Presheaf {
	P := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for c := range P.Size {
		P.Size[c] = n
	}
	for f := range P.Act {
		P.Act[f] = make([]int, n)
		for x := range P.Act[f] {
			P.Act[f][x] = x
		}
	}
	return P
}

// region sheaf

// Glue tests P against the sieve S on c. It runs through all families
// (x_f) with x_f in P(Dom[f]) for f in S, keeps the matching ones, with
// x_f·g = x_{fg}, and counts the elements x of P(c) with x·f = x_f for each
// f in S. P is separated for S when each count is at most 1, and a sheaf
// for S when each count is exactly 1.
func (C *Cat) Glue(P Presheaf, c int, S Sieve) (separated, sheaf bool) {
	fs := S.Members()
	x := make(map[int]int, len(fs))
	separated, sheaf = true, true
	var walk func(i int)
	walk = func(i int) {
		if i == len(fs) {
			for _, f := range fs {
				for _, g := range C.Into(C.Dom[f]) {
					if P.Act[g][x[f]] != x[C.Comp[f][g]] {
						return // not matching
					}
				}
			}
			n := 0
			for y := 0; y < P.Size[c]; y++ {
				ok := true
				for _, f := range fs {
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
			return
		}
		f := fs[i]
		for v := 0; v < P.Size[C.Dom[f]]; v++ {
			x[f] = v
			walk(i + 1)
		}
	}
	walk(0)
	return separated, sheaf
}

// IsSheaf reports whether P is a sheaf for each covering sieve of J.
func (C *Cat) IsSheaf(P Presheaf, J Topology) bool {
	for c := range J {
		for S := range J[c] {
			if _, ok := C.Glue(P, c, S); !ok {
				return false
			}
		}
	}
	return true
}

// endregion

// IsSeparated reports whether P is separated for each covering sieve of J.
func (C *Cat) IsSeparated(P Presheaf, J Topology) bool {
	for c := range J {
		for S := range J[c] {
			if ok, _ := C.Glue(P, c, S); !ok {
				return false
			}
		}
	}
	return true
}

// region finest

// Finest returns the largest topology for which each presheaf in Ps is a
// sheaf: S covers c when each P in Ps is a sheaf for f*S, for each arrow f
// into c.
func (C *Cat) Finest(Ps []Presheaf) Topology {
	J := make(Topology, C.Objects)
	for c := range J {
		J[c] = map[Sieve]bool{}
		for _, S := range C.Sieves(c) {
			good := true
			for _, f := range C.Into(c) {
				for _, P := range Ps {
					if _, ok := C.Glue(P, C.Dom[f], C.Pullback(S, f)); !ok {
						good = false
					}
				}
			}
			if good {
				J[c][S] = true
			}
		}
	}
	return J
}

// endregion

// Canonical returns the canonical topology: the largest topology for which
// each representable presheaf is a sheaf.
func (C *Cat) Canonical() Topology {
	reps := make([]Presheaf, C.Objects)
	for c := range reps {
		reps[c] = C.Representable(c)
	}
	return C.Finest(reps)
}
