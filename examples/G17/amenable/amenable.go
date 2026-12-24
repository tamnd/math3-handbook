// Package amenable has the programs of G17, Chapter 7: edge boundaries of finite sets, exact return counts of a random
// walk, and lower bounds for the norm of the averaging operator.
package amenable

import (
	"math"
	"math/big"
)

// region ratio

// Boundary counts the edges of the Cayley graph that leave the finite set f.
func Boundary[E comparable](f map[E]bool, gens []E, mul func(g, s E) E) int {
	edges := 0
	for x := range f {
		for _, s := range gens {
			if !f[mul(x, s)] {
				edges++
			}
		}
	}
	return edges
}

// Least returns the index of a set with the least ratio of boundary to size
// in a family of finite nonempty sets, and this ratio as a fraction.
func Least[E comparable](sets []map[E]bool, gens []E, mul func(g, s E) E) (int, *big.Rat) {
	best, least := -1, new(big.Rat)
	for i, f := range sets {
		r := big.NewRat(int64(Boundary(f, gens, mul)), int64(len(f)))
		if best < 0 || r.Cmp(least) < 0 {
			best, least = i, r
		}
	}
	return best, least
}

// endregion

// region returns

// Returns gives, for k = 0, ..., n, the number of words of length 2k over
// gens whose product is 1. It needs len(gens)^n < 2^64. The list gens
// contains the inverse of each of its elements.
func Returns[E comparable](one E, gens []E, mul func(g, s E) E, n int) []*big.Int {
	words := map[E]uint64{one: 1} // the number of words of length k that end at x
	counts := []*big.Int{big.NewInt(1)}
	for k := 1; k <= n; k++ {
		next := map[E]uint64{}
		for x, c := range words {
			for _, s := range gens {
				next[mul(x, s)] += c
			}
		}
		words = next
		sum, sq := new(big.Int), new(big.Int)
		for _, c := range words {
			sq.SetUint64(c)
			sum.Add(sum, sq.Mul(sq, sq))
		}
		counts = append(counts, sum)
	}
	return counts
}

// endregion

// TreeReturns gives the same numbers for a tree in which each vertex has d neighbours. It counts the words by the
// distance j of their end from the start.
func TreeReturns(d, n int) []*big.Int {
	level := make([]*big.Int, 2*n+2)
	for j := range level {
		level[j] = new(big.Int)
	}
	level[0].SetInt64(1)
	counts := []*big.Int{big.NewInt(1)}
	for k := 1; k <= 2*n; k++ {
		next := make([]*big.Int, len(level))
		for j := range next {
			next[j] = new(big.Int)
			if j > 0 {
				up := int64(d - 1)
				if j == 1 {
					up = int64(d)
				}
				next[j].Mul(level[j-1], big.NewInt(up))
			}
			if j+1 < len(level) {
				next[j].Add(next[j], level[j+1])
			}
		}
		level = next
		if k%2 == 0 {
			counts = append(counts, level[0])
		}
	}
	return counts
}

// Root returns the 2k-th root of count/size^(2k).
func Root(count *big.Int, size, k int) float64 {
	m := new(big.Float)
	e := new(big.Float).SetInt(count).MantExp(m)
	f, _ := m.Float64()
	return math.Exp((math.Log(f)+float64(e)*math.Ln2)/float64(2*k)) / float64(size)
}

// region norm

// BallNorm returns a lower bound for the norm of A from the ball of radius r:
// the quotient <Af, f>/<f, f> for the function f that the given number of
// steps f -> (f + Af)/2 on the ball makes from the constant 1.
func BallNorm[E comparable](one E, gens []E, mul func(g, s E) E, r, steps int) float64 {
	index, ball := map[E]int{one: 0}, []E{one}
	for from := 0; r > 0; r-- {
		to := len(ball)
		for _, x := range ball[from:to] {
			for _, s := range gens {
				y := mul(x, s)
				if _, ok := index[y]; !ok {
					index[y] = len(ball)
					ball = append(ball, y)
				}
			}
		}
		from = to
	}
	var near [][]int
	for _, x := range ball {
		var row []int
		for _, s := range gens {
			if j, ok := index[mul(x, s)]; ok {
				row = append(row, j)
			}
		}
		near = append(near, row)
	}
	f := make([]float64, len(ball))
	for i := range f {
		f[i] = 1
	}
	quotient := 0.0
	for ; steps > 0; steps-- {
		g, top, ff := make([]float64, len(f)), 0.0, 0.0
		for i, row := range near {
			for _, j := range row {
				g[i] += f[j] / float64(len(gens))
			}
			top += g[i] * f[i]
			ff += f[i] * f[i]
		}
		quotient = top / ff
		for i := range g {
			g[i] = (g[i] + f[i]) / (2 * math.Sqrt(ff))
		}
		f = g
	}
	return quotient
}

// endregion

// TreeNorm is the limit of BallNorm for the ball of radius r in a tree in which each vertex has d neighbours. It uses the
// functions that depend only on the distance from the centre.
func TreeNorm(d, r int) float64 {
	size, f := make([]float64, r+1), make([]float64, r+1)
	for j := range size {
		size[j], f[j] = 1, 1
		if j > 0 {
			size[j] = float64(d) * math.Pow(float64(d-1), float64(j-1))
		}
	}
	quotient := 0.0
	for range 3000 {
		g, top, ff := make([]float64, r+1), 0.0, 0.0
		for j := range g {
			if j > 0 {
				g[j] += f[j-1]
			}
			if j == 0 && r > 0 {
				g[j] += float64(d) * f[1]
			} else if j < r {
				g[j] += float64(d-1) * f[j+1]
			}
			g[j] /= float64(d)
			top += size[j] * g[j] * f[j]
			ff += size[j] * f[j] * f[j]
		}
		quotient = top / ff
		for j := range g {
			g[j] = (g[j] + f[j]) / (2 * math.Sqrt(ff))
		}
		f = g
	}
	return quotient
}
