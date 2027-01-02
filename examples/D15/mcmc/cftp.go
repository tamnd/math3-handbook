package mcmc

import (
	"math/rand/v2"
)

// Move is one random move of the heat bath for the Ising model: the vertex V and an integer K, uniform in
// 0, ..., D-1, that plays the part of a uniform number in [0, 1).
type Move struct {
	V, K int
}

// IsingDen returns the least D such that D times each heat-bath probability 2^S/(2^S + 1), for e^{2 beta} = 2 and
// |S| at most the largest degree, is an integer.
func IsingDen(g *Graph) int {
	d := 1
	for s := 0; s <= g.MaxDegree(); s++ {
		a := 1<<s + 1
		d = d / gcd(d, a) * a
	}
	return d
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// region heat-bath

// HeatBath applies the move mv to the spin vector m (bit 1 for +1) with e^{2 beta} = 2: the vertex V becomes +1
// when K < D 2^S/(2^S + 1), where S is the sum of the spins of its neighbours, and -1 otherwise. The same move
// keeps the order of two spin vectors, since the threshold grows with S.
func HeatBath(g *Graph, d int, m int, mv Move) int {
	s := 0
	for _, u := range g.Adj[mv.V] {
		if m>>u&1 == 1 {
			s++
		} else {
			s--
		}
	}
	var thr int
	if s >= 0 {
		thr = d / (1<<s + 1) << s
	} else {
		thr = d / (1<<(-s) + 1)
	}
	if mv.K < thr {
		return m | 1<<mv.V
	}
	return m &^ (1 << mv.V)
}

// endregion

// region cftp

// MonotoneCFTP runs coupling from the past for the heat bath: the moves of the times -1, -2, ... are drawn once
// and kept. For T = 1, 2, 4, ... it runs the top state (all +1) and the bottom state (all -1) from time -T to 0
// with the same moves, and it stops when the two agree at time 0. It returns the common value, the last T and the
// number of moves applied to the two copies together.
func MonotoneCFTP(g *Graph, d int, rng *rand.Rand) (sample, T, steps int) {
	var moves []Move
	top := 1<<g.N - 1
	for T = 1; ; T *= 2 {
		for len(moves) < T {
			moves = append(moves, Move{rng.IntN(g.N), rng.IntN(d)})
		}
		up, lo := top, 0
		for t := T; t >= 1; t-- {
			up = HeatBath(g, d, up, moves[t-1])
			lo = HeatBath(g, d, lo, moves[t-1])
		}
		steps += 2 * T
		if up == lo {
			return up, T, steps
		}
	}
}

// endregion

// Round is one round of MonotoneCFTP: the start time -T and the numbers of +1 spins of the top and the bottom
// copies at the times -T, ..., 0.
type Round struct {
	T      int
	Up, Lo []int
}

// MonotoneCFTPTrace is MonotoneCFTP with the record of each round.
func MonotoneCFTPTrace(g *Graph, d int, rng *rand.Rand) (int, []Round) {
	var moves []Move
	var rounds []Round
	top := 1<<g.N - 1
	for T := 1; ; T *= 2 {
		for len(moves) < T {
			moves = append(moves, Move{rng.IntN(g.N), rng.IntN(d)})
		}
		up, lo := top, 0
		r := Round{T: T, Up: []int{popcount(up)}, Lo: []int{popcount(lo)}}
		for t := T; t >= 1; t-- {
			up = HeatBath(g, d, up, moves[t-1])
			lo = HeatBath(g, d, lo, moves[t-1])
			r.Up = append(r.Up, popcount(up))
			r.Lo = append(r.Lo, popcount(lo))
		}
		rounds = append(rounds, r)
		if up == lo {
			return up, rounds
		}
	}
}

// CFTP runs coupling from the past for a chain on the states 0, ..., n-1 given by a random map f(x, u), where the
// u are drawn by draw: it keeps the u of the times -1, -2, ..., doubles T and runs all states from -T to 0 until
// they agree.
func CFTP(n int, f func(x int, u uint64) int, draw func() uint64) int {
	var us []uint64
	for T := 1; ; T *= 2 {
		for len(us) < T {
			us = append(us, draw())
		}
		z := make([]int, n)
		for x := range z {
			z[x] = x
			for t := T; t >= 1; t-- {
				z[x] = f(z[x], us[t-1])
			}
		}
		same := true
		for x := range z {
			if z[x] != z[0] {
				same = false
			}
		}
		if same {
			return z[0]
		}
	}
}

// Forward runs all states from time 0 with the same moves until they agree, and returns the common value. This is
// coupling from the future, and its law is in general not the stationary law.
func Forward(n int, f func(x int, u uint64) int, draw func() uint64) int {
	z := make([]int, n)
	for x := range z {
		z[x] = x
	}
	for {
		u := draw()
		same := true
		for x := range z {
			z[x] = f(z[x], u)
			if z[x] != z[0] {
				same = false
			}
		}
		if same {
			return z[0]
		}
	}
}
