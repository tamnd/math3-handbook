package sheafify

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
			return fmt.Errorf("sheafify: action of %d has the wrong length", f)
		}
		for x, y := range P.Act[f] {
			if y < 0 || y >= P.Size[C.Dom[f]] {
				return fmt.Errorf("sheafify: %d·%d is out of range", x, f)
			}
		}
	}
	for c, id := range C.Id {
		for x := 0; x < P.Size[c]; x++ {
			if P.Act[id][x] != x {
				return fmt.Errorf("sheafify: identity of %d moves %d", c, x)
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
					return fmt.Errorf("sheafify: x·(fg) differs from (x·f)·g at %d, %d", f, g)
				}
			}
		}
	}
	return nil
}

// Constant returns the presheaf with n elements at each stage, on which
// each arrow acts as the identity.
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

// Representable returns y(c). The elements of y(c)(d) are the arrows
// d -> c in increasing order, and x·f = xf.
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
		P.Act[f] = []int{}
		for _, x := range elems[C.Cod[f]] {
			P.Act[f] = append(P.Act[f], pos[C.Comp[x][f]])
		}
	}
	return P
}

// Families returns the matching families for P on the sieve S. A family is
// a slice x with x[f] in P(Dom[f]) for f in S and x[f] = None otherwise,
// such that x[f]·g = x[fg] for each f in S and each g into Dom[f].
func (C *Cat) Families(P Presheaf, S Sieve) [][]int {
	fs := S.Members()
	x := make([]int, C.Arrows())
	for f := range x {
		x[f] = None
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
		x[f] = None
	}
	walk(0)
	return out
}

// Glue tests P against the sieve S on c: separated when each matching
// family has at most one amalgamation, sheaf when each has exactly one.
func (C *Cat) Glue(P Presheaf, c int, S Sieve) (separated, sheaf bool) {
	separated, sheaf = true, true
	for _, x := range C.Families(P, S) {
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

// Map is a map of presheaves: Map[c][x] is the image of x in P(c).
type Map [][]int

// IsNatural reports whether phi is a map of presheaves from P to Q.
func (C *Cat) IsNatural(P, Q Presheaf, phi Map) bool {
	for f := range C.Dom {
		c, d := C.Cod[f], C.Dom[f]
		for x := 0; x < P.Size[c]; x++ {
			if phi[d][P.Act[f][x]] != Q.Act[f][phi[c][x]] {
				return false
			}
		}
	}
	return true
}

// Nats returns all maps of presheaves from P to Q. It is meant for small
// presheaves: it runs through all maps of the sets stage by stage.
func (C *Cat) Nats(P, Q Presheaf) []Map {
	phi := make(Map, C.Objects)
	for c := range phi {
		phi[c] = make([]int, P.Size[c])
	}
	type slot struct{ c, x int }
	var slots []slot
	for c := range phi {
		for x := range phi[c] {
			slots = append(slots, slot{c, x})
		}
	}
	var out []Map
	var walk func(i int)
	walk = func(i int) {
		if i == len(slots) {
			if C.IsNatural(P, Q, phi) {
				m := make(Map, len(phi))
				for c := range phi {
					m[c] = append([]int(nil), phi[c]...)
				}
				out = append(out, m)
			}
			return
		}
		s := slots[i]
		for v := 0; v < Q.Size[s.c]; v++ {
			phi[s.c][s.x] = v
			walk(i + 1)
		}
	}
	walk(0)
	return out
}

// Compose returns the map psi after phi.
func Compose(psi, phi Map) Map {
	out := make(Map, len(phi))
	for c := range phi {
		out[c] = make([]int, len(phi[c]))
		for x, y := range phi[c] {
			out[c][x] = psi[c][y]
		}
	}
	return out
}

// IsIso reports whether phi is a bijection at each stage.
func IsIso(P, Q Presheaf, phi Map) bool {
	for c := range phi {
		if P.Size[c] != Q.Size[c] {
			return false
		}
		seen := make([]bool, Q.Size[c])
		for _, y := range phi[c] {
			if seen[y] {
				return false
			}
			seen[y] = true
		}
	}
	return true
}
