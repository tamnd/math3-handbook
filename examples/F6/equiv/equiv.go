// Package equiv computes with equivalences of finite categories, as in
// Chapter 3 of F6. It sorts the objects of a finite category into classes
// of isomorphic objects, builds a skeleton (the full subcategory on one
// object of each class), decides whether a functor is fully faithful and
// essentially surjective, builds the category of the finite sets
// {0, ..., n-1} with n <= k and all maps, and computes the inverse image
// map of a map of finite sets on subsets written as bit masks.
package equiv

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F6/fincat"
	"github.com/tamnd/math3-handbook/examples/F6/functors"
)

// Classes returns the classes of isomorphic objects of c, each in
// increasing order, ordered by their first object.
func Classes(c *fincat.Cat) [][]int {
	class := make([]int, c.Objects)
	for x := range class {
		class[x] = -1
	}
	var out [][]int
	for x := 0; x < c.Objects; x++ {
		if class[x] >= 0 {
			continue
		}
		class[x] = len(out)
		members := []int{x}
		for y := x + 1; y < c.Objects; y++ {
			for _, f := range c.Hom(x, y) {
				if _, ok := c.Inverse(f); ok {
					class[y] = class[x]
					members = append(members, y)
					break
				}
			}
		}
		out = append(out, members)
	}
	return out
}

// Skeleton returns the full subcategory of c on the first object of each
// class of isomorphic objects, and the inclusion functor into c.
func Skeleton(c *fincat.Cat) (*fincat.Cat, *functors.Functor) {
	// region skeleton
	var reps []int // the chosen object of each class
	for _, cl := range Classes(c) {
		reps = append(reps, cl[0])
	}
	where := map[int]int{} // object of c -> object of the skeleton
	for i, x := range reps {
		where[x] = i
	}
	s := &fincat.Cat{Objects: len(reps), Id: make([]int, len(reps))}
	var keep []int         // morphism of the skeleton -> morphism of c
	index := map[int]int{} // morphism of c -> morphism of the skeleton
	for f := 0; f < c.Morphisms(); f++ {
		x, okx := where[c.Src[f]]
		y, oky := where[c.Tgt[f]]
		if okx && oky { // full: every morphism between chosen objects
			index[f] = len(keep)
			keep = append(keep, f)
			s.Src = append(s.Src, x)
			s.Tgt = append(s.Tgt, y)
			s.Names = append(s.Names, c.Name(f))
		}
	}
	for i, x := range reps {
		s.Id[i] = index[c.Id[x]]
	}
	s.Comp = make([][]int, len(keep))
	for g := range keep {
		s.Comp[g] = make([]int, len(keep))
		for f := range keep {
			s.Comp[g][f] = fincat.None
			if s.Tgt[f] == s.Src[g] {
				s.Comp[g][f] = index[c.Comp[keep[g]][keep[f]]]
			}
		}
	}
	// endregion
	return s, &functors.Functor{C: s, D: c, Ob: reps, Mor: keep}
}

// IsEquivalence reports whether F is fully faithful and whether it is
// essentially surjective: each object of D is isomorphic to an image F(x).
func IsEquivalence(F *functors.Functor) (fullyFaithful, essSurj bool) {
	// region check
	faithful, full := functors.FullFaithful(F)
	fullyFaithful = faithful && full
	essSurj = true
	for y := 0; y < F.D.Objects; y++ {
		hit := false
		for x := 0; x < F.C.Objects && !hit; x++ {
			for _, f := range F.D.Hom(F.Ob[x], y) {
				if _, ok := F.D.Inverse(f); ok {
					hit = true // F(x) ≅ y
					break
				}
			}
		}
		if !hit {
			essSurj = false
		}
	}
	// endregion
	return fullyFaithful, essSurj
}

// FinSets returns the category with objects 0, ..., k, where n stands for
// the set {0, ..., n-1}, and all maps between these sets as morphisms. A
// map from m to n is the slice of its m values.
func FinSets(k int) (*fincat.Cat, [][]int) {
	c := &fincat.Cat{Objects: k + 1, Id: make([]int, k+1)}
	var maps [][]int
	index := map[string]int{}
	key := func(m, n int, v []int) string { return fmt.Sprint(m, n, v) }
	for m := 0; m <= k; m++ {
		for n := 0; n <= k; n++ {
			if m > 0 && n == 0 {
				continue // there is no map from a nonempty set to the empty set
			}
			v := make([]int, m)
			for {
				index[key(m, n, v)] = len(maps)
				maps = append(maps, append([]int{}, v...))
				c.Src = append(c.Src, m)
				c.Tgt = append(c.Tgt, n)
				// the next map in the order of the values, as a number in base n
				i := m - 1
				for i >= 0 && v[i] == n-1 {
					v[i] = 0
					i--
				}
				if i < 0 {
					break
				}
				v[i]++
			}
		}
	}
	for n := 0; n <= k; n++ {
		id := make([]int, n)
		for i := range id {
			id[i] = i
		}
		c.Id[n] = index[key(n, n, id)]
	}
	c.Comp = make([][]int, len(maps))
	for g := range maps {
		c.Comp[g] = make([]int, len(maps))
		for f := range maps {
			c.Comp[g][f] = fincat.None
			if c.Tgt[f] == c.Src[g] {
				gf := make([]int, len(maps[f]))
				for i, v := range maps[f] {
					gf[i] = maps[g][v]
				}
				c.Comp[g][f] = index[key(c.Src[f], c.Tgt[g], gf)]
			}
		}
	}
	return c, maps
}

// InverseImage returns the map S ↦ f^{-1}(S) from the subsets of
// {0, ..., n-1} to the subsets of {0, ..., m-1}, for f from m = len(f) to
// n. A subset is a bit mask: bit i is set when i is in the subset.
func InverseImage(f []int, n int) []int {
	// region boolean
	out := make([]int, 1<<n)
	for S := range out {
		for i, v := range f {
			if S&(1<<v) != 0 {
				out[S] |= 1 << i // i is in f^{-1}(S) when f(i) is in S
			}
		}
	}
	// endregion
	return out
}
