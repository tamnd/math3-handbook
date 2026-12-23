package rootdata

import "math/big"

// region octonion

// Mul multiplies two vectors of length 1, 2, 4 or 8 as real numbers, complex
// numbers, quaternions or octonions.
func Mul(x, y []int) []int {
	n := len(x) / 2
	if n == 0 {
		return []int{x[0] * y[0]}
	}
	a, b, c, d := x[:n], x[n:], y[:n], y[n:]
	first := add(Mul(a, c), Mul(Conj(d), b), -1)
	second := add(Mul(d, a), Mul(b, Conj(c)), 1)
	return append(first, second...)
}

// endregion

// Conj changes the sign of all coordinates except the first one.
func Conj(x []int) []int {
	y := []int{x[0]}
	for _, t := range x[1:] {
		y = append(y, -t)
	}
	return y
}

func add(x, y []int, s int) []int {
	z := make([]int, len(x))
	for i := range z {
		z[i] = x[i] + s*y[i]
	}
	return z
}

// Unit returns the i-th basis vector of length n.
func Unit(n, i int) []int {
	e := make([]int, n)
	e[i] = 1
	return e
}

// Derivations returns the dimension of the space of the derivations of the
// algebra of dimension n = 1, 2, 4 or 8 that take the units in kill to 0.
func Derivations(n int, kill ...int) int {
	// The unknown D[i][k] is the coordinate k of D(e_i).
	at := func(i, k int) int { return n*i + k }
	var rows [][]int
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			eq := make([][]int, n)
			for k := range eq {
				eq[k] = make([]int, n*n)
			}
			for m := 0; m < n; m++ {
				left := Mul(Unit(n, i), Unit(n, j))  // D(e_i e_j)
				first := Mul(Unit(n, m), Unit(n, j)) // D(e_i) e_j
				other := Mul(Unit(n, i), Unit(n, m)) // e_i D(e_j)
				for k := range eq {
					eq[k][at(m, k)] += left[m]
					eq[k][at(i, m)] -= first[k]
					eq[k][at(j, m)] -= other[k]
				}
			}
			rows = append(rows, eq...)
		}
	}
	for _, i := range kill {
		for k := 0; k < n; k++ {
			row := make([]int, n*n)
			row[at(i, k)] = 1
			rows = append(rows, row)
		}
	}
	return n*n - rank(rows)
}

// rank computes the rank of an integer matrix with exact fractions.
func rank(rows [][]int) int {
	var basis [][]*big.Rat // each row starts with a 1 at its pivot
	var pivots []int
	for _, row := range rows {
		v := make([]*big.Rat, len(row))
		for j, x := range row {
			v[j] = big.NewRat(int64(x), 1)
		}
		for i, b := range basis {
			subtract(v, b, new(big.Rat).Set(v[pivots[i]]))
		}
		for j := range v {
			if v[j].Sign() != 0 {
				inverse := new(big.Rat).Inv(v[j])
				for k := range v {
					v[k].Mul(v[k], inverse)
				}
				basis = append(basis, v)
				pivots = append(pivots, j)
				break
			}
		}
	}
	return len(basis)
}

func subtract(v, b []*big.Rat, c *big.Rat) {
	if c.Sign() == 0 {
		return
	}
	for j := range v {
		if b[j].Sign() != 0 {
			v[j].Sub(v[j], new(big.Rat).Mul(c, b[j]))
		}
	}
}
