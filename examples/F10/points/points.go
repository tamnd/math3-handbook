// Package points computes with the points of presheaf toposes on finite
// categories, as in Chapter 7 of F10.
//
// A finite category has the objects 0, ..., n-1 and the arrows
// 0, ..., m-1. The arrow f goes from Dom[f] to Cod[f], and Comp[f][g] is
// the composite fg: first g, then f. A point of the presheaf topos on C is
// a flat functor A from C to finite or infinite sets. The package works with
// functors to finite sets: A(c) is {0, ..., Size[c]-1}, and Map[f][a] is
// A(f)(a) for a in A(Dom[f]), so that A(fg) = A(f)A(g).
//
// The package tests the three filtering conditions, lists all functors with
// small values, tests whether a functor is a retract of a representable
// functor, computes the tensor product of a presheaf with a functor, and
// computes the realization of a finite graph.
package points

import (
	"errors"
	"fmt"
)

// None marks a composite that is not defined.
const None = -1

// Cat is a finite category.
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
	for f := 0; f < m; f++ {
		for g := 0; g < m; g++ {
			fg := C.Comp[f][g]
			if (C.Dom[f] == C.Cod[g]) != (fg != None) {
				return fmt.Errorf("points: composite of %d and %d", f, g)
			}
			if fg != None && (C.Dom[fg] != C.Dom[g] || C.Cod[fg] != C.Cod[f]) {
				return fmt.Errorf("points: composite of %d and %d has the wrong ends", f, g)
			}
		}
		if C.Comp[C.Id[C.Cod[f]]][f] != f || C.Comp[f][C.Id[C.Dom[f]]] != f {
			return fmt.Errorf("points: identity law fails at %d", f)
		}
	}
	for f := 0; f < m; f++ {
		for g := 0; g < m; g++ {
			for h := 0; h < m; h++ {
				fg, gh := C.Comp[f][g], C.Comp[g][h]
				if fg != None && gh != None && C.Comp[fg][h] != C.Comp[f][gh] {
					return fmt.Errorf("points: associativity fails at %d, %d, %d", f, g, h)
				}
			}
		}
	}
	return nil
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
	return &Cat{Objects: 1, Id: []int{e}, Dom: make([]int, k), Cod: make([]int, k), Comp: table}
}

// Graphs returns the category G of Chapter 1: the objects V = 0 and E = 1,
// the identities 0 and 1, and the arrows s = 2 and t = 3 from V to E.
func Graphs() *Cat {
	n := None
	return &Cat{
		Objects: 2,
		Dom:     []int{0, 1, 0, 0},
		Cod:     []int{0, 1, 1, 1},
		Id:      []int{0, 1},
		Comp: [][]int{
			{0, n, n, n},
			{n, 1, 2, 3},
			{2, n, n, n},
			{3, n, n, n},
		},
	}
}

// Functor is a functor from a finite category to finite sets.
type Functor struct {
	Size []int
	Map  [][]int
}

// CheckFunctor returns nil when A is a functor on C.
func (C *Cat) CheckFunctor(A Functor) error {
	for f := range C.Dom {
		if len(A.Map[f]) != A.Size[C.Dom[f]] {
			return fmt.Errorf("points: map of %d has the wrong length", f)
		}
		for _, b := range A.Map[f] {
			if b < 0 || b >= A.Size[C.Cod[f]] {
				return fmt.Errorf("points: map of %d leaves its codomain", f)
			}
		}
	}
	for c, id := range C.Id {
		for a := 0; a < A.Size[c]; a++ {
			if A.Map[id][a] != a {
				return fmt.Errorf("points: identity of %d moves %d", c, a)
			}
		}
	}
	for f := range C.Dom {
		for g := range C.Dom {
			fg := C.Comp[f][g]
			if fg == None {
				continue
			}
			for a := 0; a < A.Size[C.Dom[g]]; a++ {
				if A.Map[fg][a] != A.Map[f][A.Map[g][a]] {
					return fmt.Errorf("points: A(fg) differs from A(f)A(g) at %d, %d", f, g)
				}
			}
		}
	}
	return nil
}

// Representable returns the functor C(c, -). The elements of C(c, d) are
// the arrows c -> d in increasing order, and A(f)(x) = fx.
func (C *Cat) Representable(c int) Functor {
	A := Functor{Size: make([]int, C.Objects), Map: make([][]int, C.Arrows())}
	pos := make([]int, C.Arrows())
	elems := make([][]int, C.Objects)
	for x := range C.Dom {
		if C.Dom[x] == c {
			d := C.Cod[x]
			pos[x] = len(elems[d])
			elems[d] = append(elems[d], x)
		}
	}
	for d := range elems {
		A.Size[d] = len(elems[d])
	}
	for f := range C.Dom {
		A.Map[f] = []int{}
		for _, x := range elems[C.Dom[f]] {
			A.Map[f] = append(A.Map[f], pos[C.Comp[f][x]])
		}
	}
	return A
}

// region filtering

