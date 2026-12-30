package sheafify

import (
	"fmt"
	"sort"
)

// Plus is the plus construction of a presheaf P for a topology J. An
// element of P^+(c) is a class of pairs (S, x), where S covers c and x is a
// matching family for P on S.
type Plus struct {
	P     Presheaf         // the presheaf P^+
	Eta   Map              // the map P -> P^+, x to the class of (top, x·-)
	reps  [][]pair         // the pairs (S, x) at each stage
	index []map[string]int // the place of a pair in reps
	class [][]int          // the class of each pair
}

type pair struct {
	S Sieve
	x []int
}

func key(S Sieve, x []int) string { return fmt.Sprint(uint64(S), x) }

func find(up []int, i int) int {
	for up[i] != i {
		up[i] = up[up[i]]
		i = up[i]
	}
	return i
}

// PlusOf computes P^+ from the definition: (S, x) and (R, y) are equal in
// the colimit when they agree on a covering sieve. The arrows f in S ∩ R
// with x_f = y_f form a sieve E, so they agree on a covering sieve exactly
// when E covers. An arrow f: d -> c sends (S, x) to (f*S, x·f), where
// (x·f)_g = x_{fg}.
func (C *Cat) PlusOf(P Presheaf, J Topology) *Plus {
	n := C.Objects
	A := &Plus{reps: make([][]pair, n), index: make([]map[string]int, n),
		class: make([][]int, n)}
	A.P = Presheaf{Size: make([]int, n), Act: make([][]int, C.Arrows())}
	for c := 0; c < n; c++ {
		var cover []Sieve
		for S := range J[c] {
			cover = append(cover, S)
		}
		sort.Slice(cover, func(i, j int) bool { return cover[i] < cover[j] })
		A.index[c] = map[string]int{}
		for _, S := range cover {
			for _, x := range C.Families(P, S) {
				A.index[c][key(S, x)] = len(A.reps[c])
				A.reps[c] = append(A.reps[c], pair{S, x})
			}
		}
		// region plus
		r := A.reps[c]
		up := make([]int, len(r))
		for i := range up {
			up[i] = i
		}
		for i := range r {
			for j := i + 1; j < len(r); j++ {
				var E Sieve
				for _, f := range (r[i].S & r[j].S).Members() {
					if r[i].x[f] == r[j].x[f] {
						E |= 1 << uint(f)
					}
				}
				if J[c][E] {
					up[find(up, i)] = find(up, j)
				}
			}
		}
		// endregion
		num := map[int]int{}
		A.class[c] = make([]int, len(r))
		for i := range r {
			root := find(up, i)
			if _, ok := num[root]; !ok {
				num[root] = len(num)
			}
			A.class[c][i] = num[root]
		}
		A.P.Size[c] = len(num)
	}
	for f := range C.Dom {
		c, d := C.Cod[f], C.Dom[f]
		A.P.Act[f] = make([]int, A.P.Size[c])
		for i := range A.P.Act[f] {
			A.P.Act[f][i] = None
		}
		for i, p := range A.reps[c] {
			T := C.Pullback(p.S, f)
			y := make([]int, C.Arrows())
			for g := range y {
				y[g] = None
			}
			for _, g := range T.Members() {
				y[g] = p.x[C.Comp[f][g]]
			}
			k := A.class[d][A.index[d][key(T, y)]]
			if old := A.P.Act[f][A.class[c][i]]; old != None && old != k {
				panic("sheafify: restriction is not well defined")
			}
			A.P.Act[f][A.class[c][i]] = k
		}
	}
	A.Eta = make(Map, n)
	for c := 0; c < n; c++ {
		A.Eta[c] = make([]int, P.Size[c])
		for v := range A.Eta[c] {
			x := make([]int, C.Arrows())
			for g := range x {
				x[g] = None
			}
			for _, g := range C.Into(c) {
				x[g] = P.Act[g][v]
			}
			A.Eta[c][v] = A.class[c][A.index[c][key(C.Max(c), x)]]
		}
	}
	return A
}

