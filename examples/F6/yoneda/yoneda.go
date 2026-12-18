// Package yoneda computes with presheaves on finite categories, as in
// Chapter 4 of F6. A presheaf F on a finite category C of the package
// fincat sends each object x to the finite set {0, ..., Size[x]-1}, and each
// morphism f: x → y to a map F(f): F(y) → F(x), in the opposite direction.
// The package checks the laws of a presheaf, builds the representable
// presheaf Hom(−, x), lists the natural transformations between two
// presheaves by a search, builds the transformation that the Yoneda lemma
// gives for an element of F(x), and builds the category of elements of a
// presheaf.
package yoneda

import (
	"errors"
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F6/fincat"
)

// Presheaf is a functor from the opposite of the finite category C to
// finite sets. For a morphism f: x → y of C, Map[f] has Size[y] entries,
// and Map[f][i] is the image in F(x) of the element i of F(y).
type Presheaf struct {
	C    *fincat.Cat
	Size []int
	Map  [][]int
}

// Check returns nil when F is a presheaf, and an error that names the
// first failure otherwise.
func (F *Presheaf) Check() error {
	C := F.C
	if len(F.Size) != C.Objects || len(F.Map) != C.Morphisms() {
		return errors.New("yoneda: the tables have the wrong sizes")
	}
	// region presheaf
	for f := range C.Src { // F(f) goes from F(y) to F(x) for f: x → y
		x, y := C.Src[f], C.Tgt[f]
		if len(F.Map[f]) != F.Size[y] {
			return fmt.Errorf("yoneda: F(%s) does not start at F(%d)", C.Name(f), y)
		}
		for _, v := range F.Map[f] {
			if v < 0 || v >= F.Size[x] {
				return fmt.Errorf("yoneda: F(%s) does not land in F(%d)", C.Name(f), x)
			}
		}
	}
	for x := 0; x < C.Objects; x++ { // F(1_x) is the identity of F(x)
		for i, v := range F.Map[C.Id[x]] {
			if v != i {
				return fmt.Errorf("yoneda: F sends the identity of %d to a map that is not the identity", x)
			}
		}
	}
	for g := range C.Src { // F(g ∘ f) = F(f) ∘ F(g), in the reversed order
		for f := range C.Src {
			gf := C.Comp[g][f]
			if gf == fincat.None {
				continue
			}
			for i := range F.Map[g] {
				if F.Map[gf][i] != F.Map[f][F.Map[g][i]] {
					return fmt.Errorf("yoneda: F(%s ∘ %s) is not F(%s) ∘ F(%s)", C.Name(g), C.Name(f), C.Name(f), C.Name(g))
				}
			}
		}
	}
	// endregion
	return nil
}

// Representable returns the presheaf Hom(−, x). Its element i at y is the
// i-th morphism of C.Hom(y, x), and for f: y' → y the map F(f) sends h to
// h ∘ f.
func Representable(C *fincat.Cat, x int) *Presheaf {
	F := &Presheaf{C: C, Size: make([]int, C.Objects), Map: make([][]int, C.Morphisms())}
	index := make([]int, C.Morphisms()) // the place of a morphism h: y → x in Hom(y, x)
	for y := 0; y < C.Objects; y++ {
		hom := C.Hom(y, x)
		F.Size[y] = len(hom)
		for i, h := range hom {
			index[h] = i
		}
	}
	for f := range C.Src {
		F.Map[f] = make([]int, F.Size[C.Tgt[f]])
		for i, h := range C.Hom(C.Tgt[f], x) {
			F.Map[f][i] = index[C.Comp[h][f]]
		}
	}
	return F
}

// Nats returns all natural transformations from F to G, two presheaves on
// the same category. A transformation is a list a with a[x][i] the image
// in G(x) of the element i of F(x). It tries every family of maps.
func Nats(F, G *Presheaf) [][][]int {
	C := F.C
	a := make([][]int, C.Objects)
	for x := range a {
		a[x] = make([]int, F.Size[x])
	}
	var out [][][]int
	var choose func(x, i int)
	choose = func(x, i int) {
		if x == C.Objects {
			for f := range C.Src { // the square of f: y → z
				y, z := C.Src[f], C.Tgt[f]
				for j := 0; j < F.Size[z]; j++ {
					if a[y][F.Map[f][j]] != G.Map[f][a[z][j]] {
						return
					}
				}
			}
			b := make([][]int, C.Objects)
			for y := range a {
				b[y] = append([]int{}, a[y]...)
			}
			out = append(out, b)
			return
		}
		if i == F.Size[x] {
			choose(x+1, 0)
			return
		}
		for v := 0; v < G.Size[x]; v++ {
			a[x][i] = v
			choose(x, i+1)
		}
	}
	choose(0, 0)
	return out
}

