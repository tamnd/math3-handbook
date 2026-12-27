// Package counting has the programs of Chapter 7 of D14: permanents, the matrix of Valiant's
// reduction and its version with the entries 0 and 1, random equations that leave one word of a
// set, and the sampler of Karp and Luby.
package counting

import (
	"math/big"
	"math/bits"
)

// region ryser

// Permanent uses Ryser's formula: the sum over the sets S of columns of (-1)^(n-|S|) times the
// product of the row sums over S. The arithmetic is modulo 2^64, so the result is right if it is
// less than 2^63 in absolute value. The matrix has at most 62 rows.
func Permanent(m [][]int64) int64 {
	n := len(m)
	row := make([]int64, n) // row[i] is the sum of m[i][j] over the columns j in S
	var total int64
	if n == 0 {
		return 1
	}
	for k := uint64(1); k < 1<<n; k++ {
		j := bits.TrailingZeros64(k) // S changes in column j, in the order of the Gray code
		sign := int64(1)
		if gray := k ^ k>>1; gray>>j&1 == 0 {
			sign = -1
		}
		product := int64(1)
		for i := range m {
			row[i] += sign * m[i][j]
			product *= row[i]
		}
		if (n-bits.OnesCount64(k^k>>1))%2 == 1 {
			product = -product
		}
		total += product
	}
	return total
}

// endregion ryser

// Expand computes the permanent row by row. After i rows it knows, for each set of i columns that
// the rows can use, the sum of the products. It is fast if a matrix has few such sets.
func Expand(m [][]int64) *big.Int {
	n := len(m)
	state := map[string]*big.Int{string(make([]byte, (n+7)/8)): big.NewInt(1)}
	for i := range m {
		last := make([]byte, (n+7)/8) // the columns that no later row can use
		for j := range n {
			last[j/8] |= 1 << (j % 8)
			for k := i + 1; k < n; k++ {
				if m[k][j] != 0 {
					last[j/8] &^= 1 << (j % 8)
					break
				}
			}
		}
		next := map[string]*big.Int{}
		for used, v := range state {
			for j := range n {
				if m[i][j] == 0 || used[j/8]>>(j%8)&1 == 1 {
					continue
				}
				key := []byte(used)
				key[j/8] |= 1 << (j % 8)
				if !covers(key, last) {
					continue
				}
				w := new(big.Int).Mul(v, big.NewInt(m[i][j]))
				if old, ok := next[string(key)]; ok {
					w.Add(w, old)
				}
				next[string(key)] = w
			}
		}
		state = next
	}
	total := new(big.Int)
	for _, v := range state {
		total.Add(total, v)
	}
	return total
}

func covers(a, b []byte) bool {
	for i := range a {
		if b[i]&^a[i] != 0 {
			return false
		}
	}
	return true
}
