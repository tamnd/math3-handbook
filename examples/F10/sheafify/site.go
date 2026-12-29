// Package sheafify computes the plus construction and the associated sheaf
// of a presheaf of finite sets on a finite site, as in Chapter 3 of F10.
//
// The finite categories, sieves and topologies are those of the package of
// Chapter 2, copied here so that the package stands on its own. A finite
// category has the objects 0, ..., n-1 and the arrows 0, ..., m-1, with m
// at most 64. The arrow f goes from Dom[f] to Cod[f], and Comp[f][g] is the
// composite fg: first g, then f. A presheaf P gives each element x of P(c)
// and each arrow f into c an element x·f of P(Dom[f]).
package sheafify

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
		return errors.New("sheafify: more than 64 arrows")
	}
	for f := 0; f < m; f++ {
		for g := 0; g < m; g++ {
			fg := C.Comp[f][g]
			if (C.Dom[f] == C.Cod[g]) != (fg != None) {
				return fmt.Errorf("sheafify: composite of %d and %d", f, g)
			}
			if fg != None && (C.Dom[fg] != C.Dom[g] || C.Cod[fg] != C.Cod[f]) {
				return fmt.Errorf("sheafify: composite of %d and %d has the wrong ends", f, g)
			}
		}
		if C.Comp[C.Id[C.Cod[f]]][f] != f || C.Comp[f][C.Id[C.Dom[f]]] != f {
			return fmt.Errorf("sheafify: identity law fails at %d", f)
		}
	}
	for f := 0; f < m; f++ {
		for g := 0; g < m; g++ {
			for h := 0; h < m; h++ {
				fg, gh := C.Comp[f][g], C.Comp[g][h]
				if fg != None && gh != None && C.Comp[fg][h] != C.Comp[f][gh] {
					return fmt.Errorf("sheafify: associativity fails at %d, %d, %d", f, g, h)
				}
			}
		}
	}
	return nil
}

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

// Monoid returns the category with one object whose arrows are the elements
// 0, ..., k-1 of a monoid, with fg = table[f][g] and the unit e.
func Monoid(table [][]int, e int) *Cat {
	k := len(table)
	C := &Cat{Objects: 1, Id: []int{e}, Dom: make([]int, k), Cod: make([]int, k), Comp: table}
	return C
}

// Fn is a map between the finite sets {0, ..., From-1} and {0, ..., To-1},
// where From and To are object numbers and Map[i] is the image of i.
type Fn struct {
	From, To int
	Map      []int
}

