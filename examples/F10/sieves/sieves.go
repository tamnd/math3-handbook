// Package sieves computes the subobject classifier of a presheaf category
// on a finite category, as in Chapter 1 of F10.
//
// A finite category has the objects 0, ..., n-1 and the arrows
// 0, ..., m-1. The arrow f goes from Dom[f] to Cod[f]. For arrows f and g
// with Dom[f] = Cod[g], Comp[f][g] is the composite fg: first g, then f.
// This is the order of a right action: a presheaf P gives each element x of
// P(c) and each arrow f into c an element x·f, and x·(fg) = (x·f)·g.
//
// A sieve on c is a set of arrows into c that is closed under composition
// on the right. The package lists the sieves, builds the presheaf Ω of
// sieves, computes the classifying map of a subpresheaf, the Heyting
// operations on subpresheaves, and the natural transformations between two
// presheaves by a search.
package sieves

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
		return errors.New("sieves: more than 64 arrows")
	}
	for f := 0; f < m; f++ {
		for g := 0; g < m; g++ {
			fg := C.Comp[f][g]
			if (C.Dom[f] == C.Cod[g]) != (fg != None) {
				return fmt.Errorf("sieves: composite of %d and %d", f, g)
			}
			if fg != None && (C.Dom[fg] != C.Dom[g] || C.Cod[fg] != C.Cod[f]) {
				return fmt.Errorf("sieves: composite of %d and %d has the wrong ends", f, g)
			}
		}
		if C.Comp[C.Id[C.Cod[f]]][f] != f || C.Comp[f][C.Id[C.Dom[f]]] != f {
			return fmt.Errorf("sieves: identity law fails at %d", f)
		}
	}
	for f := 0; f < m; f++ {
		for g := 0; g < m; g++ {
			for h := 0; h < m; h++ {
				fg, gh := C.Comp[f][g], C.Comp[g][h]
				if fg != None && gh != None && C.Comp[fg][h] != C.Comp[f][gh] {
					return fmt.Errorf("sieves: associativity fails at %d, %d, %d", f, g, h)
				}
			}
		}
	}
	return nil
}

