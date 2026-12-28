package cfsg

import "github.com/tamnd/math3-handbook/examples/A3/perm"

// Elements returns all elements of the group that gens generate. Use it only
// for small groups.
func Elements(gens []perm.Perm) []perm.Perm {
	list := []perm.Perm{perm.Identity(len(gens[0]))}
	seen := map[string]bool{list[0].Key(): true}
	for i := 0; i < len(list); i++ {
		for _, s := range gens {
			if g := perm.Mul(s, list[i]); !seen[g.Key()] {
				seen[g.Key()] = true
				list = append(list, g)
			}
		}
	}
	return list
}

// Involutions returns the elements of order 2 in the list.
func Involutions(list []perm.Perm) (us []perm.Perm) {
	for _, u := range list {
		if u.Order() == 2 {
			us = append(us, u)
		}
	}
	return us
}

// Pairs counts the pairs (u, v) of involutions by the order of uv.
func Pairs(us []perm.Perm) map[int]int {
	count := map[int]int{}
	// region pairs
	for _, u := range us {
		for _, v := range us {
			count[perm.Mul(u, v).Order()]++
		}
	}
	// endregion
	return count
}
