package approx

import (
	"math/big"
	"slices"
)

// SetCover is a family of subsets of {0, …, N−1}, each with a cost that is not negative.
type SetCover struct {
	N    int
	Sets [][]int
	Cost []int
}

// Program returns an optimal corner x of the set cover program, a dual solution y, and the value. Each element must be
// in some set.
func (s SetCover) Program() (x, y []*big.Rat, value *big.Rat) {
	rows, ones := make([][]*big.Rat, s.N), make([]*big.Rat, s.N)
	for e := range rows {
		rows[e], ones[e] = make([]*big.Rat, len(s.Sets)), rat(1)
		for i := range s.Sets {
			rows[e][i] = new(big.Rat)
		}
	}
	c := make([]*big.Rat, len(s.Sets))
	for i, S := range s.Sets {
		c[i] = rat(s.Cost[i])
		for _, e := range S {
			rows[e][i].SetInt64(1)
		}
	}
	x, y, value, err := minimize(c, rows, ones)
	if err != nil {
		panic(err) // some element is in no set
	}
	return x, y, value
}

// Often returns the largest number of sets that contain the same element.
func (s SetCover) Often() int {
	count, most := make([]int, s.N), 0
	for _, S := range s.Sets {
		for _, e := range S {
			count[e]++
			most = max(most, count[e])
		}
	}
	return most
}

// Round takes the sets with x_S ≥ 1/f, where f is the number of Often.
func (s SetCover) Round(x []*big.Rat) []int {
	limit := big.NewRat(1, int64(max(s.Often(), 1)))
	var chosen []int
	for i := range s.Sets {
		if x[i].Cmp(limit) >= 0 {
			chosen = append(chosen, i)
		}
	}
	return chosen
}

// Greedy takes the set with the smallest cost for each new element, again and again, and the first one in a tie. The
// price of an element is what it paid. Each element must be in some set.
func (s SetCover) Greedy() (chosen []int, price []*big.Rat) {
	price = make([]*big.Rat, s.N)
	// region greedy
	for left := s.N; left > 0; {
		best, pay := -1, new(big.Rat)
		for i, S := range s.Sets {
			fresh := 0
			for _, e := range S {
				if price[e] == nil {
					fresh++
				}
			}
			if fresh == 0 {
				continue
			}
			if p := big.NewRat(int64(s.Cost[i]), int64(fresh)); best < 0 || p.Cmp(pay) < 0 {
				best, pay = i, p
			}
		}
		chosen = append(chosen, best)
		for _, e := range s.Sets[best] {
			if price[e] == nil {
				price[e] = pay
				left--
			}
		}
	}
	// endregion greedy
	return chosen, price
}

// Prune goes through the chosen sets, the most expensive ones first, and removes each set that is not needed.
func (s SetCover) Prune(chosen []int) []int {
	left := slices.Clone(chosen)
	order := slices.Clone(chosen)
	slices.SortStableFunc(order, func(a, b int) int { return s.Cost[b] - s.Cost[a] })
	for _, i := range order {
		rest := slices.DeleteFunc(slices.Clone(left), func(j int) bool { return j == i })
		if s.Covers(rest) {
			left = rest
		}
	}
	return left
}

// Covers reports whether the chosen sets contain all elements.
func (s SetCover) Covers(chosen []int) bool {
	in := make([]bool, s.N)
	left := s.N
	for _, i := range chosen {
		for _, e := range s.Sets[i] {
			if !in[e] {
				in[e] = true
				left--
			}
		}
	}
	return left == 0
}

// Harmonic returns 1 + 1/2 + … + 1/k.
func Harmonic(k int) *big.Rat {
	h := new(big.Rat)
	for i := 1; i <= k; i++ {
		h.Add(h, big.NewRat(1, int64(i)))
	}
	return h
}

// Bad is the family for which the greedy algorithm pays almost Harmonic(k) times too much. With the least common
// multiple L of 1, …, k, the element i−1 has a set of its own with the cost L/i, and one more set contains all k
// elements and costs L + 1.
func Bad(k int) SetCover {
	L := 1
	for i := 2; i <= k; i++ {
		a, b := L, i
		for b > 0 {
			a, b = b, a%b
		}
		L = L / a * i
	}
	s := SetCover{N: k}
	var all []int
	for i := 1; i <= k; i++ {
		s.Sets, s.Cost = append(s.Sets, []int{i - 1}), append(s.Cost, L/i)
		all = append(all, i-1)
	}
	s.Sets, s.Cost = append(s.Sets, all), append(s.Cost, L+1)
	return s
}

// Town is the family of Section 10.1. The sets are the sites 1 to 7 of a fire station, and the elements are the
// districts a to g. All sites have the cost 1.
func Town() SetCover {
	return SetCover{
		N:    7,
		Sets: [][]int{{0, 1, 2}, {0, 3}, {1, 3}, {2, 3}, {4, 5}, {5, 6}, {4, 6}},
		Cost: []int{1, 1, 1, 1, 1, 1, 1},
	}
}