// Filtering returns nil when the category of elements of A is cofiltered:
// (F1) some A(c) is not empty; (F2) two elements a of A(c) and a2 of A(c2)
// come from one element b of A(e) along arrows u: e -> c and u2: e -> c2;
// (F3) when f, g: c -> d are parallel and A(f)a = A(g)a, there are h: e -> c
// with fh = gh and b in A(e) with A(h)b = a. These are the conditions of
// Section 7.4 for the topos of sets.
func (C *Cat) Filtering(A Functor) error {
	nonempty := false
	for _, s := range A.Size {
		nonempty = nonempty || s > 0
	}
	if !nonempty {
		return errors.New("points: (F1) fails, all values are empty")
	}
	m := C.Arrows()
	for c := 0; c < C.Objects; c++ {
		for c2 := 0; c2 < C.Objects; c2++ {
			for a := 0; a < A.Size[c]; a++ {
				for a2 := 0; a2 < A.Size[c2]; a2++ {
					if !C.cone(A, c, a, c2, a2) {
						return fmt.Errorf("points: (F2) fails at %d in A(%d) and %d in A(%d)", a, c, a2, c2)
					}
				}
			}
		}
	}
	for f := 0; f < m; f++ {
		for g := 0; g < m; g++ {
			if f == g || C.Dom[f] != C.Dom[g] || C.Cod[f] != C.Cod[g] {
				continue
			}
			for a := 0; a < A.Size[C.Dom[f]]; a++ {
				if A.Map[f][a] == A.Map[g][a] && !C.fork(A, f, g, a) {
					return fmt.Errorf("points: (F3) fails at arrows %d, %d and element %d", f, g, a)
				}
			}
		}
	}
	return nil
}

// endregion

// cone reports whether a in A(c) and a2 in A(c2) come from one element.
func (C *Cat) cone(A Functor, c, a, c2, a2 int) bool {
	for u := range C.Dom {
		for u2 := range C.Dom {
			if C.Cod[u] != c || C.Cod[u2] != c2 || C.Dom[u] != C.Dom[u2] {
				continue
			}
			for b := 0; b < A.Size[C.Dom[u]]; b++ {
				if A.Map[u][b] == a && A.Map[u2][b] == a2 {
					return true
				}
			}
		}
	}
	return false
}

// fork reports whether some h with fh = gh carries an element onto a.
func (C *Cat) fork(A Functor, f, g, a int) bool {
	for h := range C.Dom {
		if C.Cod[h] != C.Dom[f] || C.Comp[f][h] != C.Comp[g][h] {
			continue
		}
		for b := 0; b < A.Size[C.Dom[h]]; b++ {
			if A.Map[h][b] == a {
				return true
			}
		}
	}
	return false
}

// Functors calls visit on each functor A on C with Size[c] <= k for all c.
// It assigns the maps arrow by arrow and drops a partial assignment as soon
// as an identity or a composite of assigned arrows fails.
func (C *Cat) Functors(k int, visit func(Functor)) {
	n, m := C.Objects, C.Arrows()
	size := make([]int, n)
	var sizes func(c int)
	var maps func(f int, A Functor)
	maps = func(f int, A Functor) {
		if f == m {
			B := Functor{Size: append([]int(nil), A.Size...), Map: make([][]int, m)}
			for i := range A.Map {
				B.Map[i] = append([]int{}, A.Map[i]...)
			}
			visit(B)
			return
		}
		from, to := A.Size[C.Dom[f]], A.Size[C.Cod[f]]
		cur := make([]int, from)
		var fill func(i int)
		fill = func(i int) {
			if i == from {
				A.Map[f] = cur
				if C.consistent(A, f) {
					maps(f+1, A)
				}
				return
			}
			for v := 0; v < to; v++ {
				cur[i] = v
				fill(i + 1)
			}
		}
		fill(0)
	}
	sizes = func(c int) {
		if c == n {
			maps(0, Functor{Size: size, Map: make([][]int, m)})
			return
		}
		for s := 0; s <= k; s++ {
			size[c] = s
			sizes(c + 1)
		}
	}
	sizes(0)
}

// consistent checks the laws that involve only the arrows 0, ..., last.
func (C *Cat) consistent(A Functor, last int) bool {
	for c, id := range C.Id {
		if id <= last {
			for a := 0; a < A.Size[c]; a++ {
				if A.Map[id][a] != a {
					return false
				}
			}
		}
	}
	for f := 0; f <= last; f++ {
		for g := 0; g <= last; g++ {
			fg := C.Comp[f][g]
			if fg == None || fg > last {
				continue
			}
			for a := 0; a < A.Size[C.Dom[g]]; a++ {
				if A.Map[fg][a] != A.Map[f][A.Map[g][a]] {
					return false
				}
			}
		}
	}
	return true
}

// elem is an element x of A(d).
type elem struct{ d, x int }

