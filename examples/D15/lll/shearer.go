package lll

import "math/big"

// Independent reports whether the set I, given by a bit mask, is independent in the graph with the adjacency
// matrix adj.
func Independent(adj [][]bool, mask int) bool {
	for i := range adj {
		if mask>>i&1 == 0 {
			continue
		}
		for j := i + 1; j < len(adj); j++ {
			if mask>>j&1 == 1 && adj[i][j] {
				return false
			}
		}
	}
	return true
}

// Q returns the number q_I(p) of Shearer for the dependency graph adj, the probabilities p and the set I, given
// by a bit mask: the sum over the independent sets J that contain I of (-1)^{|J|-|I|} times the product of the
// p_j over j in J. It is 0 if I is not independent.
func Q(adj [][]bool, p []*big.Rat, mask int) *big.Rat {
	q := new(big.Rat)
	n := len(adj)
	for j := 0; j < 1<<n; j++ {
		if j&mask != mask || !Independent(adj, j) {
			continue
		}
		t := big.NewRat(1, 1)
		sign := 1
		for i := 0; i < n; i++ {
			if j>>i&1 == 1 {
				t.Mul(t, p[i])
				if mask>>i&1 == 0 {
					sign = -sign
				}
			}
		}
		if sign < 0 {
			t.Neg(t)
		}
		q.Add(q, t)
	}
	return q
}

// Adjacency returns the adjacency matrix of the graph with n vertices and the given edges.
func Adjacency(n int, edges [][2]int) [][]bool {
	a := make([][]bool, n)
	for i := range a {
		a[i] = make([]bool, n)
	}
	for _, e := range edges {
		a[e[0]][e[1]], a[e[1]][e[0]] = true, true
	}
	return a
}

// Same returns n copies of p.
func Same(n int, p *big.Rat) []*big.Rat {
	s := make([]*big.Rat, n)
	for i := range s {
		s[i] = p
	}
	return s
}
