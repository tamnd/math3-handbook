package permgroup

import "github.com/tamnd/math3-handbook/examples/A3/perm"

func fromMap(n int, f func(int) int) perm.Perm {
	p := make(perm.Perm, n)
	for t := range p {
		p[t] = f(t)
	}
	return p
}

// Shuffles returns the two shuffles of twelve cards of Section 1.1. The first
// one turns the deck round. The second one sends the card in place t to the
// place min(2t, 23-2t).
func Shuffles() []perm.Perm {
	return []perm.Perm{
		fromMap(12, func(t int) int { return 11 - t }),
		fromMap(12, func(t int) int { return min(2*t, 23-2*t) }),
	}
}

// PerfectShuffles returns the out-shuffle and the in-shuffle of twelve cards.
// Both cut the deck in the middle and interleave the halves. The out-shuffle
// leaves the first card in its place, and the in-shuffle does not.
func PerfectShuffles() []perm.Perm {
	return []perm.Perm{
		fromMap(12, func(t int) int { return 2*t - 11*(t/6) }),
		fromMap(12, func(t int) int { return 2*t + 1 - 13*(t/6) }),
	}
}

// PGL2 returns generators of PGL_2(p) on the points 0, ..., p-1 and p, which
// stands for infinity: x -> x+1, x -> ax for all a from 2 on, and x -> 1/x.
func PGL2(p int) []perm.Perm {
	gens := []perm.Perm{fromMap(p+1, func(x int) int {
		if x == p {
			return p
		}
		return (x + 1) % p
	})}
	for a := 2; a < p; a++ {
		gens = append(gens, fromMap(p+1, func(x int) int {
			if x == p {
				return p
			}
			return a * x % p
		}))
	}
	return append(gens, fromMap(p+1, func(x int) int {
		switch x {
		case 0:
			return p
		case p:
			return 0
		}
		y := 1
		for x*y%p != 1 {
			y++
		}
		return y
	}))
}

// OnPairs returns the action of g on the pairs {i, j} with i < j, in the
// order {0,1}, {0,2}, ..., {1,2}, ....
func OnPairs(g perm.Perm) perm.Perm {
	n := len(g)
	index := map[[2]int]int{}
	var pairs [][2]int
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			index[[2]int{i, j}] = len(pairs)
			pairs = append(pairs, [2]int{i, j})
		}
	}
	return fromMap(len(pairs), func(k int) int {
		a, b := g[pairs[k][0]], g[pairs[k][1]]
		return index[[2]int{min(a, b), max(a, b)}]
	})
}
