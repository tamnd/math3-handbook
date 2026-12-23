// Package recurrence computes the examples of N16 Chapter 2: the law of the
// return times to a word in fair coin tosses (alg:prc-returns), the return
// times of a rotation of a finite circle, the longest colorings without a
// progression in one color (alg:prc-vdw), and the period of the cat map on a
// grid.
package recurrence

// Law returns the probabilities law[t] = P(r = t), 1 <= t <= n, of the return
// time r to the word w of k fair coin tosses. The word is the number with the
// binary digits w.
func Law(w, k, n int) []float64 {
	// region returns
	law := make([]float64, n+1)
	mass := make([]float64, 1<<k)
	mass[w] = 1
	for t := 1; t <= n; t++ {
		next := make([]float64, 1<<k)
		for s, p := range mass {
			next[2*s%(1<<k)] += p / 2
			next[(2*s+1)%(1<<k)] += p / 2
		}
		law[t] = next[w]
		next[w] = 0
		mass = next
	}
	return law
	// endregion
}

// Waiting returns the mean number of tosses until the word w of k fair coin
// tosses is complete for the first time, from a start with no toss made, by a
// sum over at most n tosses.
func Waiting(w, k, n int) float64 {
	mass := make([]float64, 1<<k)
	for s := range mass {
		mass[s] = 1 / float64(int(1)<<k)
	}
	mean := float64(k) * mass[w]
	mass[w] = 0
	for t := k + 1; t <= n; t++ {
		next := make([]float64, 1<<k)
		for s, p := range mass {
			next[2*s%(1<<k)] += p / 2
			next[(2*s+1)%(1<<k)] += p / 2
		}
		mean += float64(t) * next[w]
		next[w] = 0
		mass = next
	}
	return mean
}

// Rotation counts the return times to {0, ..., a-1} under j -> j + p mod q,
// for p and q with no common factor: count[t] points have the return time t.
func Rotation(p, q, a int) map[int]int {
	count := map[int]int{}
	for j := 0; j < a; j++ {
		x, t := (j+p)%q, 1
		for x >= a {
			x = (x + p) % q
			t++
		}
		count[t]++
	}
	return count
}

// Longest returns the greatest n for which some coloring of 1, ..., n by r
// colors has no progression of k terms in one color, and all these colorings
// up to a change of the names of the colors. The number W(r, k) is n + 1.
func Longest(r, k int) (int, [][]int) {
	best, found := 0, [][]int{}
	c := []int{}
	var extend func(used int)
	extend = func(used int) {
		if len(c) > best {
			best, found = len(c), nil
		}
		if len(c) == best {
			found = append(found, append([]int{}, c...))
		}
		for q := 0; q < r && q <= used; q++ {
			c = append(c, q)
			if !ends(c, k) {
				extend(max(used, q+1))
			}
			c = c[:len(c)-1]
		}
	}
	extend(0)
	return best, found
}

// Mixed returns the least n for which each coloring of 1, ..., n by the colors
// 0, ..., len(k)-1 has a progression of k[q] terms in the color q, for some q.
// All lengths are at least 2.
func Mixed(k ...int) int {
	best, c := 0, []int{}
	var extend func()
	extend = func() {
		best = max(best, len(c))
		for q := range k {
			c = append(c, q)
			if !ends(c, k[q]) {
				extend()
			}
			c = c[:len(c)-1]
		}
	}
	extend()
	return best + 1
}

// ends reports whether a progression of k terms in one color ends at the last
// position of the coloring c.
func ends(c []int, k int) bool {
	// region ends
	n := len(c)
	for d := 1; (k-1)*d < n; d++ {
		j := 1
		for j < k && c[n-1-j*d] == c[n-1] {
			j++
		}
		if j == k {
			return true
		}
	}
	return false
	// endregion
}

// Period returns the period of the cat map (i, j) -> (2i+j, i+j) on the grid
// of n x n points: the least t >= 1 for which its power t is the identity
// modulo n.
func Period(n int) int {
	// region period
	a, b, c, d := 2%n, 1%n, 1%n, 1%n
	t := 1
	for a != 1%n || b != 0 || c != 0 || d != 1%n {
		a, b, c, d = (2*a+c)%n, (2*b+d)%n, (a+c)%n, (b+d)%n
		t++
	}
	return t
	// endregion
}
