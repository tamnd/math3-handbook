package bruteforce

import "math/big"

// Rational converts a matrix of integers to fractions.
func Rational(a [][]int64) [][]*big.Rat {
	out := make([][]*big.Rat, len(a))
	for i, row := range a {
		for _, x := range row {
			out[i] = append(out[i], big.NewRat(x, 1))
		}
	}
	return out
}

// Stages returns the square matrix a after 0, 1, 2, ... pivots of the elimination with row exchanges, and the order of
// the rows. Each fraction is reduced. The run stops at a column without a pivot.
func Stages(a [][]*big.Rat) (stages [][][]*big.Rat, order []int) {
	n := len(a)
	m := clone(a)
	for i := range n {
		order = append(order, i)
	}
	stages = append(stages, clone(m))
	for k := range n {
		p := k
		for p < n && m[p][k].Sign() == 0 {
			p++
		}
		if p == n {
			break
		}
		m[k], m[p] = m[p], m[k]
		order[k], order[p] = order[p], order[k]
		for i := k + 1; i < n; i++ {
			q := new(big.Rat).Quo(m[i][k], m[k][k])
			for j := k; j < n; j++ {
				m[i][j] = new(big.Rat).Sub(m[i][j], new(big.Rat).Mul(q, m[k][j]))
			}
		}
		stages = append(stages, clone(m))
	}
	return stages, order
}

func clone(a [][]*big.Rat) [][]*big.Rat {
	out := make([][]*big.Rat, len(a))
	for i, row := range a {
		for _, x := range row {
			out[i] = append(out[i], new(big.Rat).Set(x))
		}
	}
	return out
}

// Subdeterminant returns the determinant of the rows and columns of a that are listed, by expansion along the first
// row.
func Subdeterminant(a [][]int64, rows, cols []int) int64 {
	if len(rows) == 0 {
		return 1
	}
	var sum int64
	sign := int64(1)
	for j := range cols {
		rest := append(append([]int(nil), cols[:j]...), cols[j+1:]...)
		sum += sign * a[rows[0]][cols[j]] * Subdeterminant(a, rows[1:], rest)
		sign = -sign
	}
	return sum
}

// Bits returns the number of binary digits of the numerator and the denominator of x together.
func Bits(x *big.Rat) int {
	return x.Num().BitLen() + x.Denom().BitLen()
}

// LongestEntry returns for each stage of the elimination of a the largest number of bits of an entry.
func LongestEntry(a [][]int64) []int {
	stages, _ := Stages(Rational(a))
	var out []int
	for _, m := range stages {
		longest := 0
		for _, row := range m {
			for _, x := range row {
				longest = max(longest, Bits(x))
			}
		}
		out = append(out, longest)
	}
	return out
}

// Digits returns an n by n matrix whose entries are the last digits of the numbers x_1, x_2, ... with x_0 = 1 and
// x_(k+1) = (75 x_k + 74) mod 65537, row by row.
func Digits(n int) [][]int64 {
	x := int64(1)
	a := make([][]int64, n)
	for i := range a {
		for range n {
			x = (75*x + 74) % 65537
			a[i] = append(a[i], x%10)
		}
	}
	return a
}

// Unreduced returns for each stage of the elimination of a the largest number of bits of an entry, if the fractions
// are never reduced: p/q - (r/s)(t/u) becomes (psu - qrt)/(qsu). No row is exchanged, so each pivot must be nonzero.
func Unreduced(a [][]int64) []int {
	n := len(a)
	num, den := make([][]*big.Int, n), make([][]*big.Int, n)
	for i, row := range a {
		for _, x := range row {
			num[i], den[i] = append(num[i], big.NewInt(x)), append(den[i], big.NewInt(1))
		}
	}
	mul := func(x ...*big.Int) *big.Int {
		y := big.NewInt(1)
		for _, z := range x {
			y.Mul(y, z)
		}
		return y
	}
	var out []int
	for k := 0; ; k++ {
		longest := 0
		for i := range n {
			for j := range n {
				longest = max(longest, num[i][j].BitLen()+den[i][j].BitLen())
			}
		}
		out = append(out, longest)
		if k == n {
			return out
		}
		for i := k + 1; i < n; i++ {
			r, s := mul(num[i][k], den[k][k]), mul(den[i][k], num[k][k]) // the factor r/s of the pivot row
			for j := k + 1; j < n; j++ {
				t, u := num[k][j], den[k][j]
				p, q := num[i][j], den[i][j]
				num[i][j] = new(big.Int).Sub(mul(p, s, u), mul(q, r, t))
				den[i][j] = mul(q, s, u)
			}
			num[i][k], den[i][k] = new(big.Int), big.NewInt(1)
		}
	}
}

// SquaringBits returns the number of bits of the numbers 2, 2^2, (2^2)^2, ... after 0, 1, ..., n squarings.
func SquaringBits(n int) []int {
	x := big.NewInt(2)
	out := []int{x.BitLen()}
	for range n {
		x.Mul(x, x)
		out = append(out, x.BitLen())
	}
	return out
}

// Bareiss returns the determinant of a square integer matrix by an elimination with integers only. Each division has
// no remainder.
func Bareiss(a [][]int64) *big.Int {
	n := len(a)
	m := make([][]*big.Int, n)
	for i, row := range a {
		for _, x := range row {
			m[i] = append(m[i], big.NewInt(x))
		}
	}
	last := big.NewInt(1) // the pivot of the round before
	sign := int64(1)
	for k := range n {
		p := k
		for p < n && m[p][k].Sign() == 0 {
			p++
		}
		if p == n {
			return new(big.Int)
		}
		if p != k {
			m[k], m[p] = m[p], m[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				x := new(big.Int).Mul(m[k][k], m[i][j])
				x.Sub(x, new(big.Int).Mul(m[i][k], m[k][j]))
				rest := new(big.Int)
				m[i][j], rest = new(big.Int).QuoRem(x, last, rest)
				if rest.Sign() != 0 {
					panic("bruteforce: a division with a remainder")
				}
			}
		}
		last = m[k][k]
	}
	return new(big.Int).Mul(last, big.NewInt(sign))
}
