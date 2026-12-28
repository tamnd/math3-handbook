package fitting

import "github.com/tamnd/math3-handbook/examples/A3/perm"

// A Duad is a pair of two different points of 0..5, the smaller first.
type Duad [2]int

// A Syntheme is a pairing of the six points: three disjoint duads, sorted.
type Syntheme [3]Duad

func duad(a, b int) Duad { return Duad{min(a, b), max(a, b)} }

// region totals

// Synthemes lists the 15 pairings of the six points.
func Synthemes() (all []Syntheme) {
	for a := 1; a < 6; a++ {
		var rest []int
		for x := 1; x < 6; x++ {
			if x != a {
				rest = append(rest, x)
			}
		}
		for i := 1; i < 4; i++ {
			j, k := 1+i%3, 1+(i+1)%3
			all = append(all, Syntheme{{0, a}, duad(rest[0], rest[i]), duad(rest[j], rest[k])}.sorted())
		}
	}
	return all
}

// Totals lists the sets of five pairings that contain each of the 15 pairs
// exactly once. A total is given by the places of its pairings in the list.
func Totals() (totals [][]int) {
	all := Synthemes()
	var extend func(from int, chosen []int, used map[Duad]bool)
	extend = func(from int, chosen []int, used map[Duad]bool) {
		if len(chosen) == 5 {
			totals = append(totals, append([]int{}, chosen...))
			return
		}
		for i := from; i < len(all); i++ {
			s := all[i]
			if used[s[0]] || used[s[1]] || used[s[2]] {
				continue
			}
			used[s[0]], used[s[1]], used[s[2]] = true, true, true
			extend(i+1, append(chosen, i), used)
			used[s[0]], used[s[1]], used[s[2]] = false, false, false
		}
	}
	extend(0, nil, map[Duad]bool{})
	return totals
}

// OnTotals returns the permutation of the six totals that the permutation g
// of the six points gives.
func OnTotals(g perm.Perm) perm.Perm {
	all, totals := Synthemes(), Totals()
	place := map[Syntheme]int{}
	for i, s := range all {
		place[s] = i
	}
	owner := map[[2]int]int{} // two pairings of a total fix the total
	for t, total := range totals {
		for _, i := range total {
			for _, j := range total {
				owner[[2]int{i, j}] = t
			}
		}
	}
	image := func(i int) int {
		var s Syntheme
		for k, d := range all[i] {
			s[k] = duad(g[d[0]], g[d[1]])
		}
		return place[s.sorted()]
	}
	out := make(perm.Perm, 6)
	for t, total := range totals {
		out[t] = owner[[2]int{image(total[0]), image(total[1])}]
	}
	return out
}

// endregion

func (s Syntheme) sorted() Syntheme {
	for range 2 {
		for i := range 2 {
			if s[i][0] > s[i+1][0] {
				s[i], s[i+1] = s[i+1], s[i]
			}
		}
	}
	return s
}