// Preorder returns the category of the preorder leq on {0, ..., n-1}: one
// arrow from a to b when leq(a, b).
func Preorder(n int, leq func(a, b int) bool) *Cat {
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

// Monoid returns the category with one object whose arrows are the
// elements of a monoid. table[f][g] is the product fg, and e is the unit.
func Monoid(table [][]int, e int) *Cat {
	m := len(table)
	C := &Cat{Objects: 1, Id: []int{e}, Dom: make([]int, m), Cod: make([]int, m), Comp: table}
	return C
}

// Graphs returns the category whose presheaves are directed graphs. Object
// 0 is V and object 1 is E. The arrows are 1_V, 1_E, s, t: V → E. A graph
// P has the vertices P(V), the edges P(E), and the edge x goes from x·s to
// x·t.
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

// Sieves lists the sieves on c, each as a bit mask of arrows.
func (C *Cat) Sieves(c int) []uint64 {
	var into []int
	for f := 0; f < C.Arrows(); f++ {
		if C.Cod[f] == c {
			into = append(into, f)
		}
	}
	var out []uint64
	for k := 0; k < 1<<len(into); k++ {
		var S uint64
		for i, f := range into {
			if k&(1<<i) != 0 {
				S |= 1 << f
			}
		}
		if C.IsSieve(c, S) {
			out = append(out, S)
		}
	}
	return out
}

// region sieves

// IsSieve reports whether the set S of arrows into c, as a bit mask, is
// closed under composition on the right.
func (C *Cat) IsSieve(c int, S uint64) bool {
	for f := 0; f < C.Arrows(); f++ {
		if S&(1<<f) == 0 {
			continue
		}
		if C.Cod[f] != c {
			return false
		}
		for g := 0; g < C.Arrows(); g++ {
			if fg := C.Comp[f][g]; fg != None && S&(1<<fg) == 0 {
				return false
			}
		}
	}
	return true
}

// Pull returns f*S = {g : fg ∈ S}, a sieve on the domain of f.
func (C *Cat) Pull(f int, S uint64) uint64 {
	var out uint64
	for g := 0; g < C.Arrows(); g++ {
		if fg := C.Comp[f][g]; fg != None && S&(1<<fg) != 0 {
			out |= 1 << g
		}
	}
	return out
}

// endregion

// Presheaf is a presheaf of finite sets on C. P(c) = {0, ..., Size[c]-1},
// and for an arrow f: b → c, Act[f][x] = x·f in P(b) for x in P(c).
type Presheaf struct {
	C    *Cat
	Size []int
	Act  [][]int
}

// Check returns nil when P is a presheaf.
func (P *Presheaf) Check() error {
	C := P.C
	for f := 0; f < C.Arrows(); f++ {
		if len(P.Act[f]) != P.Size[C.Cod[f]] {
			return fmt.Errorf("sieves: action of %d has the wrong size", f)
		}
		for x, y := range P.Act[f] {
			if y < 0 || y >= P.Size[C.Dom[f]] {
				return fmt.Errorf("sieves: action of %d leaves the set", f)
			}
			if f == C.Id[C.Cod[f]] && y != x {
				return errors.New("sieves: an identity acts as a map that is not the identity")
			}
		}
	}
	for f := 0; f < C.Arrows(); f++ {
		for g := 0; g < C.Arrows(); g++ {
			fg := C.Comp[f][g]
			if fg == None {
				continue
			}
			for x := range P.Act[f] {
				if P.Act[fg][x] != P.Act[g][P.Act[f][x]] {
					return fmt.Errorf("sieves: x·(fg) ≠ (x·f)·g for f = %d, g = %d", f, g)
				}
			}
		}
	}
	return nil
}

// Omega returns the presheaf of sieves, with the list of sieves at each
// object. The element i of Ω(c) is the sieve List[c][i], and the action of
// f is S ↦ f*S.
func Omega(C *Cat) (*Presheaf, [][]uint64) {
	list := make([][]uint64, C.Objects)
	index := make([]map[uint64]int, C.Objects)
	P := &Presheaf{C: C, Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for c := 0; c < C.Objects; c++ {
		list[c] = C.Sieves(c)
		P.Size[c] = len(list[c])
		index[c] = map[uint64]int{}
		for i, S := range list[c] {
			index[c][S] = i
		}
	}
	for f := 0; f < C.Arrows(); f++ {
		c, b := C.Cod[f], C.Dom[f]
		P.Act[f] = make([]int, P.Size[c])
		for i, S := range list[c] {
			P.Act[f][i] = index[b][C.Pull(f, S)]
		}
	}
	return P, list
}

// Top returns the maximal sieve on c, all arrows into c.
func (C *Cat) Top(c int) uint64 {
	var S uint64
	for f := 0; f < C.Arrows(); f++ {
		if C.Cod[f] == c {
			S |= 1 << f
		}
	}
	return S
}

// Sub is a subpresheaf A of P: In[c][x] reports whether x ∈ A(c).
type Sub [][]bool

// IsSub reports whether A is closed under the action of P.
func (P *Presheaf) IsSub(A Sub) bool {
	C := P.C
	for f := 0; f < C.Arrows(); f++ {
		for x, y := range P.Act[f] {
			if A[C.Cod[f]][x] && !A[C.Dom[f]][y] {
				return false
			}
		}
	}
	return true
}

// Subs lists all subpresheaves of P.
func (P *Presheaf) Subs() []Sub {
	total := 0
	for _, n := range P.Size {
		total += n
	}
	if total > 24 {
		panic("sieves: too many elements to list the subpresheaves")
	}
	var out []Sub
	for k := 0; k < 1<<total; k++ {
		A := make(Sub, len(P.Size))
		i := 0
		for c, n := range P.Size {
			A[c] = make([]bool, n)
			for x := 0; x < n; x++ {
				A[c][x] = k&(1<<i) != 0
				i++
			}
		}
		if P.IsSub(A) {
			out = append(out, A)
		}
	}
	return out
}

// region classify

// Classify returns χ_A, with χ_A(x) = {f : x·f ∈ A} for x in P(c), as a
// sieve on c for each element of each P(c).
func (P *Presheaf) Classify(A Sub) [][]uint64 {
	C := P.C
	chi := make([][]uint64, len(P.Size))
	for c, n := range P.Size {
		chi[c] = make([]uint64, n)
		for x := 0; x < n; x++ {
			for f := 0; f < C.Arrows(); f++ {
				if C.Cod[f] == c && A[C.Dom[f]][P.Act[f][x]] {
					chi[c][x] |= 1 << f
				}
			}
		}
	}
	return chi
}

// endregion

// Meet, Join, Implies and Not compute the Heyting operations on
// subpresheaves of P, stage by stage. x ∈ (A ⇒ B)(c) when x·f ∈ A gives
// x·f ∈ B for every arrow f into c, and ¬A = A ⇒ 0.
func (P *Presheaf) Meet(A, B Sub) Sub {
	return P.pointwise(A, B, func(a, b bool) bool { return a && b })
}

// Join is the union of A and B, stage by stage.
func (P *Presheaf) Join(A, B Sub) Sub {
	return P.pointwise(A, B, func(a, b bool) bool { return a || b })
}

// region heyting

// Implies is the Heyting implication A ⇒ B.
func (P *Presheaf) Implies(A, B Sub) Sub {
	C := P.C
	out := make(Sub, len(P.Size))
	for c, n := range P.Size {
		out[c] = make([]bool, n)
		for x := 0; x < n; x++ {
			ok := true
			for f := 0; f < C.Arrows(); f++ {
				if C.Cod[f] == c {
					y, b := P.Act[f][x], C.Dom[f]
					if A[b][y] && !B[b][y] {
						ok = false
					}
				}
			}
			out[c][x] = ok
		}
	}
	return out
}

// Not is the pseudo-complement ¬A = A ⇒ 0.
func (P *Presheaf) Not(A Sub) Sub { return P.Implies(A, P.Empty()) }

// endregion

func (P *Presheaf) pointwise(A, B Sub, op func(a, b bool) bool) Sub {
	out := make(Sub, len(P.Size))
	for c, n := range P.Size {
		out[c] = make([]bool, n)
		for x := 0; x < n; x++ {
			out[c][x] = op(A[c][x], B[c][x])
		}
	}
	return out
}

// Empty returns the empty subpresheaf, and All the whole of P.
func (P *Presheaf) Empty() Sub { return P.constant(false) }

// All returns P as a subpresheaf of itself.
func (P *Presheaf) All() Sub { return P.constant(true) }

func (P *Presheaf) constant(v bool) Sub {
	out := make(Sub, len(P.Size))
	for c, n := range P.Size {
		out[c] = make([]bool, n)
		for x := range out[c] {
			out[c][x] = v
		}
	}
	return out
}

// Leq reports whether A ⊆ B.
func Leq(A, B Sub) bool {
	for c := range A {
		for x := range A[c] {
			if A[c][x] && !B[c][x] {
				return false
			}
		}
	}
	return true
}

// Equal reports whether A = B.
func Equal(A, B Sub) bool { return Leq(A, B) && Leq(B, A) }

// Representable returns y(c) = Hom(−, c). The elements of y(c)(b) are the
// arrows b → c in increasing order, and Arrow[b][i] is the i-th of them.
func Representable(C *Cat, c int) (*Presheaf, [][]int) {
	arrow := make([][]int, C.Objects)
	pos := make([]int, C.Arrows())
	for f := 0; f < C.Arrows(); f++ {
		if C.Cod[f] == c {
			pos[f] = len(arrow[C.Dom[f]])
			arrow[C.Dom[f]] = append(arrow[C.Dom[f]], f)
		}
	}
	P := &Presheaf{C: C, Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for b := range arrow {
		P.Size[b] = len(arrow[b])
	}
	for g := 0; g < C.Arrows(); g++ {
		P.Act[g] = make([]int, P.Size[C.Cod[g]])
		for i, f := range arrow[C.Cod[g]] {
			P.Act[g][i] = pos[C.Comp[f][g]]
		}
	}
	return P, arrow
}

// Product returns P × Q. The pair (x, y) of P(c) × Q(c) is the element
// x·Q.Size[c] + y.
func Product(P, Q *Presheaf) *Presheaf {
	C := P.C
	R := &Presheaf{C: C, Size: make([]int, C.Objects), Act: make([][]int, C.Arrows())}
	for c := range R.Size {
		R.Size[c] = P.Size[c] * Q.Size[c]
	}
	for f := 0; f < C.Arrows(); f++ {
		c, b := C.Cod[f], C.Dom[f]
		R.Act[f] = make([]int, R.Size[c])
		for x := 0; x < P.Size[c]; x++ {
			for y := 0; y < Q.Size[c]; y++ {
				R.Act[f][x*Q.Size[c]+y] = P.Act[f][x]*Q.Size[b] + Q.Act[f][y]
			}
		}
	}
	return R
}

// Nat lists the natural transformations from P to Q. Each is given by its
// components: alpha[c][x] is the image of x ∈ P(c) in Q(c).
func Nat(P, Q *Presheaf) [][][]int {
	C := P.C
	type slot struct{ c, x int }
	var slots []slot
	for c, n := range P.Size {
		for x := 0; x < n; x++ {
			slots = append(slots, slot{c, x})
		}
	}
	alpha := make([][]int, C.Objects)
	for c := range alpha {
		alpha[c] = make([]int, P.Size[c])
		for x := range alpha[c] {
			alpha[c][x] = None
		}
	}
	// consistent checks the naturality squares whose two corners are set.
	consistent := func() bool {
		for f := 0; f < C.Arrows(); f++ {
			c, b := C.Cod[f], C.Dom[f]
			for x := 0; x < P.Size[c]; x++ {
				ax, axf := alpha[c][x], alpha[b][P.Act[f][x]]
				if ax != None && axf != None && Q.Act[f][ax] != axf {
					return false
				}
			}
		}
		return true
	}
	var out [][][]int
	var search func(i int)
	search = func(i int) {
		if i == len(slots) {
			cp := make([][]int, len(alpha))
			for c := range alpha {
				cp[c] = append([]int(nil), alpha[c]...)
			}
			out = append(out, cp)
			return
		}
		s := slots[i]
		for v := 0; v < Q.Size[s.c]; v++ {
			alpha[s.c][s.x] = v
			if consistent() {
				search(i + 1)
			}
		}
		alpha[s.c][s.x] = None
	}
	search(0)
	return out
}

// Exponential returns the sizes of Q^P(c) = Nat(y(c) × P, Q) at each c.
func Exponential(P, Q *Presheaf) []int {
	out := make([]int, P.C.Objects)
	for c := range out {
		yc, _ := Representable(P.C, c)
		out[c] = len(Nat(Product(yc, P), Q))
	}
	return out
}

// Count returns the number of elements of A.
func Count(A Sub) int {
	n := 0
	for c := range A {
		for _, v := range A[c] {
			if v {
				n++
			}
		}
	}
	return n
}

// Size returns the number of arrows in the sieve S.
func Size(S uint64) int { return bits.OnesCount64(S) }
