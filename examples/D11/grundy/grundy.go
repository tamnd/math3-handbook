// Package grundy holds the programs of D11, Chapter 12: the Grundy values of an impartial game, computed from the
// moves of its positions, and a winning move in Nim, found from the nim-sum of the heaps. The text quotes the part
// between the line "// region grundy" and the line "// endregion", and the part between "// region nimmove" and
// "// endregion".
package grundy

// Mex returns the least natural number that is not in s.
func Mex(s []int) int {
	seen := make(map[int]bool, len(s))
	for _, v := range s {
		seen[v] = true
	}
	m := 0
	for seen[m] {
		m++
	}
	return m
}

// Values returns the Grundy values of the positions 0, 1, ..., n-1 of a game. The function options lists the moves
// from a position x. A move can lead to a sum of positions, so each option is a list of positions, and each of them
// is smaller than x. The value of a sum is the nim-sum of the values of its parts.
func Values(n int, options func(x int) [][]int) []int {
	// region grundy
	g := make([]int, n)
	for x := 0; x < n; x++ {
		var reach []int
		for _, parts := range options(x) {
			v := 0
			for _, y := range parts {
				v ^= g[y] // the value of a sum is the nim-sum
			}
			reach = append(reach, v)
		}
		g[x] = Mex(reach)
	}
	return g
	// endregion
}

// Subtraction returns the options of the subtraction game with the set s: a move takes k stones from the heap,
// for some k in s.
func Subtraction(s []int) func(x int) [][]int {
	return func(x int) [][]int {
		var opts [][]int
		for _, k := range s {
			if k <= x {
				opts = append(opts, []int{x - k})
			}
		}
		return opts
	}
}

// Kayles returns the options of Kayles on a row of x pins: a move knocks down one pin or two neighbouring pins,
// and leaves the pins on the left and the pins on the right as two rows.
func Kayles(x int) [][]int {
	var opts [][]int
	for take := 1; take <= 2; take++ {
		for left := 0; left+take <= x; left++ {
			opts = append(opts, []int{left, x - take - left})
		}
	}
	return opts
}

// NimSum returns the nim-sum of the heaps: their binary digits added without carry.
func NimSum(heaps []int) int {
	s := 0
	for _, h := range heaps {
		s ^= h
	}
	return s
}

// NimMove returns a winning move in Nim: the heap i and its new size. The value ok is false when the nim-sum is 0,
// and then no move wins.
func NimMove(heaps []int) (i, size int, ok bool) {
	// region nimmove
	s := NimSum(heaps)
	if s == 0 {
		return 0, 0, false // a P-position: every move loses
	}
	for i, h := range heaps {
		if h^s < h { // h has a 1 in the leading digit of s
			return i, h ^ s, true
		}
	}
	panic("unreachable: some heap has the leading digit of s")
	// endregion
}
