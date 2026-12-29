// Package quotients computes kernel pairs, quotients and presentations of
// finite presheaves, as in Chapter 4 of F10.
//
// A finite category has the objects 0, ..., n-1 and the arrows 0, ..., m-1.
// The arrow f goes from Dom[f] to Cod[f], and Comp[f][g] is the composite fg
// (first g, then f) when Dom[f] = Cod[g]. A presheaf P has the elements
// 0, ..., Size[c]-1 at the stage c, and Act[f][x] is x·f for x in
// P(Cod[f]). A map m of presheaves has the components m[c].
//
// In presheaves, limits and colimits are formed at each stage. So the kernel
// pair of a map and the quotient by an equivalence relation are formed with
// pairs and classes of elements, stage by stage. The package checks on
// examples that each equivalence relation is the kernel pair of its
// quotient, and that each presheaf is the quotient of a sum of
// representables by relations that are also a sum of representables.
package quotients

import "fmt"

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

// Presheaf is a presheaf of finite sets on a finite category.
type Presheaf struct {
	Size []int
	Act  [][]int
}

// Map is a map of presheaves: m[c][x] is the image of x in P(c).
type Map [][]int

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

// Graphs returns the category of Chapter 1 whose presheaves are the
// directed graphs: the objects V = 0 and E = 1, the identities 0 and 1, and
// the arrows s = 2 and t = 3 from V to E. For a graph X, X(V) is the set of
// vertices, X(E) the set of edges, and e·s and e·t are the ends of e.
func Graphs() *Cat {
	C := &Cat{Objects: 2, Dom: []int{0, 1, 0, 0}, Cod: []int{0, 1, 1, 1}, Id: []int{0, 1}}
	C.Comp = make([][]int, 4)
	for f := range C.Comp {
		C.Comp[f] = []int{None, None, None, None}
	}
	C.Comp[0][0], C.Comp[1][1] = 0, 1
	C.Comp[1][2], C.Comp[1][3] = 2, 3
	C.Comp[2][0], C.Comp[3][0] = 2, 3
	return C
}

// Graph returns the directed graph with the vertices 0, ..., nv-1 and the
// edges i from src[i] to tgt[i], as a presheaf on Graphs().
func Graph(nv int, src, tgt []int) Presheaf {
	id := func(n int) []int {
		out := make([]int, n)
		for i := range out {
			out[i] = i
		}
		return out
	}
	return Presheaf{Size: []int{nv, len(src)}, Act: [][]int{id(nv), id(len(src)), src, tgt}}
}

// CheckPresheaf returns nil when P is a presheaf on C.
func (C *Cat) CheckPresheaf(P Presheaf) error {
	for f := range C.Dom {
		if len(P.Act[f]) != P.Size[C.Cod[f]] {
			return fmt.Errorf("quotients: action of %d has the wrong length", f)
		}
		for x, y := range P.Act[f] {
			if y < 0 || y >= P.Size[C.Dom[f]] {
				return fmt.Errorf("quotients: %d·%d is out of range", x, f)
			}
		}
	}
	for c, id := range C.Id {
		for x := 0; x < P.Size[c]; x++ {
			if P.Act[id][x] != x {
				return fmt.Errorf("quotients: identity of %d moves %d", c, x)
			}
		}
	}
	for f := range C.Dom {
		for g := range C.Dom {
			if fg := C.Comp[f][g]; fg != None {
				for x := 0; x < P.Size[C.Cod[f]]; x++ {
					if P.Act[fg][x] != P.Act[g][P.Act[f][x]] {
						return fmt.Errorf("quotients: x·(fg) differs from (x·f)·g at %d, %d", f, g)
					}
				}
			}
		}
	}
	return nil
}

// CheckMap returns nil when m is a map of presheaves P -> Q:
// m(x·f) = m(x)·f for each arrow f and each x in P(Cod[f]).
func (C *Cat) CheckMap(P, Q Presheaf, m Map) error {
	for c := 0; c < C.Objects; c++ {
		if len(m[c]) != P.Size[c] {
			return fmt.Errorf("quotients: component %d has the wrong length", c)
		}
		for _, y := range m[c] {
			if y < 0 || y >= Q.Size[c] {
				return fmt.Errorf("quotients: component %d is out of range", c)
			}
		}
	}
	for f := range C.Dom {
		d, c := C.Dom[f], C.Cod[f]
		for x := 0; x < P.Size[c]; x++ {
			if m[d][P.Act[f][x]] != Q.Act[f][m[c][x]] {
				return fmt.Errorf("quotients: map is not natural at arrow %d", f)
			}
		}
	}
	return nil
}

// Compose returns the map m n, first n, then m.
func (C *Cat) Compose(m, n Map) Map {
	out := make(Map, C.Objects)
	for c := range out {
		out[c] = make([]int, len(n[c]))
		for x, y := range n[c] {
			out[c][x] = m[c][y]
		}
	}
	return out
}

// IsIso reports whether m is a bijection at each stage.
func (C *Cat) IsIso(P, Q Presheaf, m Map) bool {
	for c := 0; c < C.Objects; c++ {
		if P.Size[c] != Q.Size[c] {
			return false
		}
		seen := make([]bool, Q.Size[c])
		for _, y := range m[c] {
			if seen[y] {
				return false
			}
			seen[y] = true
		}
	}
	return true
}

// Representable returns y(c). The elements of y(c)(d) are the arrows d -> c
// in increasing order, and x·f = xf.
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

// Sum returns the coproduct of the presheaves Ps, formed at each stage, and
// the injections.
func (C *Cat) Sum(Ps []Presheaf) (Presheaf, []Map) {
	S := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	inj := make([]Map, len(Ps))
	for i, P := range Ps {
		inj[i] = make(Map, C.Objects)
		for c := range S.Size {
			for x := 0; x < P.Size[c]; x++ {
				inj[i][c] = append(inj[i][c], S.Size[c]+x)
			}
		}
		for f := range C.Dom {
			for _, y := range P.Act[f] {
				S.Act[f] = append(S.Act[f], inj[i][C.Dom[f]][y])
			}
		}
		for c := range S.Size {
			S.Size[c] += P.Size[c]
		}
	}
	for f := range S.Act {
		if S.Act[f] == nil {
			S.Act[f] = []int{}
		}
	}
	return S, inj
}