// RetractOf returns an object c for which A is a retract of C(c, -), or
// None. By the Yoneda lemma a map C(c, -) -> A is an element a of A(c); the
// search looks for a natural map s: A -> C(c, -) with A(s(x))a = x for all
// elements x, which makes A a retract of C(c, -).
func (C *Cat) RetractOf(A Functor) int {
	var elems []elem
	for d := 0; d < C.Objects; d++ {
		for x := 0; x < A.Size[d]; x++ {
			elems = append(elems, elem{d, x})
		}
	}
	for c := 0; c < C.Objects; c++ {
		for a := 0; a < A.Size[c]; a++ {
			s := map[elem]int{}
			var search func(i int) bool
			search = func(i int) bool {
				if i == len(elems) {
					return C.natural(A, c, s)
				}
				e := elems[i]
				for u := range C.Dom {
					if C.Dom[u] == c && C.Cod[u] == e.d && A.Map[u][a] == e.x {
						s[e] = u
						if search(i + 1) {
							return true
						}
					}
				}
				delete(s, e)
				return false
			}
			if search(0) {
				return c
			}
		}
	}
	return None
}

// natural checks that s(A(f)x) = f s(x) for all arrows f and elements x.
func (C *Cat) natural(A Functor, c int, s map[elem]int) bool {
	for f := range C.Dom {
		d := C.Dom[f]
		for x := 0; x < A.Size[d]; x++ {
			lhs := s[elem{C.Cod[f], A.Map[f][x]}]
			rhs := C.Comp[f][s[elem{d, x}]]
			if lhs != rhs {
				return false
			}
		}
	}
	return true
}

// Presheaf is a presheaf of finite sets: P(c) is {0, ..., Size[c]-1}, and
// Act[f][x] is x·f for x in P(Cod[f]).
type Presheaf struct {
	Size []int
	Act  [][]int
}

// Tensor returns the number of elements of the set P ⊗ A: the pairs (x, a)
// with x in P(c) and a in A(c), modulo (x, A(f)a) ~ (x·f, a) for f: d -> c,
// x in P(c) and a in A(d).
func (C *Cat) Tensor(P Presheaf, A Functor) int {
	index := map[[3]int]int{}
	var parent []int
	for c := 0; c < C.Objects; c++ {
		for x := 0; x < P.Size[c]; x++ {
			for a := 0; a < A.Size[c]; a++ {
				index[[3]int{c, x, a}] = len(parent)
				parent = append(parent, len(parent))
			}
		}
	}
	var find func(i int) int
	find = func(i int) int {
		for parent[i] != i {
			parent[i] = parent[parent[i]]
			i = parent[i]
		}
		return i
	}
	classes := len(parent)
	for f := range C.Dom {
		c, d := C.Cod[f], C.Dom[f]
		for x := 0; x < P.Size[c]; x++ {
			for a := 0; a < A.Size[d]; a++ {
				i := find(index[[3]int{c, x, A.Map[f][a]}])
				j := find(index[[3]int{d, P.Act[f][x], a}])
				if i != j {
					parent[i] = j
					classes--
				}
			}
		}
	}
	return classes
}

// Graph is a finite graph: the vertices 0, ..., V-1 and the edges
// 0, ..., len(Src)-1, where edge e runs from Src[e] to Tgt[e]. As a presheaf
// on G it has X(V) = vertices, X(E) = edges, e·s = Src[e] and e·t = Tgt[e].
type Graph struct {
	V        int
	Src, Tgt []int
}

// Realization describes the space X ⊗ R, where R sends V to a point and E to
// the interval [0, 1], with s and t the two ends. The space has one point
// for each vertex and one open interval for each edge. Its number of path
// components is the number of components of the graph, and its first Betti
// number, the number of independent loops, is E - V + components.
type Realization struct {
	Vertices, Edges, Components, Loops int
}

// region realize

// Realize computes the realization of X with a union-find on the vertices:
// the colimit glues the end 0 of edge e to Src[e] and the end 1 to Tgt[e].
func Realize(X Graph) Realization {
	parent := make([]int, X.V)
	for v := range parent {
		parent[v] = v
	}
	var find func(v int) int
	find = func(v int) int {
		for parent[v] != v {
			parent[v] = parent[parent[v]]
			v = parent[v]
		}
		return v
	}
	comps := X.V
	for e := range X.Src {
		a, b := find(X.Src[e]), find(X.Tgt[e])
		if a != b {
			parent[a] = b
			comps--
		}
	}
	E := len(X.Src)
	return Realization{Vertices: X.V, Edges: E, Components: comps, Loops: E - X.V + comps}
}

// endregion

// GraphPresheaf returns X as a presheaf on the category of Graphs.
func GraphPresheaf(X Graph) Presheaf {
	src := append([]int{}, X.Src...)
	tgt := append([]int{}, X.Tgt...)
	idV := make([]int, X.V)
	for v := range idV {
		idV[v] = v
	}
	idE := make([]int, len(X.Src))
	for e := range idE {
		idE[e] = e
	}
	return Presheaf{Size: []int{X.V, len(X.Src)}, Act: [][]int{idV, idE, src, tgt}}
}
