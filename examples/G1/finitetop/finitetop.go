// Package finitetop counts the topologies on a finite set and computes the
// orbit of a set under closure and complement (G1, Chapter 1).
//
// A topology on {0, ..., n-1} is stored by its minimal open sets: U[x] is
// the intersection of all open sets that contain x, as a bit mask. A set A
// is open exactly when U[x] is a subset of A for every x in A.
package finitetop

// Space is a finite topological space on the points 0, ..., N-1.
type Space struct {
	N int
	U []uint32 // U[x] is the smallest open set that contains x
}

// IsOpen reports whether the set a is open.
func (s Space) IsOpen(a uint32) bool {
	for x := 0; x < s.N; x++ {
		if a>>x&1 == 1 && s.U[x]&^a != 0 {
			return false
		}
	}
	return true
}

// Full is the set of all points.
func (s Space) Full() uint32 { return 1<<s.N - 1 }

// Closure returns the closure of a: the points x whose smallest open set
// U[x] meets a.
func (s Space) Closure(a uint32) uint32 {
	var c uint32
	for x := 0; x < s.N; x++ {
		if s.U[x]&a != 0 {
			c |= 1 << x
		}
	}
	return c
}

// Complement returns the complement of a in the space.
func (s Space) Complement(a uint32) uint32 { return s.Full() &^ a }

// extend calls f with every space on n+1 points whose restriction to the
// first n points is s. S is the set of old points in U[n], and it must be
// open. T is the set of old points y with n in U[y], and it must be
// closed. Since U[n] must lie in U[y] for y in T, S must lie in U[y].
func extend(s Space, f func(Space)) {
	n := s.N
	var opens, closeds []uint32
	for a := uint32(0); a <= s.Full(); a++ {
		if s.IsOpen(a) {
			opens = append(opens, a)
			closeds = append(closeds, s.Complement(a))
		}
	}
	// region extend
	for _, S := range opens {
		for _, T := range closeds {
			ok := true
			for y := 0; y < n && ok; y++ {
				if T>>y&1 == 1 && S&^s.U[y] != 0 {
					ok = false
				}
			}
			if !ok {
				continue
			}
			u := make([]uint32, n+1)
			for y := 0; y < n; y++ {
				u[y] = s.U[y]
				if T>>y&1 == 1 {
					u[y] |= 1 << n
				}
			}
			u[n] = S | 1<<n
			f(Space{N: n + 1, U: u})
		}
	}
	// endregion
}

// Count returns the number of topologies on a set of n points. It builds
// every topology point by point with extend and counts the leaves.
func Count(n int) int {
	total := 0
	var walk func(s Space)
	walk = func(s Space) {
		if s.N == n {
			total++
			return
		}
		extend(s, walk)
	}
	walk(Space{N: 0})
	return total
}

// Each calls f with every topology on n points until f returns false.
func Each(n int, f func(Space) bool) {
	stop := false
	var walk func(s Space)
	walk = func(s Space) {
		if stop {
			return
		}
		if s.N == n {
			if !f(s) {
				stop = true
			}
			return
		}
		extend(s, walk)
	}
	walk(Space{N: 0})
}

// Orbit returns the sets that closure and complement make from a, in the
// order a breadth-first search finds them. There are at most 14 of them.
func (s Space) Orbit(a uint32) []uint32 {
	queue := make([]uint32, 1, 14)
	queue[0] = a
	// region orbit
	for i := 0; i < len(queue); i++ {
		for _, b := range [2]uint32{s.Closure(queue[i]), s.Complement(queue[i])} {
			if !contains(queue, b) {
				queue = append(queue, b)
			}
		}
	}
	// endregion
	return queue
}

func contains(list []uint32, b uint32) bool {
	for _, x := range list {
		if x == b {
			return true
		}
	}
	return false
}

// OrbitSizes returns the set of orbit sizes over all topologies on n points
// and all subsets of the points.
func OrbitSizes(n int) map[int]bool {
	sizes := map[int]bool{}
	Each(n, func(s Space) bool {
		for a := uint32(0); a <= s.Full(); a++ {
			sizes[len(s.Orbit(a))] = true
		}
		return true
	})
	return sizes
}

// FirstFourteen returns the first space on n points, in the order of Each,
// with a set whose orbit has 14 members, and that set. The flag is false
// when there is none.
func FirstFourteen(n int) (Space, uint32, bool) {
	var found Space
	var set uint32
	ok := false
	Each(n, func(s Space) bool {
		for a := uint32(0); a <= s.Full(); a++ {
			if len(s.Orbit(a)) == 14 {
				found, set, ok = s, a, true
				return false
			}
		}
		return true
	})
	return found, set, ok
}