// Concrete returns the category whose object c is the set
// {0, ..., size[c]-1} and whose arrows are the maps that the given maps
// generate under composition, with the identities.
func Concrete(size []int, gens []Fn) *Cat {
	n := len(size)
	var arrows []Fn
	key := func(f Fn) string { return fmt.Sprint(f.From, f.To, f.Map) }
	seen := map[string]int{}
	add := func(f Fn) bool {
		if _, ok := seen[key(f)]; ok {
			return false
		}
		seen[key(f)] = len(arrows)
		arrows = append(arrows, f)
		return true
	}
	C := &Cat{Objects: n, Id: make([]int, n)}
	for c := 0; c < n; c++ {
		id := Fn{c, c, make([]int, size[c])}
		for i := range id.Map {
			id.Map[i] = i
		}
		add(id)
		C.Id[c] = seen[key(id)]
	}
	for _, g := range gens {
		add(g)
	}
	compose := func(f, g Fn) Fn { // first g, then f
		h := Fn{g.From, f.To, make([]int, len(g.Map))}
		for i, j := range g.Map {
			h.Map[i] = f.Map[j]
		}
		return h
	}
	for grew := true; grew; {
		grew = false
		for i := 0; i < len(arrows); i++ {
			for j := 0; j < len(arrows); j++ {
				if arrows[i].From == arrows[j].To && add(compose(arrows[i], arrows[j])) {
					grew = true
				}
			}
		}
	}
	m := len(arrows)
	C.Dom, C.Cod, C.Comp = make([]int, m), make([]int, m), make([][]int, m)
	for f, a := range arrows {
		C.Dom[f], C.Cod[f] = a.From, a.To
		C.Comp[f] = make([]int, m)
		for g, b := range arrows {
			C.Comp[f][g] = None
			if a.From == b.To {
				C.Comp[f][g] = seen[key(compose(a, b))]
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
// composition on the right: f in S and fg defined give fg in S.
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

// Generate returns the sieve on c generated by the arrows fs into c: all
// composites fg with f in fs.
func (C *Cat) Generate(fs []int) Sieve {
	var S Sieve
	for _, f := range fs {
		for _, g := range C.Into(C.Dom[f]) {
			S |= 1 << uint(C.Comp[f][g])
		}
	}
	return S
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

// Sieves returns all sieves on c. The empty sieve comes first and the
// maximal sieve last.
func (C *Cat) Sieves(c int) []Sieve {
	in := C.Into(c)
	if len(in) > 24 {
		panic("sheafify: too many arrows into one object")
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

// IsTopology tests the three axioms: the maximal sieve covers, the pullback
// of a covering sieve covers, and a sieve covers when its pullback along each
// arrow of some covering sieve covers.
func (C *Cat) IsTopology(J Topology) bool {
	for c := 0; c < C.Objects; c++ {
		if !J[c][C.Max(c)] {
			return false // maximality
		}
		for S := range J[c] {
			for _, f := range C.Into(c) {
				if !J[C.Dom[f]][C.Pullback(S, f)] {
					return false // stability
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
					return false // transitivity
				}
			}
		}
	}
	return true
}

// Topologies returns all topologies on C. It runs through each choice of a
// set of sieves on each object that contains the maximal sieve.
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

// Atomic returns the sets of nonempty sieves. It is a topology exactly when
// C satisfies the condition on squares (see Square).
func (C *Cat) Atomic() Topology {
	J := make(Topology, C.Objects)
	for c := range J {
		J[c] = map[Sieve]bool{}
		for _, S := range C.Sieves(c) {
			if S != 0 {
				J[c][S] = true
			}
		}
	}
	return J
}

// Square reports whether each pair of arrows f and g with one codomain has
// arrows h and k with fh = gk.
func (C *Cat) Square() bool {
	for f := range C.Dom {
		for g := range C.Dom {
			if C.Cod[f] != C.Cod[g] {
				continue
			}
			found := false
			for _, h := range C.Into(C.Dom[f]) {
				for _, k := range C.Into(C.Dom[g]) {
					if C.Dom[h] == C.Dom[k] && C.Comp[f][h] == C.Comp[g][k] {
						found = true
					}
				}
			}
			if !found {
				return false
			}
		}
	}
	return true
}

// Op returns the opposite category: the arrow f goes from Cod[f] to Dom[f].
func Op(C *Cat) *Cat {
	m := C.Arrows()
	D := &Cat{Objects: C.Objects, Dom: C.Cod, Cod: C.Dom, Id: C.Id, Comp: make([][]int, m)}
	for f := 0; f < m; f++ {
		D.Comp[f] = make([]int, m)
		for g := 0; g < m; g++ {
			D.Comp[f][g] = C.Comp[g][f]
		}
	}
	return D
}

// Generated returns the smallest topology in which the sieves of gen cover:
// it adds sieves by the three axioms until no axiom adds one.
func (C *Cat) Generated(gen []map[Sieve]bool) Topology {
	J := make(Topology, C.Objects)
	for c := range J {
		J[c] = map[Sieve]bool{C.Max(c): true}
		for S := range gen[c] {
			J[c][S] = true
		}
	}
	for grew := true; grew; {
		grew = false
		for c := 0; c < C.Objects; c++ {
			for S := range J[c] {
				for _, f := range C.Into(c) {
					if T := C.Pullback(S, f); !J[C.Dom[f]][T] {
						J[C.Dom[f]][T], grew = true, true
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
						J[c][R], grew = true, true
						break
					}
				}
			}
		}
	}
	return J
}
