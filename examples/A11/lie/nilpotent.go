package lie

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A11/hopf"
)

// Partitions returns the partitions of n, each as a weakly decreasing list of positive parts, with the largest first
// part first: for n = 3 the list is (3), (2, 1), (1, 1, 1).
func Partitions(n int) [][]int {
	var out [][]int
	var rec func(rest, max int, cur []int)
	rec = func(rest, max int, cur []int) {
		if rest == 0 {
			out = append(out, append([]int(nil), cur...))
			return
		}
		for p := min(rest, max); p >= 1; p-- {
			rec(rest-p, p, append(cur, p))
		}
	}
	rec(n, n, nil)
	return out
}

// Conjugate returns the conjugate partition: its i-th part is the number of parts of lambda that are at least i.
func Conjugate(lambda []int) []int {
	if len(lambda) == 0 {
		return nil
	}
	out := make([]int, lambda[0])
	for _, p := range lambda {
		for i := 0; i < p; i++ {
			out[i]++
		}
	}
	return out
}

// Jordan returns the nilpotent Jordan matrix of type lambda: blocks of sizes lambda_1, lambda_2, ... on the diagonal,
// each with ones just above its diagonal.
func Jordan(lambda []int) [][]int64 {
	n := 0
	for _, p := range lambda {
		n += p
	}
	J := make([][]int64, n)
	for i := range J {
		J[i] = make([]int64, n)
	}
	s := 0
	for _, p := range lambda {
		for i := 0; i+1 < p; i++ {
			J[s+i][s+i+1] = 1
		}
		s += p
	}
	return J
}

// CentralizerDim returns the dimension of the centralizer {Y : YJ = JY} of an integer matrix J in gl_n over F: n^2
// minus the rank of the linear map Y -> YJ - JY.
func CentralizerDim[E any](F hopf.Field[E], J [][]int64) int {
	n := len(J)
	rows := make([][]E, n*n) // one row for each entry (i, j) of YJ - JY
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			row := make([]E, n*n) // one column for each entry (a, b) of Y
			for c := range row {
				row[c] = F.Zero()
			}
			// (YJ)_ij = sum_b Y_ib J_bj and (JY)_ij = sum_a J_ia Y_aj.
			for b := 0; b < n; b++ {
				row[i*n+b] = F.Add(row[i*n+b], F.Int(J[b][j]))
			}
			for a := 0; a < n; a++ {
				row[a*n+j] = F.Sub(row[a*n+j], F.Int(J[i][a]))
			}
			rows[i*n+j] = row
		}
	}
	return n*n - Rank(F, rows)
}

// Orbit is the GL_n orbit of the nilpotent matrices of Jordan type Lambda, with the dimension of the centralizer of
// one of its matrices and the dimension n^2 - Centralizer of the orbit.
type Orbit struct {
	Lambda      []int
	Centralizer int
	Dim         int
}

// NilpotentOrbits returns the orbits of GL_n on the nilpotent n by n matrices over Q, one for each partition of n.
func NilpotentOrbits(n int) []Orbit {
	var out []Orbit
	for _, l := range Partitions(n) {
		c := CentralizerDim[*big.Rat](hopf.Rat{}, Jordan(l))
		out = append(out, Orbit{l, c, n*n - c})
	}
	return out
}

// SumSquares returns the sum of the squares of the parts of a partition.
func SumSquares(lambda []int) int {
	s := 0
	for _, p := range lambda {
		s += p * p
	}
	return s
}

// RankPowers returns the ranks of J, J^2, ..., J^n for the Jordan matrix of type lambda: the rank of J^k is the sum
// of max(lambda_i - k, 0). The orbit of type mu lies in the closure of the orbit of type lambda exactly when each
// rank for mu is at most the rank for lambda.
func RankPowers(lambda []int) []int {
	n := 0
	for _, p := range lambda {
		n += p
	}
	out := make([]int, n)
	for k := 1; k <= n; k++ {
		for _, p := range lambda {
			if p > k {
				out[k-1] += p - k
			}
		}
	}
	return out
}
