package downsets

import "math/bits"

// ChainCover returns a partition of p into Width() chains, each listed from the bottom up. It finds a largest
// matching in the graph with an edge from x to y for each x < y; the matched edges join the elements into chains.
func (p *Poset) ChainCover() [][]int {
	next := make([]int, p.N) // next[x] = y if the edge x -> y is matched
	prev := make([]int, p.N)
	for i := range p.N {
		next[i], prev[i] = -1, -1
	}
	var try func(x int, seen []bool) bool
	try = func(x int, seen []bool) bool {
		for y := range p.N {
			if p.Less(x, y) && !seen[y] {
				seen[y] = true
				if prev[y] < 0 || try(prev[y], seen) {
					next[x], prev[y] = y, x
					return true
				}
			}
		}
		return false
	}
	for x := range p.N {
		try(x, make([]bool, p.N))
	}
	var chains [][]int
	for x := range p.N {
		if prev[x] >= 0 {
			continue
		}
		var c []int
		for y := x; y >= 0; y = next[y] {
			c = append(c, y)
		}
		chains = append(chains, c)
	}
	return chains
}

// Coordinates returns, for a down-set d, the number of elements of d in each chain of the cover.
func Coordinates(chains [][]int, d uint64) []int {
	v := make([]int, len(chains))
	for i, c := range chains {
		for _, x := range c {
			if d>>uint(x)&1 == 1 {
				v[i]++
			}
		}
	}
	return v
}

// SetSublattices returns the number of families of subsets of {0, ..., n - 1}, for n <= 4, that hold the empty set
// and the whole set and are closed under union and intersection.
func SetSublattices(n int) int {
	m := 1 << uint(n)
	full := m - 1
	count := 0
	for fam := uint64(0); fam < 1<<uint(m); fam++ {
		if fam&1 == 0 || fam>>uint(full)&1 == 0 {
			continue
		}
		ok := true
		for a := 0; a < m && ok; a++ {
			if fam>>uint(a)&1 == 0 {
				continue
			}
			for b := 0; b < m; b++ {
				if fam>>uint(b)&1 == 1 && (fam>>uint(a|b)&1 == 0 || fam>>uint(a&b)&1 == 0) {
					ok = false
					break
				}
			}
		}
		if ok {
			count++
		}
	}
	return count
}

// Preorders returns the reflexive and transitive relations on {0, ..., n - 1}, for n <= 4. Relation r has bit
// i*n + j set when i is related to j.
func Preorders(n int) []uint64 {
	var out []uint64
	var off []int
	for i := range n {
		for j := range n {
			if i != j {
				off = append(off, i*n+j)
			}
		}
	}
	for mask := uint64(0); mask < 1<<uint(len(off)); mask++ {
		var r uint64
		for i := range n {
			r |= 1 << uint(i*n+i)
		}
		for k, b := range off {
			if mask>>uint(k)&1 == 1 {
				r |= 1 << uint(b)
			}
		}
		ok := true
		for i := 0; i < n && ok; i++ {
			for j := 0; j < n && ok; j++ {
				for k := range n {
					if r>>uint(i*n+j)&1 == 1 && r>>uint(j*n+k)&1 == 1 && r>>uint(i*n+k)&1 == 0 {
						ok = false
						break
					}
				}
			}
		}
		if ok {
			out = append(out, r)
		}
	}
	return out
}

// PreorderFamily returns the family of the subsets s of {0, ..., n - 1} with: j in s and i related to j imply
// i in s. Bit s of the result is set when s is in the family.
func PreorderFamily(n int, r uint64) uint64 {
	var fam uint64
	for s := range 1 << uint(n) {
		ok := true
		for i := 0; i < n && ok; i++ {
			for j := range n {
				if r>>uint(i*n+j)&1 == 1 && s>>uint(j)&1 == 1 && s>>uint(i)&1 == 0 {
					ok = false
					break
				}
			}
		}
		if ok {
			fam |= 1 << uint(s)
		}
	}
	return fam
}

// size returns the number of elements of a set of bits.
func size(d uint64) int { return bits.OnesCount64(d) }