// Yoneda returns the natural transformation from Hom(−, x) to F that the
// Yoneda lemma gives for the element e of F(x): its component at y sends
// the i-th morphism h of Hom(y, x) to F(h)(e).
func Yoneda(F *Presheaf, x, e int) [][]int {
	C := F.C
	alpha := make([][]int, C.Objects)
	// region yoneda
	for y := 0; y < C.Objects; y++ {
		alpha[y] = []int{}
		for _, h := range C.Hom(y, x) {
			alpha[y] = append(alpha[y], F.Map[h][e]) // h ↦ F(h)(e)
		}
	}
	// endregion
	return alpha
}

// Evaluate returns the element alpha_x(1_x) of F(x) for a natural
// transformation alpha from Hom(−, x) to F.
func Evaluate(C *fincat.Cat, alpha [][]int, x int) int {
	for i, h := range C.Hom(x, x) {
		if h == C.Id[x] {
			return alpha[x][i]
		}
	}
	panic("yoneda: no identity")
}

// Elements returns the category of elements of F and the pair (x, i) for
// each of its objects. A morphism from (y, j) to (x, i) is a morphism
// f: y → x of C with F(f)(i) = j, and it composes as in C.
func Elements(F *Presheaf) (*fincat.Cat, [][2]int) {
	C := F.C
	// region elements
	var objs [][2]int
	at := map[[2]int]int{} // the object (x, i) of the category of elements
	for x := 0; x < C.Objects; x++ {
		for i := 0; i < F.Size[x]; i++ {
			at[[2]int{x, i}] = len(objs)
			objs = append(objs, [2]int{x, i})
		}
	}
	E := &fincat.Cat{Objects: len(objs), Id: make([]int, len(objs))}
	mor := map[[2]int]int{} // the morphism over f with the target t
	var over []int          // the morphism of C under each morphism of E
	for t, o := range objs {
		for f := range C.Src {
			if C.Tgt[f] == o[0] { // f: y → x gives (y, F(f)(i)) → (x, i)
				mor[[2]int{f, t}] = len(E.Src)
				E.Src = append(E.Src, at[[2]int{C.Src[f], F.Map[f][o[1]]}])
				E.Tgt = append(E.Tgt, t)
				E.Names = append(E.Names, C.Name(f))
				over = append(over, f)
			}
		}
		E.Id[t] = mor[[2]int{C.Id[o[0]], t}]
	}
	m := len(E.Src)
	E.Comp = make([][]int, m)
	for g := 0; g < m; g++ {
		E.Comp[g] = make([]int, m)
		for f := 0; f < m; f++ {
			E.Comp[g][f] = fincat.None
			if E.Tgt[f] == E.Src[g] {
				E.Comp[g][f] = mor[[2]int{C.Comp[over[g]][over[f]], E.Tgt[g]}]
			}
		}
	}
	// endregion
	return E, objs
}

// Terminal returns the terminal objects of c: the objects t with exactly
// one morphism from each object.
func Terminal(c *fincat.Cat) []int {
	var out []int
	for t := 0; t < c.Objects; t++ {
		ok := true
		for y := 0; y < c.Objects && ok; y++ {
			ok = len(c.Hom(y, t)) == 1
		}
		if ok {
			out = append(out, t)
		}
	}
	return out
}

// Universal returns the universal elements of F: the pairs (x, e) for
// which the transformation Yoneda(F, x, e) is a bijection at every object.
func Universal(F *Presheaf) [][2]int {
	C := F.C
	var out [][2]int
	for x := 0; x < C.Objects; x++ {
		for e := 0; e < F.Size[x]; e++ {
			alpha := Yoneda(F, x, e)
			ok := true
			for y := 0; y < C.Objects && ok; y++ {
				seen := make([]bool, F.Size[y])
				for _, v := range alpha[y] {
					seen[v] = true
				}
				ok = len(alpha[y]) == F.Size[y]
				for _, s := range seen {
					ok = ok && s
				}
			}
			if ok {
				out = append(out, [2]int{x, e})
			}
		}
	}
	return out
}
