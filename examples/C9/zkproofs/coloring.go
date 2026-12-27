package zkproofs

import (
	"math/big"
	"math/rand/v2"
)

// Box is a commitment of the form (G^r, G^m H^r) in the running group, with
// the key H of the setup. It binds perfectly, and it hides if the decision
// Diffie-Hellman problem is hard, which it is not in a group this small.
type Box struct{ A, B int64 }

// Commit puts the message m into a box with the randomness r.
func Commit(h, m, r int64) Box {
	return Box{Exp(G, r), Mul(Exp(G, m), Exp(h, r))}
}

// Opens says whether (m, r) opens the box.
func (c Box) Opens(h, m, r int64) bool {
	return Commit(h, m, r) == c
}

// Petersen returns the Petersen graph: its vertices are the 2-subsets of
// {1, ..., 5}, two of them adjacent when they are disjoint. The names are
// returned as well, as two digits.
func Petersen() (names []int, edges [][2]int) {
	var sets [][2]int
	for i := 1; i <= 5; i++ {
		for j := i + 1; j <= 5; j++ {
			sets = append(sets, [2]int{i, j})
			names = append(names, 10*i+j)
		}
	}
	for u := range sets {
		for v := u + 1; v < len(sets); v++ {
			a, b := sets[u], sets[v]
			if a[0] != b[0] && a[0] != b[1] && a[1] != b[0] && a[1] != b[1] {
				edges = append(edges, [2]int{u, v})
			}
		}
	}
	return names, edges
}

// ThreeColor finds a coloring with the colors 1, 2, 3 by backtracking, or
// returns nil if there is none.
func ThreeColor(n int, edges [][2]int) []int64 {
	col := make([]int64, n)
	var try func(v int) bool
	try = func(v int) bool {
		if v == n {
			return true
		}
		for c := int64(1); c <= 3; c++ {
			ok := true
			for _, e := range edges {
				if (e[0] == v && col[e[1]] == c) || (e[1] == v && col[e[0]] == c) {
					ok = false
				}
			}
			if ok {
				col[v] = c
				if try(v + 1) {
					return true
				}
				col[v] = 0
			}
		}
		return false
	}
	if try(0) {
		return col
	}
	return nil
}

// region coloring
// ColorRound runs one round of the proof that col is a 3-coloring. The
// prover has drawn the key h for this round. It renames the colors by a
// random permutation and puts the color of each vertex in a box. The
// verifier asks for an edge; the prover opens the two boxes at its ends, and
// the verifier checks the openings and that the two colors are different
// colors of {1, 2, 3}.
func ColorRound(h int64, edges [][2]int, col []int64, ask func([]Box) int, r *rand.Rand) bool {
	rename := r.Perm(3)
	m := make([]int64, len(col))
	rs := make([]int64, len(col))
	boxes := make([]Box, len(col))
	for v := range col {
		m[v] = int64(rename[col[v]-1]) + 1
		rs[v] = r.Int64N(Q)
		boxes[v] = Commit(h, m[v], rs[v])
	}
	e := edges[ask(boxes)]
	u, v := e[0], e[1]
	return boxes[u].Opens(h, m[u], rs[u]) && boxes[v].Opens(h, m[v], rs[v]) &&
		m[u] != m[v] && m[u] >= 1 && m[u] <= 3 && m[v] >= 1 && m[v] <= 3
}

// endregion

// Rounds returns the least k with (1 - 1/e)^k < 2^-bits, for a graph with e
// edges, by exact arithmetic: (e - 1)^k 2^bits < e^k.
func Rounds(e, bits int) int {
	lhs := new(big.Int).Lsh(big.NewInt(1), uint(bits))
	rhs := big.NewInt(1)
	a, b := big.NewInt(int64(e-1)), big.NewInt(int64(e))
	for k := 1; ; k++ {
		lhs.Mul(lhs, a)
		rhs.Mul(rhs, b)
		if lhs.Cmp(rhs) < 0 {
			return k
		}
	}
}

// Below says whether (1 - 1/e)^k < 2^-bits, by exact arithmetic.
func Below(e, k, bits int) bool {
	a := new(big.Int).Exp(big.NewInt(int64(e-1)), big.NewInt(int64(k)), nil)
	a.Lsh(a, uint(bits))
	b := new(big.Int).Exp(big.NewInt(int64(e)), big.NewInt(int64(k)), nil)
	return a.Cmp(b) < 0
}
