// Package operators computes with Lawvere-Tierney topologies on the
// truth values of presheaves on a finite category, as in Chapter 8 of F10.
//
// A finite category has the objects 0, ..., n-1 and the arrows
// 0, ..., m-1, with m at most 64. The arrow f goes from Dom[f] to Cod[f].
// For arrows f and g with Dom[f] = Cod[g], Comp[f][g] is the composite fg:
// first g, then f. A presheaf P gives each element x of P(c) and each arrow
// f into c an element x·f of P(Dom[f]).
//
// The truth values at the stage c are the sieves on c. An operator j
// gives each object c a map j_c on the sieves on c. The package tests the
// three rules of a Lawvere-Tierney topology and the naturality of j, lists
// all operators by a search, and compares them with the Grothendieck
// topologies. It also computes closures of subpresheaves, the sheaf test,
// and the associated sheaf in two steps.
//
// The package repeats the small part of examples/F10/sites that it needs,
// so that it imports no other package of the handbook.
package operators

import (
	"math/bits"
)

// None marks a composite that is not defined.
const None = -1

// Cat is a finite category with at most 64 arrows.
type Cat struct {
	Objects int
	Dom     []int
	Cod     []int
	Id      []int   // Id[c] is the identity arrow of c
	Comp    [][]int // Comp[f][g] = fg when Dom[f] = Cod[g], else None
}

// Arrows returns the number of arrows.
func (C *Cat) Arrows() int { return len(C.Dom) }

// Into returns the arrows with codomain c.
func (C *Cat) Into(c int) []int {
	var out []int
	for f, d := range C.Cod {
		if d == c {
			out = append(out, f)
		}
	}
	return out
}

// Poset returns the category of a partial order leq on {0, ..., n-1}: one
// arrow from a to b when leq(a, b).
func Poset(n int, leq func(a, b int) bool) *Cat {
	C := &Cat{Objects: n, Id: make([]int, n)}
	at := map[[2]int]int{}
	for a := 0; a < n; a++ {
		for b := 0; b < n; b++ {
			if leq(a, b) {
				at[[2]int{a, b}] = len(C.Dom)
				C.Dom = append(C.Dom, a)
				C.Cod = append(C.Cod, b)
			}
		}
	}
	m := len(C.Dom)
	C.Comp = make([][]int, m)
	for f := 0; f < m; f++ {
		C.Comp[f] = make([]int, m)
		for g := 0; g < m; g++ {
			C.Comp[f][g] = None
			if C.Dom[f] == C.Cod[g] {
				C.Comp[f][g] = at[[2]int{C.Dom[g], C.Cod[f]}]
			}
		}
	}
	for a := 0; a < n; a++ {
		C.Id[a] = at[[2]int{a, a}]
	}
	return C
}

// Chain returns the chain 0 < 1 < ... < n-1 as a category.
func Chain(n int) *Cat { return Poset(n, func(a, b int) bool { return a <= b }) }

// The arrows of the category of directed graphs.
const (
	IdV = 0 // the identity of V
	IdE = 1 // the identity of E
	S   = 2 // s: V -> E, picks the source
	T   = 3 // t: V -> E, picks the target
)

// The objects of the category of directed graphs.
const (
	V = 0
	E = 1
)

// Graphs returns the category with the objects V and E and the two arrows
// s, t from V to E besides the identities. A presheaf on it is a directed
// graph: P(V) is the set of vertices, P(E) the set of edges, and x·s, x·t
// are the source and the target of the edge x.
func Graphs() *Cat {
	C := &Cat{
		Objects: 2,
		Dom:     []int{V, E, V, V},
		Cod:     []int{V, E, E, E},
		Id:      []int{IdV, IdE},
	}
	C.Comp = make([][]int, 4)
	for f := range C.Comp {
		C.Comp[f] = []int{None, None, None, None}
		for g := 0; g < 4; g++ {
			switch {
			case C.Dom[f] != C.Cod[g]:
			case f == IdV || f == IdE:
				C.Comp[f][g] = g
			default:
				C.Comp[f][g] = f // g is IdV
			}
		}
	}
	return C
}

// Sieve is a set of arrows as a bit mask: f is in S when S&(1<<f) != 0.
type Sieve uint64

