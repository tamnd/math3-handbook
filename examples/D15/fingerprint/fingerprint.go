// Package fingerprint has the programs of D15 Chapter 4. It runs the test of Freivalds, computes fingerprints of
// strings by polynomials modulo a prime, evaluates arithmetic circuits modulo a prime, computes determinants of
// Edmonds matrices exactly and modulo a prime, counts the weight vectors that isolate a perfect matching, and runs
// the matching algorithm of Mulmuley, Vazirani and Vazirani on small bipartite graphs.
package fingerprint

import (
	"math/big"
	"math/rand/v2"
)

// Mat is a small square matrix of integers.
type Mat [][]int64

// MatVec returns the product A r.
func MatVec(a Mat, r []int64) []int64 {
	out := make([]int64, len(a))
	for i, row := range a {
		for j, x := range row {
			out[i] += x * r[j]
		}
	}
	return out
}

// MatMul returns the product A B.
func MatMul(a, b Mat) Mat {
	n := len(a)
	c := make(Mat, n)
	for i := range c {
		c[i] = make([]int64, n)
		for j := 0; j < n; j++ {
			for k := 0; k < n; k++ {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// region freivalds

// Freivalds returns true when A(Br) = Cr. It uses three products of a matrix and a vector, so about 3n^2
// multiplications, and it never multiplies two matrices.
func Freivalds(a, b, c Mat, r []int64) bool {
	abr := MatVec(a, MatVec(b, r))
	cr := MatVec(c, r)
	for i := range abr {
		if abr[i] != cr[i] {
			return false
		}
	}
	return true
}

// endregion

// BinaryVector returns the vector of {0,1}^n whose coordinate i is bit i of k.
func BinaryVector(k, n int) []int64 {
	r := make([]int64, n)
	for i := 0; i < n; i++ {
		r[i] = int64((k >> i) & 1)
	}
	return r
}

// FreivaldsAcceptShare returns the share of the 2^n vectors r in {0,1}^n with A(Br) = Cr.
func FreivaldsAcceptShare(a, b, c Mat) *big.Rat {
	n := len(a)
	acc := 0
	for k := 0; k < 1<<n; k++ {
		if Freivalds(a, b, c, BinaryVector(k, n)) {
			acc++
		}
	}
	return big.NewRat(int64(acc), int64(1)<<n)
}

// region fingerprint

// Fingerprint returns (b_1 x^(n-1) + b_2 x^(n-2) + ... + b_n) mod p for the bit string b_1 ... b_n, computed
// by Horner's rule. This is the order of the letters of the fingerprint of D12 Chapter 10.
func Fingerprint(bits string, x, p int64) int64 {
	v := int64(0)
	for _, ch := range bits {
		v = (v*x + int64(ch-'0')) % p
	}
	return v
}

// endregion

// Agreements returns the points x in {0, ..., p-1} where the fingerprints of two strings agree.
func Agreements(s, t string, p int64) []int64 {
	var out []int64
	for x := int64(0); x < p; x++ {
		if Fingerprint(s, x, p) == Fingerprint(t, x, p) {
			out = append(out, x)
		}
	}
	return out
}

// Gate is a gate of an arithmetic circuit: an input variable, a constant, or the sum, difference or product of two
// earlier gates.
type Gate struct {
	Op    byte // 'x' input, 'c' constant, '+', '-', '*'
	Var   int  // for 'x'
	Const int64
	L, R  int // for '+', '-', '*': indices of earlier gates
}

// region circuit

// EvalMod returns the values of all gates of the circuit at the point x, modulo p. The last gate is the output.
func EvalMod(c []Gate, x []int64, p int64) []int64 {
	v := make([]int64, len(c))
	for k, g := range c {
		switch g.Op {
		case 'x':
			v[k] = ((x[g.Var] % p) + p) % p
		case 'c':
			v[k] = ((g.Const % p) + p) % p
		case '+':
			v[k] = (v[g.L] + v[g.R]) % p
		case '-':
			v[k] = (v[g.L] - v[g.R] + p) % p
		case '*':
			v[k] = v[g.L] * v[g.R] % p
		}
	}
	return v
}

// endregion

// EvalBig returns the exact value of the output gate at an integer point.
func EvalBig(c []Gate, x []int64) *big.Int {
	v := make([]*big.Int, len(c))
	for k, g := range c {
		v[k] = new(big.Int)
		switch g.Op {
		case 'x':
			v[k].SetInt64(x[g.Var])
		case 'c':
			v[k].SetInt64(g.Const)
		case '+':
			v[k].Add(v[g.L], v[g.R])
		case '-':
			v[k].Sub(v[g.L], v[g.R])
		case '*':
			v[k].Mul(v[g.L], v[g.R])
		}
	}
	return v[len(c)-1]
}

// Degrees returns the degree bound of each gate: 1 for inputs, 0 for constants, the maximum for a sum or
// difference and the sum for a product.
func Degrees(c []Gate) []int {
	d := make([]int, len(c))
	for k, g := range c {
		switch g.Op {
		case 'x':
			d[k] = 1
		case 'c':
			d[k] = 0
		case '+', '-':
			d[k] = max(d[g.L], d[g.R])
		case '*':
			d[k] = d[g.L] + d[g.R]
		}
	}
	return d
}

// IsPrime decides whether n is prime by trial division. It is for small n only.
func IsPrime(n int64) bool {
	if n < 2 {
		return false
	}
	for d := int64(2); d*d <= n; d++ {
		if n%d == 0 {
			return false
		}
	}
	return true
}

// DetBig returns the determinant of a square matrix of integers, by the elimination of Bareiss, in which every
// division is exact.
func DetBig(m [][]*big.Int) *big.Int {
	n := len(m)
	if n == 0 {
		return big.NewInt(1)
	}
	a := make([][]*big.Int, n)
	for i := range a {
		a[i] = make([]*big.Int, n)
		for j := range a[i] {
			a[i][j] = new(big.Int).Set(m[i][j])
		}
	}
	sign := 1
	prev := big.NewInt(1)
	for k := 0; k < n-1; k++ {
		if a[k][k].Sign() == 0 {
			sw := -1
			for i := k + 1; i < n; i++ {
				if a[i][k].Sign() != 0 {
					sw = i
					break
				}
			}
			if sw < 0 {
				return new(big.Int)
			}
			a[k], a[sw] = a[sw], a[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				t := new(big.Int).Mul(a[i][j], a[k][k])
				t.Sub(t, new(big.Int).Mul(a[i][k], a[k][j]))
				a[i][j] = t.Quo(t, prev)
			}
		}
		prev = a[k][k]
	}
	d := new(big.Int).Set(a[n-1][n-1])
	if sign < 0 {
		d.Neg(d)
	}
	return d
}

// DetMod returns the determinant of a square matrix modulo the prime p, by Gaussian elimination.
func DetMod(m [][]int64, p int64) int64 {
	n := len(m)
	a := make([][]int64, n)
	for i := range a {
		a[i] = make([]int64, n)
		for j := range a[i] {
			a[i][j] = ((m[i][j] % p) + p) % p
		}
	}
	det := int64(1)
	for k := 0; k < n; k++ {
		piv := -1
		for i := k; i < n; i++ {
			if a[i][k] != 0 {
				piv = i
				break
			}
		}
		if piv < 0 {
			return 0
		}
		if piv != k {
			a[k], a[piv] = a[piv], a[k]
			det = (p - det) % p
		}
		det = det * a[k][k] % p
		inv := PowMod(a[k][k], p-2, p)
		for i := k + 1; i < n; i++ {
			f := a[i][k] * inv % p
			for j := k; j < n; j++ {
				a[i][j] = ((a[i][j]-f*a[k][j])%p + p) % p
			}
		}
	}
	return det
}

// RankMod returns the rank of a matrix modulo the prime p.
func RankMod(m [][]int64, p int64) int {
	rows := len(m)
	if rows == 0 {
		return 0
	}
	cols := len(m[0])
	a := make([][]int64, rows)
	for i := range a {
		a[i] = make([]int64, cols)
		for j := range a[i] {
			a[i][j] = ((m[i][j] % p) + p) % p
		}
	}
	rank := 0
	for c := 0; c < cols && rank < rows; c++ {
		piv := -1
		for i := rank; i < rows; i++ {
			if a[i][c] != 0 {
				piv = i
				break
			}
		}
		if piv < 0 {
			continue
		}
		a[rank], a[piv] = a[piv], a[rank]
		inv := PowMod(a[rank][c], p-2, p)
		for i := 0; i < rows; i++ {
			if i != rank && a[i][c] != 0 {
				f := a[i][c] * inv % p
				for j := c; j < cols; j++ {
					a[i][j] = ((a[i][j]-f*a[rank][j])%p + p) % p
				}
			}
		}
		rank++
	}
	return rank
}

// PowMod returns b^e mod p.
func PowMod(b, e, p int64) int64 {
	r := int64(1)
	b %= p
	for e > 0 {
		if e&1 == 1 {
			r = r * b % p
		}
		b = b * b % p
		e >>= 1
	}
	return r
}

// Perms returns all permutations of {0, ..., n-1} with their signs.
func Perms(n int) ([][]int, []int) {
	var ps [][]int
	var sg []int
	p := make([]int, n)
	used := make([]bool, n)
	var rec func(i int)
	rec = func(i int) {
		if i == n {
			q := append([]int(nil), p...)
			ps = append(ps, q)
			sg = append(sg, Sign(q))
			return
		}
		for v := 0; v < n; v++ {
			if !used[v] {
				used[v] = true
				p[i] = v
				rec(i + 1)
				used[v] = false
			}
		}
	}
	rec(0)
	return ps, sg
}

// Sign returns the sign of a permutation, from the number of inversions.
func Sign(p []int) int {
	inv := 0
	for i := range p {
		for j := i + 1; j < len(p); j++ {
			if p[i] > p[j] {
				inv++
			}
		}
	}
	if inv%2 == 0 {
		return 1
	}
	return -1
}

// EdmondsTerms returns the permutations sigma, with signs, whose cells (i, sigma(i)) are all edges. These are the
// perfect matchings, and each gives the term sgn(sigma) x_{1 sigma(1)} ... x_{n sigma(n)} of det E(G).
func EdmondsTerms(adj [][]bool) ([][]int, []int) {
	ps, sg := Perms(len(adj))
	var out [][]int
	var os []int
	for k, p := range ps {
		ok := true
		for i, j := range p {
			if !adj[i][j] {
				ok = false
				break
			}
		}
		if ok {
			out = append(out, p)
			os = append(os, sg[k])
		}
	}
	return out, os
}

// EdmondsMod returns det E(G) modulo p with the values x_ij = val[i][j] on the edges.
func EdmondsMod(adj [][]bool, val [][]int64, p int64) int64 {
	n := len(adj)
	m := make([][]int64, n)
	for i := range m {
		m[i] = make([]int64, n)
		for j := range m[i] {
			if adj[i][j] {
				m[i][j] = val[i][j]
			}
		}
	}
	return DetMod(m, p)
}

// MaxMatching returns the size of a largest matching of a bipartite graph and a partner for each left vertex
// (-1 if none), by augmenting paths. It uses no random numbers.
func MaxMatching(adj [][]bool) (int, []int) {
	n := len(adj)
	cols := 0
	if n > 0 {
		cols = len(adj[0])
	}
	right := make([]int, cols)
	for j := range right {
		right[j] = -1
	}
	var try func(i int, seen []bool) bool
	try = func(i int, seen []bool) bool {
		for j := 0; j < cols; j++ {
			if adj[i][j] && !seen[j] {
				seen[j] = true
				if right[j] < 0 || try(right[j], seen) {
					right[j] = i
					return true
				}
			}
		}
		return false
	}
	size := 0
	for i := 0; i < n; i++ {
		if try(i, make([]bool, cols)) {
			size++
		}
	}
	left := make([]int, n)
	for i := range left {
		left[i] = -1
	}
	for j, i := range right {
		if i >= 0 {
			left[i] = j
		}
	}
	return size, left
}

// MinWeightPMs returns the least weight of a perfect matching, the number of perfect matchings of that weight, and
// one of them (as sigma with sigma(i) the partner of i). It returns ok = false if there is no perfect matching.
func MinWeightPMs(adj [][]bool, w [][]int) (minW, count int, best []int, ok bool) {
	ps, _ := EdmondsTerms(adj)
	if len(ps) == 0 {
		return 0, 0, nil, false
	}
	minW = -1
	for _, p := range ps {
		s := 0
		for i, j := range p {
			s += w[i][j]
		}
		if minW < 0 || s < minW {
			minW, count, best = s, 1, p
		} else if s == minW {
			count++
		}
	}
	return minW, count, best, true
}

// region mvv

// MVVMatrix returns the matrix B with B_ij = 2^w(ij) on the edges and 0 elsewhere.
func MVVMatrix(adj [][]bool, w [][]int) [][]*big.Int {
	n := len(adj)
	b := make([][]*big.Int, n)
	for i := range b {
		b[i] = make([]*big.Int, n)
		for j := range b[i] {
			b[i][j] = new(big.Int)
			if adj[i][j] {
				b[i][j].Lsh(big.NewInt(1), uint(w[i][j]))
			}
		}
	}
	return b
}

// Minor returns the determinant of B without row i and column j.
func Minor(b [][]*big.Int, i, j int) *big.Int {
	var sub [][]*big.Int
	for r := range b {
		if r == i {
			continue
		}
		var row []*big.Int
		for c := range b[r] {
			if c != j {
				row = append(row, b[r][c])
			}
		}
		sub = append(sub, row)
	}
	return DetBig(sub)
}

// MVV runs the steps of the algorithm of Mulmuley, Vazirani and Vazirani on a bipartite graph with weights. It
// returns W, the exponent of the largest power of 2 that divides det B, and sigma. For each row i, sigma[i] is the
// last j for which |minor_ij| 2^w(ij) / 2^W is an odd integer, or -1 if there is no such j. If the matching of
// minimum weight is unique, the edges i sigma[i] form it. If det B = 0 it returns ok = false. Each edge is tested
// on its own, so on a parallel machine all the tests run at once.
func MVV(adj [][]bool, w [][]int) (W int, sigma []int, ok bool) {
	b := MVVMatrix(adj, w)
	d := DetBig(b)
	if d.Sign() == 0 {
		return 0, nil, false
	}
	W = int(new(big.Int).Abs(d).TrailingZeroBits())
	n := len(adj)
	sigma = make([]int, n)
	for i := range sigma {
		sigma[i] = -1
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if !adj[i][j] {
				continue
			}
			t := new(big.Int).Abs(Minor(b, i, j))
			t.Lsh(t, uint(w[i][j]))
			if t.Sign() != 0 && t.TrailingZeroBits() == uint(W) {
				sigma[i] = j // the edge ij passes the test
			}
		}
	}
	return W, sigma, true
}

// endregion

// RandomBipartite returns a random bipartite graph with n vertices on each side, each of the n^2 possible edges
// present with probability q, independently.
func RandomBipartite(rng *rand.Rand, n int, q float64) [][]bool {
	adj := make([][]bool, n)
	for i := range adj {
		adj[i] = make([]bool, n)
		for j := range adj[i] {
			adj[i][j] = rng.Float64() < q
		}
	}
	return adj
}

// CountEdges returns the number of edges of a bipartite graph.
func CountEdges(adj [][]bool) int {
	m := 0
	for _, row := range adj {
		for _, e := range row {
			if e {
				m++
			}
		}
	}
	return m
}

// RandomWeights returns weights chosen independently and uniformly from {1, ..., N} on the edges.
func RandomWeights(rng *rand.Rand, adj [][]bool, N int) [][]int {
	w := make([][]int, len(adj))
	for i := range w {
		w[i] = make([]int, len(adj[i]))
		for j := range w[i] {
			if adj[i][j] {
				w[i][j] = 1 + rng.IntN(N)
			}
		}
	}
	return w
}

// UniqueMinK33Brute counts the weight vectors in {1..N}^9 for which K_{3,3} has exactly one perfect matching of
// least weight, by looking at all N^9 vectors.
func UniqueMinK33Brute(N int) uint64 {
	ps, _ := Perms(3)
	var cnt uint64
	w := make([]int, 9)
	var rec func(k int)
	rec = func(k int) {
		if k == 9 {
			best, c := 1<<30, 0
			for _, p := range ps {
				s := w[p[0]] + w[3+p[1]] + w[6+p[2]]
				if s < best {
					best, c = s, 1
				} else if s == best {
					c++
				}
			}
			if c == 1 {
				cnt++
			}
			return
		}
		for v := 1; v <= N; v++ {
			w[k] = v
			rec(k + 1)
		}
	}
	rec(0)
	return cnt
}

// UniqueMinK33 counts the same weight vectors as UniqueMinK33Brute, faster. For the rows u1 and u2 it looks at all
// N^6 choices. For each column j of u3, the two matchings with u3 v_j have the weights P_j + c_j and Q_j + c_j,
// where c_j is the weight of u3 v_j. The least matching is unique exactly when min_j (min(P_j, Q_j) + c_j) is
// attained at one j only and P_j differs from Q_j there. The number of good (c_1, c_2, c_3) depends only on the
// differences of the three minima and on the three tests P_j != Q_j, and a table holds it.
func UniqueMinK33(N int) uint64 {
	off := 2 * N // differences lie in (-2N, 2N)
	size := 4*N + 1
	table := make([]uint64, size*size*8)
	done := make([]bool, size*size*8)
	cnt := func(u int) uint64 { // #{c in 1..N : c > u}
		if u < 0 {
			return uint64(N)
		}
		if u >= N {
			return 0
		}
		return uint64(N - u)
	}
	good := func(m [3]int, t [3]bool) uint64 {
		var s uint64
		for j := 0; j < 3; j++ {
			if !t[j] {
				continue
			}
			for c := 1; c <= N; c++ {
				prod := uint64(1)
				for k := 0; k < 3; k++ {
					if k != j {
						prod *= cnt(c + m[j] - m[k])
					}
				}
				s += prod
			}
		}
		return s
	}
	var total uint64
	var a, b [3]int
	for a[0] = 1; a[0] <= N; a[0]++ {
		for a[1] = 1; a[1] <= N; a[1]++ {
			for a[2] = 1; a[2] <= N; a[2]++ {
				for b[0] = 1; b[0] <= N; b[0]++ {
					for b[1] = 1; b[1] <= N; b[1]++ {
						for b[2] = 1; b[2] <= N; b[2]++ {
							// u3 takes v1: u1, u2 use v2, v3; and so on.
							P := [3]int{a[1] + b[2], a[0] + b[2], a[0] + b[1]}
							Q := [3]int{a[2] + b[1], a[2] + b[0], a[1] + b[0]}
							var m [3]int
							var t [3]bool
							key := 0
							for j := 0; j < 3; j++ {
								m[j] = min(P[j], Q[j])
								t[j] = P[j] != Q[j]
								if t[j] {
									key |= 1 << j
								}
							}
							key += 8 * ((m[1] - m[0] + off) + size*(m[2]-m[0]+off))
							if !done[key] {
								table[key] = good(m, t)
								done[key] = true
							}
							total += table[key]
						}
					}
				}
			}
		}
	}
	return total
}

// SingletonTie returns the exact probability that the least of m weights, chosen independently and uniformly from
// {1, ..., N}, is taken by two or more of them: 1 - (m/N^m) (1^(m-1) + ... + (N-1)^(m-1)).
func SingletonTie(m, N int) *big.Rat {
	s := new(big.Int)
	for k := 1; k < N; k++ {
		s.Add(s, new(big.Int).Exp(big.NewInt(int64(k)), big.NewInt(int64(m-1)), nil))
	}
	s.Mul(s, big.NewInt(int64(m)))
	q := new(big.Rat).SetFrac(s, new(big.Int).Exp(big.NewInt(int64(N)), big.NewInt(int64(m)), nil))
	return q.Sub(big.NewRat(1, 1), q)
}

// UniqueMinShare draws runs weight vectors from {1..N} for the edges of a bipartite graph and returns how many give
// a unique perfect matching of least weight.
func UniqueMinShare(rng *rand.Rand, adj [][]bool, N, runs int) int {
	ok := 0
	for r := 0; r < runs; r++ {
		w := RandomWeights(rng, adj, N)
		if _, c, _, has := MinWeightPMs(adj, w); has && c == 1 {
			ok++
		}
	}
	return ok
}

// GeneralPMs returns the weights of all perfect matchings of a graph on n vertices (n even) given by a symmetric
// adjacency matrix and symmetric weights.
func GeneralPMs(adj [][]bool, w [][]int) []int {
	n := len(adj)
	var out []int
	used := make([]bool, n)
	var rec func(s int)
	rec = func(s int) {
		i := 0
		for i < n && used[i] {
			i++
		}
		if i == n {
			out = append(out, s)
			return
		}
		used[i] = true
		for j := i + 1; j < n; j++ {
			if !used[j] && adj[i][j] {
				used[j] = true
				rec(s + w[i][j])
				used[j] = false
			}
		}
		used[i] = false
	}
	rec(0)
	return out
}

// TutteMVV returns det B for the skew-symmetric matrix with B_ij = 2^w(ij) and B_ji = -2^w(ij) for each edge ij
// with i < j, and 0 elsewhere.
func TutteMVV(adj [][]bool, w [][]int) *big.Int {
	n := len(adj)
	b := make([][]*big.Int, n)
	for i := range b {
		b[i] = make([]*big.Int, n)
		for j := range b[i] {
			b[i][j] = new(big.Int)
			if adj[i][j] {
				b[i][j].Lsh(big.NewInt(1), uint(w[i][j]))
				if i > j {
					b[i][j].Neg(b[i][j])
				}
			}
		}
	}
	return DetBig(b)
}
