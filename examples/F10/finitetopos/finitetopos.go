// Package finitetopos computes power objects, exponentials, colimits, slices,
// truth values and numbers in small examples of elementary toposes, as in
// Chapter 5 of F10.
//
// A finite category has the objects 0, ..., n-1 and the arrows 0, ..., m-1.
// The arrow f goes from Dom[f] to Cod[f], and Comp[f][g] is the composite fg
// (first g, then f) when Dom[f] = Cod[g]. A presheaf P has the elements
// 0, ..., Size[c]-1 at the stage c, and Act[f][x] is x·f for x in
// P(Cod[f]).
//
// The package counts subpresheaves by a search over all sets of elements, so
// it suits only presheaves with at most about twenty elements. Finite sets
// are lists of the numbers 0, ..., n-1, and a function is a list of values.
package finitetopos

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

// Graphs returns the category whose presheaves are the directed graphs: the
// objects V = 0 and E = 1, the identities 0 and 1, and the arrows s = 2 and
// t = 3 from V to E. For a graph X, e·s and e·t are the ends of the edge e.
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

// Graph returns the graph with the vertices 0, ..., nv-1 and the edges i
// from src[i] to tgt[i].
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

// Into returns the arrows with codomain c, in increasing order.
func (C *Cat) Into(c int) []int {
	var out []int
	for f, d := range C.Cod {
		if d == c {
			out = append(out, f)
		}
	}
	return out
}

// Representable returns y(c). The elements of y(c)(d) are the arrows d -> c
// in increasing order, and x·f = xf.
func (C *Cat) Representable(c int) Presheaf {
	P := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, len(C.Dom))}
	pos := make([]int, len(C.Dom))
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

// Product returns P × Q, formed at each stage. The pair (x, y) at the stage
// c is the element x·Q.Size[c] + y.
func (C *Cat) Product(P, Q Presheaf) Presheaf {
	R := Presheaf{Size: make([]int, C.Objects), Act: make([][]int, len(C.Dom))}
	for c := range R.Size {
		R.Size[c] = P.Size[c] * Q.Size[c]
	}
	for f := range C.Dom {
		c, d := C.Cod[f], C.Dom[f]
		R.Act[f] = make([]int, R.Size[c])
		for x := 0; x < P.Size[c]; x++ {
			for y := 0; y < Q.Size[c]; y++ {
				R.Act[f][x*Q.Size[c]+y] = P.Act[f][x]*Q.Size[d] + Q.Act[f][y]
			}
		}
	}
	return R
}

// Subpresheaves returns the subpresheaves of P. Each one is a list, for each
// stage, of the elements that it contains.
func (C *Cat) Subpresheaves(P Presheaf) [][][]int {
	var stage, elem []int
	for c, n := range P.Size {
		for x := 0; x < n; x++ {
			stage, elem = append(stage, c), append(elem, x)
		}
	}
	index := func(c, x int) int {
		i := 0
		for d := 0; d < c; d++ {
			i += P.Size[d]
		}
		return i + x
	}
	var out [][][]int
	for mask := 0; mask < 1<<len(stage); mask++ {
		closed := true
		for i := range stage {
			if mask>>i&1 == 0 {
				continue
			}
			for f := range C.Dom {
				if C.Cod[f] == stage[i] && mask>>index(C.Dom[f], P.Act[f][elem[i]])&1 == 0 {
					closed = false
				}
			}
		}
		if !closed {
			continue
		}
		A := make([][]int, C.Objects)
		for i := range stage {
			if mask>>i&1 == 1 {
				A[stage[i]] = append(A[stage[i]], elem[i])
			}
		}
		out = append(out, A)
	}
	return out
}

// PowerSizes returns the sizes of the stages of the power object PX, where
// PX(c) is the set of subpresheaves of y(c) × X.
func (C *Cat) PowerSizes(X Presheaf) []int {
	out := make([]int, C.Objects)
	for c := range out {
		out[c] = len(C.Subpresheaves(C.Product(C.Representable(c), X)))
	}
	return out
}