// Has reports whether the arrow f is in S.
func (S Sieve) Has(f int) bool { return S&(1<<uint(f)) != 0 }

// Members returns the arrows of S in increasing order.
func (S Sieve) Members() []int {
	var out []int
	for T := uint64(S); T != 0; T &= T - 1 {
		out = append(out, bits.TrailingZeros64(T))
	}
	return out
}

// Max returns the sieve of all arrows into c.
func (C *Cat) Max(c int) Sieve {
	var S Sieve
	for _, f := range C.Into(c) {
		S |= 1 << uint(f)
	}
	return S
}

// IsSieve reports whether S, a set of arrows into c, is closed under
// composition on the right.
func (C *Cat) IsSieve(S Sieve) bool {
	for _, f := range S.Members() {
		for _, g := range C.Into(C.Dom[f]) {
			if !S.Has(C.Comp[f][g]) {
				return false
			}
		}
	}
	return true
}

// Pullback returns f*S, the arrows g into Dom[f] with fg in S.
func (C *Cat) Pullback(S Sieve, f int) Sieve {
	var T Sieve
	for _, g := range C.Into(C.Dom[f]) {
		if S.Has(C.Comp[f][g]) {
			T |= 1 << uint(g)
		}
	}
	return T
}

// Sieves returns all sieves on c, the truth values at the stage c. The
// empty sieve comes first and the maximal sieve last.
func (C *Cat) Sieves(c int) []Sieve {
	in := C.Into(c)
	if len(in) > 20 {
		panic("operators: too many arrows into one object")
	}
	var out []Sieve
	for mask := 0; mask < 1<<len(in); mask++ {
		var S Sieve
		for i, f := range in {
			if mask&(1<<i) != 0 {
				S |= 1 << uint(f)
			}
		}
		if C.IsSieve(S) {
			out = append(out, S)
		}
	}
	return out
}

// Topology gives each object c the set J[c] of its covering sieves.
type Topology []map[Sieve]bool

// IsTopology tests the three axioms of a Grothendieck topology.
func (C *Cat) IsTopology(J Topology) bool {
	for c := 0; c < C.Objects; c++ {
		if !J[c][C.Max(c)] {
			return false
		}
		for S := range J[c] {
			for _, f := range C.Into(c) {
				if !J[C.Dom[f]][C.Pullback(S, f)] {
					return false
				}
			}
		}
		for _, R := range C.Sieves(c) {
			if J[c][R] {
				continue
			}
			for S := range J[c] {
				local := true
				for _, f := range S.Members() {
					if !J[C.Dom[f]][C.Pullback(R, f)] {
						local = false
						break
					}
				}
				if local {
					return false
				}
			}
		}
	}
	return true
}

// Topologies returns all topologies on C by a search over the sets of
// sieves on each object that contain the maximal sieve.
func (C *Cat) Topologies() []Topology {
	sv := make([][]Sieve, C.Objects)
	choice := make([]int, C.Objects)
	for c := range sv {
		sv[c] = C.Sieves(c)
	}
	var out []Topology
	for {
		J := make(Topology, C.Objects)
		for c := range J {
			J[c] = map[Sieve]bool{C.Max(c): true}
			for i, S := range sv[c][:len(sv[c])-1] {
				if choice[c]&(1<<i) != 0 {
					J[c][S] = true
				}
			}
		}
		if C.IsTopology(J) {
			out = append(out, J)
		}
		c := 0
		for ; c < C.Objects; c++ {
			choice[c]++
			if choice[c] < 1<<(len(sv[c])-1) {
				break
			}
			choice[c] = 0
		}
		if c == C.Objects {
			return out
		}
	}
}

// PosetTopology returns the topology J_X on a poset category of
// Chapter 2: a sieve S on p covers when it holds each arrow q -> p with q
// in X. Here X is given by its indicator.
func (C *Cat) PosetTopology(X []bool) Topology {
	J := make(Topology, C.Objects)
	for c := range J {
		J[c] = map[Sieve]bool{}
		for _, S := range C.Sieves(c) {
			ok := true
			for _, f := range C.Into(c) {
				if X[C.Dom[f]] && !S.Has(f) {
					ok = false
				}
			}
			if ok {
				J[c][S] = true
			}
		}
	}
	return J
}
