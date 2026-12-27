package types

import "math/big"

// Orders returns k!, the number of the linear orders of k points. These are
// the types of k distinct elements of a dense order without endpoints.
func Orders(k int) *big.Int {
	return new(big.Int).MulRange(1, int64(max(k, 1)))
}

// Sets returns 1: an infinite set in the empty language has one type of k
// distinct elements.
func Sets(k int) *big.Int {
	return big.NewInt(1)
}

// Graphs returns 2^(k(k-1)/2), the number of the graphs on the points
// 1, ..., k. These are the types of k distinct elements of the random graph.
func Graphs(k int) *big.Int {
	return new(big.Int).Lsh(big.NewInt(1), uint(k*(k-1)/2))
}

// TriangleFree counts the graphs on the points 1, ..., k without a triangle,
// by a search through all sets of edges.
func TriangleFree(k int) *big.Int {
	type edge struct{ i, j int }
	var edges []edge
	for i := 0; i < k; i++ {
		for j := i + 1; j < k; j++ {
			edges = append(edges, edge{i, j})
		}
	}
	count := int64(0)
	for mask := 0; mask < 1<<len(edges); mask++ {
		adj := make([][]bool, k)
		for i := range adj {
			adj[i] = make([]bool, k)
		}
		for e, ed := range edges {
			if mask>>e&1 == 1 {
				adj[ed.i][ed.j], adj[ed.j][ed.i] = true, true
			}
		}
		ok := true
		for a := 0; a < k && ok; a++ {
			for b := a + 1; b < k && ok; b++ {
				for c := b + 1; c < k && ok; c++ {
					if adj[a][b] && adj[b][c] && adj[a][c] {
						ok = false
					}
				}
			}
		}
		if ok {
			count++
		}
	}
	return big.NewInt(count)
}

// subspaces calls f with the set of the vectors of each subspace of F_q^n,
// q a prime. A vector is coded as a number in base q. Each subspace comes
// once, from the matrix in reduced row echelon form that spans it.
func subspaces(q, n int, f func(vectors []int)) {
	for pivots := 0; pivots < 1<<n; pivots++ {
		var piv []int
		for c := 0; c < n; c++ {
			if pivots>>c&1 == 1 {
				piv = append(piv, c)
			}
		}
		r := len(piv)
		// free lists the places (row, column) that the echelon form leaves open:
		// the columns after the pivot of the row that are not pivots.
		type place struct{ row, col int }
		var free []place
		for i, p := range piv {
			for c := p + 1; c < n; c++ {
				if pivots>>c&1 == 0 {
					free = append(free, place{i, c})
				}
			}
		}
		total := 1
		for range free {
			total *= q
		}
		for code := 0; code < total; code++ {
			rows := make([][]int, r)
			for i, p := range piv {
				rows[i] = make([]int, n)
				rows[i][p] = 1
			}
			x := code
			for _, pl := range free {
				rows[pl.row][pl.col] = x % q
				x /= q
			}
			f(span(q, n, rows))
		}
	}
}

// span returns the codes of all linear combinations of the rows.
func span(q, n int, rows [][]int) []int {
	count := 1
	for range rows {
		count *= q
	}
	out := make([]int, 0, count)
	for code := 0; code < count; code++ {
		v := make([]int, n)
		x := code
		for _, row := range rows {
			c := x % q
			x /= q
			for j := range v {
				v[j] = (v[j] + c*row[j]) % q
			}
		}
		out = append(out, encode(q, v))
	}
	return out
}

func encode(q int, v []int) int {
	code := 0
	for j := len(v) - 1; j >= 0; j-- {
		code = code*q + v[j]
	}
	return code
}

// AllSubspaces counts the subspaces of F_q^n by a search.
func AllSubspaces(q, n int) *big.Int {
	count := int64(0)
	subspaces(q, n, func([]int) { count++ })
	return big.NewInt(count)
}

// DistinctSubspaces counts the subspaces of F_q^k that contain no vector
// e_i - e_j with i < j. A subspace W stands for the type of a tuple
// (a_1, ..., a_k) of a vector space with the relations sum c_i a_i = 0 for
// c in W, and the tuple has distinct elements exactly when no e_i - e_j is
// in W.
func DistinctSubspaces(q, k int) *big.Int {
	var bad []int
	for i := 0; i < k; i++ {
		for j := i + 1; j < k; j++ {
			v := make([]int, k)
			v[i], v[j] = 1, q-1
			bad = append(bad, encode(q, v))
		}
	}
	count := int64(0)
	subspaces(q, k, func(vectors []int) {
		in := make(map[int]bool, len(vectors))
		for _, v := range vectors {
			in[v] = true
		}
		for _, b := range bad {
			if in[b] {
				return
			}
		}
		count++
	})
	return big.NewInt(count)
}

// Galois returns the number of the subspaces of F_q^n as the sum over k of
// the Gaussian binomial coefficients [n choose k]_q.
func Galois(q, n int) *big.Int {
	total := new(big.Int)
	Q := big.NewInt(int64(q))
	pow := func(e int) *big.Int { return new(big.Int).Exp(Q, big.NewInt(int64(e)), nil) }
	one := big.NewInt(1)
	for k := 0; k <= n; k++ {
		num, den := big.NewInt(1), big.NewInt(1)
		for i := 0; i < k; i++ {
			num.Mul(num, new(big.Int).Sub(pow(n-i), one))
			den.Mul(den, new(big.Int).Sub(pow(i+1), one))
		}
		total.Add(total, num.Quo(num, den))
	}
	return total
}
