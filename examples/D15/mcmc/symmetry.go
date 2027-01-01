package mcmc

import (
	"math/big"
)

// Flow returns Q(A, B) = sum over x in A and y in B of pi(x) P(x, y), for the sets given by their indicator
// functions.
func (c *Chain) Flow(pi []*big.Rat, inA, inB func(int) bool) *big.Rat {
	q := new(big.Rat)
	for i, r := range c.Rows {
		if !inA(i) {
			continue
		}
		for _, e := range r {
			if inB(e.To) {
				t := new(big.Rat).SetFrac(e.Num, c.Den)
				q.Add(q, t.Mul(t, pi[i]))
			}
		}
	}
	return q
}

// Mass returns pi(A).
func Mass(pi []*big.Rat, inA func(int) bool) *big.Rat {
	s := new(big.Rat)
	for i, p := range pi {
		if inA(i) {
			s.Add(s, p)
		}
	}
	return s
}

// Permutations returns all permutations of 0, ..., n-1.
func Permutations(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range Permutations(n - 1) {
		for k := 0; k <= len(p); k++ {
			r := append(append(append([]int(nil), p[:k]...), n-1), p[k:]...)
			out = append(out, r)
		}
	}
	return out
}

// Dihedral returns the 2n symmetries of the cycle C_n as maps of the vertices.
func Dihedral(n int) [][]int {
	var out [][]int
	for k := 0; k < n; k++ {
		r, s := make([]int, n), make([]int, n)
		for v := 0; v < n; v++ {
			r[v] = (v + k) % n
			s[v] = ((k-v)%n + n) % n
		}
		out = append(out, r, s)
	}
	return out
}

// OrbitStarts returns one colouring from each orbit of the group made by the given maps of the vertices and all
// permutations of the q colours. Glauber dynamics commutes with these maps, so d(t) is the largest distance over
// these starts.
func OrbitStarts(states [][]int, q int, vmaps [][]int) []int {
	cperms := Permutations(q)
	seen := map[int]bool{}
	var starts []int
	for i, x := range states {
		best := -1
		y := make([]int, len(x))
		for _, s := range vmaps {
			for _, c := range cperms {
				for v := range x {
					y[s[v]] = c[x[v]]
				}
				k := Code(y, q)
				if best < 0 || k < best {
					best = k
				}
			}
		}
		if !seen[best] {
			seen[best] = true
			starts = append(starts, i)
		}
	}
	return starts
}
