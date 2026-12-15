// Package smallcases holds the programs of D11, Chapter 1: the tables of small cases that the chapter guesses
// from. It counts the placements of the balance problem by brute force, finds the survivor of the Josephus circle
// by simulation, and counts the regions of a disc cut by the chords of points on its circle by Euler's formula.
// Each count is tested against the formula that the chapter proves. The text quotes the parts between a line
// "// region <name>" and the line "// endregion".
package smallcases

// Balance counts the ways to place the weights 1, 2, 4, ..., 2^(n-1) on a balance, one weight at a time, each on
// the left pan or the right pan, so that the right pan is never heavier than the left pan. It tries every order
// and every choice of pans, and cuts a branch as soon as the right pan is heavier. The time grows like (2n)!!.
func Balance(n int) int {
	// region balance
	used := make([]bool, n)
	var count func(placed, left, right int) int
	count = func(placed, left, right int) int {
		if placed == n {
			return 1 // every weight is on the balance: one more way
		}
		ways := 0
		for i := 0; i < n; i++ {
			if used[i] {
				continue
			}
			used[i] = true
			w := 1 << i
			ways += count(placed+1, left+w, right) // weight i on the left pan
			if right+w <= left {
				ways += count(placed+1, left, right+w) // weight i on the right pan, if it may go there
			}
			used[i] = false
		}
		return ways
	}
	return count(0, 0, 0)
	// endregion
}

// OddProduct returns 1 * 3 * 5 * ... * (2n - 1), the answer of the balance problem.
func OddProduct(n int) int {
	p := 1
	for k := 1; k <= n; k++ {
		p *= 2*k - 1
	}
	return p
}

// Josephus returns the survivor of the circle of n people numbered 1 to n, where we go round the circle and
// remove every second person, starting with person 2. It plays the game with a list of who stands next to whom.
func Josephus(n int) int {
	// region josephus
	next := make([]int, n+1) // next[p] is the person to the left of p in the circle
	for p := 1; p < n; p++ {
		next[p] = p + 1
	}
	next[n] = 1
	p := 1 // the person who is safe this turn
	for k := 1; k < n; k++ {
		gone := next[p]
		next[p] = next[gone] // the person after p leaves the circle
		p = next[p]          // the next safe person
	}
	return p
	// endregion
}

// JosephusFormula returns 2l + 1, where n = 2^m + l with 0 <= l < 2^m.
func JosephusFormula(n int) int {
	top := 1
	for top*2 <= n {
		top *= 2
	}
	return 2*(n-top) + 1
}