// PlusMap returns phi^+: P^+ -> Q^+ for a map phi: P -> Q, where A is the
// plus construction of P and B that of Q. It sends the class of (S, x) to
// the class of (S, phi x).
func (C *Cat) PlusMap(A, B *Plus, phi Map) Map {
	out := make(Map, C.Objects)
	for c := range out {
		out[c] = make([]int, A.P.Size[c])
		for i, p := range A.reps[c] {
			y := make([]int, len(p.x))
			for f, v := range p.x {
				y[f] = None
				if v != None {
					y[f] = phi[C.Dom[f]][v]
				}
			}
			out[c][A.class[c][i]] = B.class[c][B.index[c][key(p.S, y)]]
		}
	}
	return out
}

// Sheafify returns aP = P^{++} and the unit P -> aP.
func (C *Cat) Sheafify(P Presheaf, J Topology) (Presheaf, Map) {
	A := C.PlusOf(P, J)
	B := C.PlusOf(A.P, J)
	return B.P, Compose(B.Eta, A.Eta)
}

// SheafifyMap returns a(phi): aP -> aQ for a map phi: P -> Q.
func (C *Cat) SheafifyMap(P, Q Presheaf, phi Map, J Topology) Map {
	A, B := C.PlusOf(P, J), C.PlusOf(Q, J)
	A2, B2 := C.PlusOf(A.P, J), C.PlusOf(B.P, J)
	return C.PlusMap(A2, B2, C.PlusMap(A, B, phi))
}

// MinCover returns the intersection of the covering sieves of c. On a
// finite site it covers, so P^+(c) is the set of the matching families on
// it.
func (C *Cat) MinCover(J Topology, c int) Sieve {
	M := C.Max(c)
	for S := range J[c] {
		M &= S
	}
	return M
}

// LocallySurjective reports whether for each y in Q(c) the arrows f with
// y·f in the image of phi form a covering sieve.
func (C *Cat) LocallySurjective(P, Q Presheaf, phi Map, J Topology) bool {
	for c := 0; c < C.Objects; c++ {
		for y := 0; y < Q.Size[c]; y++ {
			var S Sieve
			for _, f := range C.Into(c) {
				for _, v := range phi[C.Dom[f]] {
					if v == Q.Act[f][y] {
						S |= 1 << uint(f)
						break
					}
				}
			}
			if !J[c][S] {
				return false
			}
		}
	}
	return true
}

// LocallyInjective reports whether for each x and x' in P(c) with the same
// image the arrows f with x·f = x'·f form a covering sieve.
func (C *Cat) LocallyInjective(P Presheaf, phi Map, J Topology) bool {
	for c := 0; c < C.Objects; c++ {
		for x := 0; x < P.Size[c]; x++ {
			for z := x + 1; z < P.Size[c]; z++ {
				if phi[c][x] != phi[c][z] {
					continue
				}
				var S Sieve
				for _, f := range C.Into(c) {
					if P.Act[f][x] == P.Act[f][z] {
						S |= 1 << uint(f)
					}
				}
				if !J[c][S] {
					return false
				}
			}
		}
	}
	return true
}

// region closed

// Closure returns the arrows f into c along which S pulls back to a
// covering sieve. S is closed when its closure is S.
func (C *Cat) Closure(J Topology, S Sieve, c int) Sieve {
	var T Sieve
	for _, f := range C.Into(c) {
		if J[C.Dom[f]][C.Pullback(S, f)] {
			T |= 1 << uint(f)
		}
	}
	return T
}

// endregion

// Omega returns the presheaf of the closed sieves, with S·f = f*S.
func (C *Cat) Omega(J Topology) (Presheaf, [][]Sieve) {
	closed := make([][]Sieve, C.Objects)
	at := make([]map[Sieve]int, C.Objects)
	for c := range closed {
		at[c] = map[Sieve]int{}
		for _, S := range C.Sieves(c) {
			if C.Closure(J, S, c) == S {
				at[c][S] = len(closed[c])
				closed[c] = append(closed[c], S)
			}
		}
	}
	O := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for c := range closed {
		O.Size[c] = len(closed[c])
	}
	for f := range C.Dom {
		for _, S := range closed[C.Cod[f]] {
			k, ok := at[C.Dom[f]][C.Pullback(S, f)]
			if !ok {
				panic("sheafify: the pullback of a closed sieve is not closed")
			}
			O.Act[f] = append(O.Act[f], k)
		}
	}
	return O, closed
}
