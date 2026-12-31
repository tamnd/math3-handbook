package regions

import (
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/D13/arrangement"
)

// Beta returns the beta invariant (-1)^(r-1) χ'(M, 1) of the matroid on {0, ..., m-1} with the rank function
// rank, where r = rank(E). By the sum over subsets, χ'(M, 1) is the sum of (-1)^|A| (r - r(A)) over all A.
func Beta(m int, rank func(set uint) int) int64 {
	full := uint(1)<<m - 1
	r := rank(full)
	var d int64
	for s := uint(0); s <= full; s++ {
		term := int64(r - rank(s))
		if popcount(s)%2 == 1 {
			term = -term
		}
		d += term
	}
	if r%2 == 0 {
		d = -d
	}
	return d
}

func popcount(s uint) int {
	c := 0
	for ; s != 0; s &= s - 1 {
		c++
	}
	return c
}

// VectorRank is the rank function of the vector matroid of the given vectors.
func VectorRank(vs [][]*big.Rat) func(uint) int {
	return func(s uint) int {
		var rows [][]*big.Rat
		for i, v := range vs {
			if s>>i&1 == 1 {
				rows = append(rows, v)
			}
		}
		return arrangement.Rank(rows)
	}
}

// UniformRank is the rank function of the uniform matroid U_{r,m}: a set A has the rank min(|A|, r).
func UniformRank(r int) func(uint) int {
	return func(s uint) int { return min(popcount(s), r) }
}

// AtInfinity takes a central arrangement through 0 and the index k of a hyperplane H: a·x = 0. It returns the
// arrangement in H1: a·x = 1 cut out by the other hyperplanes, written in coordinates on H1.
func AtInfinity(a arrangement.Arr, k int) arrangement.Arr {
	hs := append([]arrangement.Hyperplane(nil), a.H...)
	hs[k] = arrangement.Hyperplane{A: a.H[k].A, B: new(big.Rat).SetInt64(1)}
	return arrangement.New(a.N, hs).Restrict(k)
}

// Parking reports whether p (entries from 1) is a parking function: its increasing rearrangement b has b_i <= i.
func Parking(p []int) bool {
	b := append([]int(nil), p...)
	sort.Ints(b)
	for i, v := range b {
		if v < 1 || v > i+1 {
			return false
		}
	}
	return true
}

// Words calls f for each word of length n over {1, ..., q}.
func Words(n, q int, f func([]int)) {
	w := make([]int, n)
	var rec func(i int)
	rec = func(i int) {
		if i == n {
			f(w)
			return
		}
		for v := 1; v <= q; v++ {
			w[i] = v
			rec(i + 1)
		}
	}
	rec(0)
}

// RoundPark lets n cars with the preferred seats w (from 1 to n+1) park on a round place with the seats
// 1, ..., n+1, each car on the first empty seat from its preferred one on. It returns the empty seat.
func RoundPark(w []int) int {
	n := len(w)
	taken := make([]bool, n+2)
	for _, p := range w {
		for taken[p] {
			p = p%(n+1) + 1
		}
		taken[p] = true
	}
	for s := 1; s <= n+1; s++ {
		if !taken[s] {
			return s
		}
	}
	return 0
}

// ShiLabel returns the label of Pak and Stanley of the region of the Shi arrangement with the sign vector s.
// The base region R0 is x_1 > x_2 > ... > x_n > x_1 - 1. Each hyperplane x_i - x_j = 0 with i < j that
// separates the region from R0 adds 1 at the place j, and each hyperplane x_i - x_j = 1 adds 1 at the place i.
func ShiLabel(a arrangement.Arr, s []int) []int {
	lab := make([]int, a.N)
	for k, h := range a.H {
		i, j := -1, -1
		for c, r := range h.A {
			if r.Sign() != 0 {
				if i < 0 {
					i = c
				} else {
					j = c
				}
			}
		}
		// The equation is A_i x_i + A_j x_j = B with A_j = -A_i, that is x_i - x_j = B / A_i.
		c := new(big.Rat).Quo(h.B, h.A[i])
		sg := s[k] * h.A[i].Sign() // the sign of x_i - x_j - c in the region
		switch {
		case c.Sign() == 0 && sg < 0:
			lab[j]++
		case c.Cmp(big.NewRat(1, 1)) == 0 && sg > 0:
			lab[i]++
		}
	}
	return lab
}
