// Package priority holds the constructions of F5 Chapter 11: Post's simple
// set by stages (alg:tdeg-simple), the back and forth of Myhill's
// isomorphism theorem, the finite extensions of Kleene and Post
// (alg:tdeg-kleene-post) and the finite-injury construction of Friedberg
// and Muchnik (alg:tdeg-friedberg-muchnik). Plain programs are those of
// examples/F5/regm, and oracle programs those of examples/F5/hier.
package priority

import (
	"github.com/tamnd/math3-handbook/examples/F5/ce"
	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// UpToThree halts exactly on 0, 1, 2 and 3: it takes 1 from x four times,
// halts as soon as x is 0, and loops after the fourth subtraction.
var UpToThree = regm.MustParse(`
1 dec(1, 6)
2 dec(1, 6)
3 dec(1, 6)
4 dec(1, 6)
5 dec(2, 5)
6 halt
`)

// PostList is the list of plain programs that the text uses in place of
// P_0, ..., P_4 in the run of Post's construction: W_0 = ℕ, W_1 = ∅, W_2
// the even numbers, W_3 = {0, 1, 2, 3} and W_4 the odd numbers.
var (
	PostList  = []regm.Program{{}, regm.Loop, regm.HaltsIfEven, UpToThree, ce.HaltsIfOdd}
	PostNames = []string{"All", "Loop", "HaltsIfEven", "UpToThree", "HaltsIfOdd"}
)

// Pick is one element of Post's simple set: at stage Stage the
// construction finds X in W_E, with X > 2E, and puts X into S.
type Pick struct{ E, X, Stage int }

// InW reports whether x is in W_{e,s} for the program p of e: x < s and p
// halts on x within s steps.
func InW(p regm.Program, x, s int) bool {
	return x < s && regm.Run(p, s, x).Halted
}

// Simple runs Post's construction (alg:tdeg-simple) up to stage stages,
// with progs[e] in place of P_e. At stage s each e < min(len(progs), s)
// that has no element in S yet takes the least x with 2e < x < s and x in
// W_{e,s}, if there is one, and puts it into S. The picks come in the
// order found.
func Simple(progs []regm.Program, stages int) []Pick {
	var picks []Pick
	n := len(progs)
	done := make([]bool, n)
	for s := 1; s <= stages; s++ {
		for e := 0; e < min(n, s); e++ {
			if done[e] {
				continue
			}
			// region pick
			for x := 2*e + 1; x < s; x++ {
				if InW(progs[e], x, s) {
					picks = append(picks, Pick{E: e, X: x, Stage: s})
					done[e] = true
					break
				}
			}
			// endregion pick
		}
	}
	return picks
}

// FirstPlain returns the plain programs with the numbers 0, ..., n − 1.
func FirstPlain(n int) []regm.Program {
	ps := make([]regm.Program, n)
	for e := range ps {
		ps[e] = regm.ProgramOf(e)
	}
	return ps
}

// Match is one pair (X, Y) added to Myhill's isomorphism h, with h(X) = Y.
// Back is true for a back step. Chain lists the values tried before the
// pair was found: the images f(x), f(x′), ... on a forth step, or g(y),
// g(y′), ... on a back step, the last one being new.
type Match struct {
	X, Y  int
	Back  bool
	Chain []int
}

// BackForth adds steps pairs to the isomorphism of Myhill's theorem, built
// from a one-one reduction f of A to B and a one-one reduction g of B to A
// (thm:tdeg-myhill-isomorphism). Odd steps are forth steps for the least
// number not in the domain, even steps back steps for the least number not
// in the range.
func BackForth(f, g func(int) int, steps int) []Match {
	h, inv := map[int]int{}, map[int]int{}
	var out []Match
	least := func(m map[int]int) int {
		n := 0
		for _, ok := m[n]; ok; _, ok = m[n] {
			n++
		}
		return n
	}
	for k := 0; k < steps; k++ {
		if k%2 == 0 {
			x := least(h)
			// region forth
			y := f(x)
			chain := []int{y}
			for {
				x1, used := inv[y]
				if !used {
					break
				}
				y = f(x1) // h(x1) was the old y; now y = f(x1), and x1 ∈ A ⟺ y ∈ B ⟺ x ∈ A
				chain = append(chain, y)
			}
			// endregion forth
			h[x], inv[y] = y, x
			out = append(out, Match{X: x, Y: y, Chain: chain})
		} else {
			y := least(inv)
			x := g(y)
			chain := []int{x}
			for {
				y1, used := h[x]
				if !used {
					break
				}
				x = g(y1)
				chain = append(chain, x)
			}
			h[x], inv[y] = y, x
			out = append(out, Match{X: x, Y: y, Back: true, Chain: chain})
		}
	}
	return out
}

// F is a one-one reduction of the even numbers to the multiples of 3: it
// sends 2k to 3k and 2k + 1 to 3k + 1.
func F(x int) int { return x + x/2 }

// G is a one-one reduction of the multiples of 3 to the even numbers: it
// sends y to 2y when 3 divides y, and to 2y + 1 otherwise.
func G(y int) int {
	if y%3 == 0 {
		return 2 * y
	}
	return 2*y + 1
}
