// Package forcing evaluates formulas by stages on a finite site, as in
// Chapter 6 of F10.
//
// A finite category has the objects 0, ..., n-1 and the arrows
// 0, ..., m-1, with m at most 64. The arrow f goes from Dom[f] to Cod[f].
// For arrows f and g with Dom[f] = Cod[g], Comp[f][g] is the composite fg:
// first g, then f. A presheaf P gives each element x of P(c) and each arrow
// f into c an element x·f of P(Dom[f]), with x·(fg) = (x·f)·g.
//
// A topology gives each object its covering sieves. A model gives each sort
// a presheaf and each relation symbol a subpresheaf of a product. The
// function Forces tests whether a stage c forces a formula, by the clauses
// of Kripke and Joyal: "or", "there is" and "false" ask for a covering
// sieve, "implies" and "for all" look at all arrows into c.
package forcing

import (
	"errors"
	"fmt"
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

// Check returns nil when C is a category.
func (C *Cat) Check() error {
	m := C.Arrows()
	if m > 64 {
		return errors.New("forcing: more than 64 arrows")
	}
	for f := 0; f < m; f++ {
		for g := 0; g < m; g++ {
			fg := C.Comp[f][g]
			if (C.Dom[f] == C.Cod[g]) != (fg != None) {
				return fmt.Errorf("forcing: composite of %d and %d", f, g)
			}
			if fg != None && (C.Dom[fg] != C.Dom[g] || C.Cod[fg] != C.Cod[f]) {
				return fmt.Errorf("forcing: composite of %d and %d has the wrong ends", f, g)
			}
		}
		if C.Comp[C.Id[C.Cod[f]]][f] != f || C.Comp[f][C.Id[C.Dom[f]]] != f {
			return fmt.Errorf("forcing: identity law fails at %d", f)
		}
	}
	for f := 0; f < m; f++ {
		for g := 0; g < m; g++ {
			for h := 0; h < m; h++ {
				fg, gh := C.Comp[f][g], C.Comp[g][h]
				if fg != None && gh != None && C.Comp[fg][h] != C.Comp[f][gh] {
					return fmt.Errorf("forcing: associativity fails at %d, %d, %d", f, g, h)
				}
			}
		}
	}
	return nil
}

// Into returns the arrows into c in increasing order.
func (C *Cat) Into(c int) []int {
	var out []int
	for f := range C.Dom {
		if C.Cod[f] == c {
			out = append(out, f)
		}
	}
	return out
}

// Poset returns the category of the order leq on {0, ..., n-1}: one arrow
// from a to b when leq(a, b). A presheaf restricts from b to a, so the
// smaller element is the later stage.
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
		C.Id[a] = at[[2]int{a, a}]
	}
	C.Comp = make([][]int, len(C.Dom))
	for f := range C.Comp {
		C.Comp[f] = make([]int, len(C.Dom))
		for g := range C.Comp[f] {
			C.Comp[f][g] = None
			if C.Dom[f] == C.Cod[g] {
				C.Comp[f][g] = at[[2]int{C.Dom[g], C.Cod[f]}]
			}
		}
	}
	return C
}

// Chain returns the chain with the stages 0, ..., n-1 and an arrow d -> c
// when d ≤ c. Stage n-1 is the first day and stage 0 is the last.
func Chain(n int) *Cat { return Poset(n, func(a, b int) bool { return a <= b }) }

// Monoid returns the category with one object whose arrows are the
// elements of a monoid. table[f][g] is the product fg, and e is the unit.
func Monoid(table [][]int, e int) *Cat {
	m := len(table)
	return &Cat{Objects: 1, Id: []int{e}, Dom: make([]int, m), Cod: make([]int, m), Comp: table}
}

