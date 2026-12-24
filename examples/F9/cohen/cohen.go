// Package cohen belongs to Chapter 6 of F9. It searches finite families of finite sets for a Δ-system,
// and it counts the finite conditions that decide that two new reals are different.
package cohen

import (
	"math/big"
	"math/bits"
)

// Set is a set of points among 0, 1, ..., 63. The point i belongs to the set if bit i is 1.
type Set uint64

// Of returns the set of the given points.
func Of(points ...int) Set {
	var s Set
	for _, p := range points {
		s |= 1 << p
	}
	return s
}

// Size returns the number of points of the set.
func (s Set) Size() int { return bits.OnesCount64(uint64(s)) }

// region: delta

// Delta looks for k members of the family that form a Δ-system. The members of the family must be
// pairwise different, and k is at least 2. It returns the members and true, or nil and false.
func Delta(family []Set, k int) ([]Set, bool) {
	for i, a := range family {
		for _, b := range family[i+1:] {
			root := a & b
			var with []Set
			for _, s := range family {
				if s&root == root {
					with = append(with, s)
				}
			}
			if found, ok := petals(with, root, root, k); ok {
				return found, true
			}
		}
	}
	return nil, false
}

// petals picks k sets from the list whose rests outside the root are pairwise disjoint.
// The set used contains the root and all points of the sets that are already picked.
func petals(list []Set, root, used Set, k int) ([]Set, bool) {
	if k == 0 {
		return nil, true
	}
	for i, s := range list {
		if s&used != root {
			continue
		}
		if rest, ok := petals(list[i+1:], root, used|s, k-1); ok {
			return append(rest, s), true
		}
	}
	return nil, false
}

// endregion: delta

// Triangles returns the six pairs that form two disjoint triangles.
func Triangles() []Set {
	return []Set{Of(0, 1), Of(0, 2), Of(1, 2), Of(3, 4), Of(3, 5), Of(4, 5)}
}

// region: twenty

// Twenty returns 20 triples on 12 points without a Δ-system of three members. The ten triples on
// the points 0 to 5 contain each pair of these points twice, and any two of them meet.
func Twenty() []Set {
	block := []Set{
		Of(0, 1, 2), Of(0, 1, 3), Of(0, 2, 4), Of(0, 3, 5), Of(0, 4, 5),
		Of(1, 2, 5), Of(1, 3, 4), Of(1, 4, 5), Of(2, 3, 4), Of(2, 3, 5),
	}
	family := append([]Set{}, block...)
	for _, s := range block {
		family = append(family, s<<6)
	}
	return family
}

// endregion: twenty

// Subsets returns all subsets with size elements of the set of the points 0, ..., points-1.
func Subsets(points, size int) []Set {
	var list []Set
	for s := Set(0); s < 1<<points; s++ {
		if s.Size() == size {
			list = append(list, s)
		}
	}
	return list
}

// Largest returns a largest family of sets with size elements on the given number of points that has
// no Δ-system of three members. It goes through all families, and it stops a branch that cannot win.
func Largest(points, size int) []Set {
	all := Subsets(points, size)
	var best []Set
	var grow func(family []Set, next int)
	grow = func(family []Set, next int) {
		if len(family) > len(best) {
			best = append([]Set{}, family...)
		}
		for i := next; i < len(all) && len(family)+len(all)-i > len(best); i++ {
			if fits(family, all[i]) {
				grow(append(family, all[i]), i+1)
			}
		}
	}
	grow(nil, 0)
	return best
}

// fits reports whether the new set forms no Δ-system with two members of the family.
func fits(family []Set, s Set) bool {
	for i, a := range family {
		for _, b := range family[i+1:] {
			if r := a & b; a&s == r && b&s == r {
				return false
			}
		}
	}
	return true
}

// FreePairFamilies returns the number of families of n different pairs without a Δ-system of three
// members that the search meets. The pairs (a, b) with a < b come in increasing order, first by a and
// then by b, and a pair may use the points that occur already and the next new points. Number the points
// of a graph by a breadth-first search, one component after the other. Then its edges come in this way.
// So each family of n pairs, on any set of points, has a copy among those that the search can reach.
func FreePairFamilies(n int) int {
	var grow func(family []Set, points, lastA, lastB int) int
	grow = func(family []Set, points, lastA, lastB int) int {
		if len(family) == n {
			return 1
		}
		total := 0
		for a := lastA; a <= points; a++ {
			for b := a + 1; b <= max(points, a+1); b++ {
				if a == lastA && b <= lastB {
					continue
				}
				if s := Of(a, b); fits(family, s) {
					total += grow(append(family, s), max(points, b+1), a, b)
				}
			}
		}
		return total
	}
	return grow(nil, 0, 0, 0)
}

func contains(family []Set, s Set) bool {
	for _, t := range family {
		if t == s {
			return true
		}
	}
	return false
}

// region: count

// Separating returns the number of the conditions of Fn(n × m, 2) that decide that the rows 0 and 1
// are different, and the number of all conditions, for n ≥ 2.
func Separating(n, m int) (separating, all *big.Int) {
	pow := func(b, e int) *big.Int {
		return new(big.Int).Exp(big.NewInt(int64(b)), big.NewInt(int64(e)), nil)
	}
	separating = new(big.Int).Sub(pow(9, m), pow(7, m))
	separating.Mul(separating, pow(3, (n-2)*m))
	return separating, pow(3, n*m)
}

// endregion: count

// Conditions calls visit with each condition of Fn(n × m, 2). The entry [i][j] is 0 or 1, and it is
// -1 if the condition decides nothing at the place (i, j).
func Conditions(n, m int, visit func(p [][]int)) {
	p := make([][]int, n)
	for i := range p {
		p[i] = make([]int, m)
	}
	var fill func(place int)
	fill = func(place int) {
		if place == n*m {
			visit(p)
			return
		}
		for v := -1; v <= 1; v++ {
			p[place/m][place%m] = v
			fill(place + 1)
		}
	}
	fill(0)
}

// Differ reports whether the condition decides that the rows a and b are different.
func Differ(p [][]int, a, b int) bool {
	for j := range p[a] {
		if p[a][j]+p[b][j] == 1 && p[a][j] != -1 && p[b][j] != -1 {
			return true
		}
	}
	return false
}

// AllDiffer returns the number of the conditions of Fn(n × m, 2) that decide that all rows are
// pairwise different. It goes through all conditions.
func AllDiffer(n, m int) int {
	count := 0
	Conditions(n, m, func(p [][]int) {
		for a := range p {
			for b := a + 1; b < n; b++ {
				if !Differ(p, a, b) {
					return
				}
			}
		}
		count++
	})
	return count
}
