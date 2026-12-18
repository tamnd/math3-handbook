// Package functors computes with functors and natural transformations of
// finite categories, as in Chapter 2 of F6. A functor between two finite
// categories of the package fincat is given by where it sends each object
// and each morphism. The package checks the functor laws, lists the
// natural transformations between two functors, decides whether a functor
// is faithful or full by comparing hom-sets, and lists the natural
// transformations between two functors with values in finite sets.
package functors

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F6/fincat"
)

// Functor is a map from the finite category C to the finite category D:
// the object x goes to Ob[x] and the morphism f goes to Mor[f].
type Functor struct {
	C, D *fincat.Cat
	Ob   []int
	Mor  []int
}

// Check returns nil when F is a functor, and an error that names the
// first failure otherwise.
func (F *Functor) Check() error {
	C, D := F.C, F.D
	if len(F.Ob) != C.Objects || len(F.Mor) != C.Morphisms() {
		return fmt.Errorf("functors: the tables have the wrong sizes")
	}
	// region fcheck
	for f := range C.Src {
		if D.Src[F.Mor[f]] != F.Ob[C.Src[f]] || D.Tgt[F.Mor[f]] != F.Ob[C.Tgt[f]] {
			return fmt.Errorf("F(%s) does not go from F(source) to F(target)", C.Name(f))
		}
	}
	for x := 0; x < C.Objects; x++ {
		if F.Mor[C.Id[x]] != D.Id[F.Ob[x]] {
			return fmt.Errorf("F does not send the identity of %d to an identity", x)
		}
	}
	for g := range C.Src {
		for f := range C.Src {
			if gf := C.Comp[g][f]; gf != fincat.None && F.Mor[gf] != D.Comp[F.Mor[g]][F.Mor[f]] {
				return fmt.Errorf("F(%s ∘ %s) is not F(%s) ∘ F(%s)", C.Name(g), C.Name(f), C.Name(g), C.Name(f))
			}
		}
	}
	// endregion
	return nil
}

// Identity returns the identity functor of c.
func Identity(c *fincat.Cat) *Functor {
	F := &Functor{C: c, D: c, Ob: make([]int, c.Objects), Mor: make([]int, c.Morphisms())}
	for x := range F.Ob {
		F.Ob[x] = x
	}
	for f := range F.Mor {
		F.Mor[f] = f
	}
	return F
}

// Nats returns all natural transformations from F to G, two functors from
// C to D. A natural transformation is a list a with a[x] a morphism from
// F(x) to G(x) for each object x, such that G(f) ∘ a[x] = a[y] ∘ F(f) for
// each f: x → y.
func Nats(F, G *Functor) [][]int {
	C, D := F.C, F.D
	// region natural
	var out [][]int
	a := make([]int, C.Objects)
	var choose func(x int)
	choose = func(x int) {
		if x == C.Objects {
			for f := range C.Src {
				s, t := C.Src[f], C.Tgt[f]
				if D.Comp[G.Mor[f]][a[s]] != D.Comp[a[t]][F.Mor[f]] {
					return // the naturality square of f does not commute
				}
			}
			out = append(out, append([]int{}, a...))
			return
		}
		for _, m := range D.Hom(F.Ob[x], G.Ob[x]) {
			a[x] = m
			choose(x + 1)
		}
	}
	choose(0)
	// endregion
	return out
}

// FullFaithful reports whether F is faithful (injective on each hom-set)
// and whether it is full (surjective onto each hom-set of D between images).
func FullFaithful(F *Functor) (faithful, full bool) {
	C, D := F.C, F.D
	faithful, full = true, true
	// region faithful
	for x := 0; x < C.Objects; x++ {
		for y := 0; y < C.Objects; y++ {
			image := map[int]bool{}
			for _, f := range C.Hom(x, y) {
				if image[F.Mor[f]] {
					faithful = false // two morphisms x → y with the same image
				}
				image[F.Mor[f]] = true
			}
			if len(image) < len(D.Hom(F.Ob[x], F.Ob[y])) {
				full = false // a morphism F(x) → F(y) that is not an image
			}
		}
	}
	// endregion
	return faithful, full
}

// SetFunctor is a functor from the finite category C to finite sets: the
// object x goes to the set {0, ..., Size[x]-1}, and the morphism f goes to
// the function Map[f], with Map[f][i] the image of i.
type SetFunctor struct {
	C    *fincat.Cat
	Size []int
	Map  [][]int
}

// Check returns nil when F respects sources, targets, identities and
// composition.
func (F *SetFunctor) Check() error {
	C := F.C
	for f := range C.Src {
		if len(F.Map[f]) != F.Size[C.Src[f]] {
			return fmt.Errorf("F(%s) has the wrong domain", C.Name(f))
		}
		for _, v := range F.Map[f] {
			if v < 0 || v >= F.Size[C.Tgt[f]] {
				return fmt.Errorf("F(%s) leaves its target", C.Name(f))
			}
		}
	}
	for x := 0; x < C.Objects; x++ {
		for i, v := range F.Map[C.Id[x]] {
			if v != i {
				return fmt.Errorf("F sends the identity of %d to a map that is not the identity", x)
			}
		}
	}
	for g := range C.Src {
		for f := range C.Src {
			gf := C.Comp[g][f]
			if gf == fincat.None {
				continue
			}
			for i := range F.Map[f] {
				if F.Map[gf][i] != F.Map[g][F.Map[f][i]] {
					return fmt.Errorf("F(%s ∘ %s) is not F(%s) ∘ F(%s)", C.Name(g), C.Name(f), C.Name(g), C.Name(f))
				}
			}
		}
	}
	return nil
}

// SetNats returns the number of natural transformations from F to G, two
// functors from the same finite category to finite sets. It tries every
// family of maps a[x]: F(x) → G(x), one object at a time.
func SetNats(F, G *SetFunctor) int {
	C := F.C
	a := make([][]int, C.Objects)
	count := 0
	var choose func(x int)
	choose = func(x int) {
		if x == C.Objects {
			for f := range C.Src {
				s, t := C.Src[f], C.Tgt[f]
				for i := 0; i < F.Size[s]; i++ {
					if G.Map[f][a[s][i]] != a[t][F.Map[f][i]] {
						return
					}
				}
			}
			count++
			return
		}
		a[x] = make([]int, F.Size[x])
		var fill func(i int)
		fill = func(i int) {
			if i == F.Size[x] {
				choose(x + 1)
				return
			}
			for v := 0; v < G.Size[x]; v++ {
				a[x][i] = v
				fill(i + 1)
			}
		}
		fill(0)
	}
	choose(0)
	return count
}