// Graphs returns the category whose presheaves are directed graphs. Object
// 0 is V and object 1 is E. The arrows are 1_V, 1_E, s, t: V -> E. The
// edge x of a graph goes from x·s to x·t.
func Graphs() *Cat {
	const iv, ie, s, t = 0, 1, 2, 3
	comp := [][]int{
		{iv, None, None, None},
		{None, ie, s, t},
		{s, None, None, None},
		{t, None, None, None},
	}
	return &Cat{Objects: 2, Dom: []int{0, 1, 0, 0}, Cod: []int{0, 1, 1, 1}, Id: []int{iv, ie}, Comp: comp}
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

// IsSieve reports whether S, a set of arrows into one object, is closed
// under composition on the right.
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

// Sieves returns all sieves on c, the empty sieve first.
func (C *Cat) Sieves(c int) []Sieve {
	in := C.Into(c)
	if len(in) > 20 {
		panic("forcing: too many arrows into one object")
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

// Trivial returns the topology in which only the maximal sieves cover.
// Its sheaves are all presheaves.
func (C *Cat) Trivial() Topology {
	J := make(Topology, C.Objects)
	for c := range J {
		J[c] = map[Sieve]bool{C.Max(c): true}
	}
	return J
}

// IsTopology reports whether J has the three axioms: maximal sieves cover,
// covers are stable under pullback, and a sieve that covers locally covers.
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
			for S := range J[c] {
				local := true
				for _, f := range S.Members() {
					if !J[C.Dom[f]][C.Pullback(R, f)] {
						local = false
						break
					}
				}
				if local && !J[c][R] {
					return false
				}
			}
		}
	}
	return true
}

// Opens returns the poset of the open sets of a finite space, ordered by
// inclusion, with the open cover topology: a sieve on U covers when the
// union of its members is U. Each open set is a bit mask of points, and the
// list must hold the empty set and be closed under unions and
// intersections. Object i is opens[i].
func Opens(opens []uint) (*Cat, Topology) {
	C := Poset(len(opens), func(a, b int) bool { return opens[a]&^opens[b] == 0 })
	J := make(Topology, C.Objects)
	for c := range J {
		J[c] = map[Sieve]bool{}
		for _, S := range C.Sieves(c) {
			var union uint
			for _, f := range S.Members() {
				union |= opens[C.Dom[f]]
			}
			if union == opens[c] {
				J[c][S] = true
			}
		}
	}
	return C, J
}

// Presheaf is a presheaf of finite sets: P(c) is {0, ..., Size[c]-1}, and
// Act[f][x] is x·f for x in P(Cod[f]).
type Presheaf struct {
	Size []int
	Act  [][]int
}

// CheckPresheaf returns nil when P is a presheaf on C.
func (C *Cat) CheckPresheaf(P Presheaf) error {
	for f := range C.Dom {
		if len(P.Act[f]) != P.Size[C.Cod[f]] {
			return fmt.Errorf("forcing: action of %d has the wrong length", f)
		}
		for x, y := range P.Act[f] {
			if y < 0 || y >= P.Size[C.Dom[f]] {
				return fmt.Errorf("forcing: %d·%d is out of range", x, f)
			}
		}
	}
	for c, id := range C.Id {
		for x := 0; x < P.Size[c]; x++ {
			if P.Act[id][x] != x {
				return fmt.Errorf("forcing: identity of %d moves %d", c, x)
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
					return fmt.Errorf("forcing: x·(fg) differs from (x·f)·g at %d, %d", f, g)
				}
			}
		}
	}
	return nil
}

// Representable returns y(c) = Hom(-, c). The elements of y(c)(d) are the
// arrows d -> c in increasing order, and x·f = xf.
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

// region omega
// Omega returns the sheaf Ω_J of the closed sieves and, for each stage c,
// the list of the closed sieves on c in the order of their numbers. A
// sieve S on c is closed when each f with f*S covering is in S. The
// element S restricts along f to f*S.
func (C *Cat) Omega(J Topology) (Presheaf, [][]Sieve) {
	closed := make([][]Sieve, C.Objects)
	index := make([]map[Sieve]int, C.Objects)
	P := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for c := 0; c < C.Objects; c++ {
		index[c] = map[Sieve]int{}
		for _, S := range C.Sieves(c) {
			ok := true
			for _, f := range C.Into(c) {
				if J[C.Dom[f]][C.Pullback(S, f)] && !S.Has(f) {
					ok = false
					break
				}
			}
			if ok {
				index[c][S] = len(closed[c])
				closed[c] = append(closed[c], S)
			}
		}
		P.Size[c] = len(closed[c])
	}
	for f := range C.Dom {
		for _, S := range closed[C.Cod[f]] {
			P.Act[f] = append(P.Act[f], index[C.Dom[f]][C.Pullback(S, f)])
		}
	}
	return P, closed
}

// endregion omega
