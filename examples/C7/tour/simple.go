package tour

import "slices"

// NearestNeighbor goes from start always to a nearest town that is not visited, the first one in a tie.
func NearestNeighbor(d [][]int, start int) []int {
	tour, seen := []int{start}, make([]bool, len(d))
	seen[start] = true
	for len(tour) < len(d) {
		u, best := tour[len(tour)-1], -1
		for v := range d {
			if !seen[v] && (best < 0 || d[u][v] < d[u][best]) {
				best = v
			}
		}
		tour, seen[best] = append(tour, best), true
	}
	return tour
}

// NearestInsertion starts with one town. It always takes a town that is nearest to the tour so far and puts it where
// the tour grows least. It also returns the length after each step.
func NearestInsertion(d [][]int, start int) (tour, lengths []int) {
	tour = []int{start}
	for len(tour) < len(d) {
		town, near := -1, 0
		for v := range d {
			if slices.Contains(tour, v) {
				continue
			}
			for _, u := range tour {
				if town < 0 || d[u][v] < near {
					town, near = v, d[u][v]
				}
			}
		}
		at, extra := 0, 0
		for i, u := range tour {
			w := tour[(i+1)%len(tour)]
			if e := d[u][town] + d[town][w] - d[u][w]; at == 0 || e < extra {
				at, extra = i+1, e
			}
		}
		tour = slices.Insert(tour, at, town)
		lengths = append(lengths, Length(d, tour))
	}
	return tour, lengths
}

// Improve reverses a part of the tour as long as this makes the tour shorter.
func Improve(d [][]int, tour []int) []int {
	tour, n := slices.Clone(tour), len(tour)
	for again := true; again; {
		again = false
		for i := range n - 1 {
			for j := i + 2; j < n; j++ {
				a, b, c, e := tour[i], tour[i+1], tour[j], tour[(j+1)%n]
				if a != e && d[a][c]+d[b][e] < d[a][b]+d[c][e] {
					slices.Reverse(tour[i+1 : j+1])
					again = true
				}
			}
		}
	}
	return tour
}

// Best returns the smallest length of a tour from town 0 and all tours of this length, by complete search. The costs can
// be any numbers. With costs that do not depend on the direction, each cycle is there once in each direction.
func Best(d [][]int) (length int, tours [][]int) {
	n := len(d)
	tour, used := []int{0}, make([]bool, n)
	var try func(sum int)
	try = func(sum int) {
		u := tour[len(tour)-1]
		if len(tour) == n {
			sum += d[u][0]
			if tours == nil || sum < length {
				length, tours = sum, nil
			}
			if sum == length {
				tours = append(tours, slices.Clone(tour))
			}
			return
		}
		for v := 1; v < n; v++ {
			if !used[v] {
				used[v], tour = true, append(tour, v)
				try(sum + d[u][v])
				used[v], tour = false, tour[:len(tour)-1]
			}
		}
	}
	try(0)
	return length, tours
}
