package dbcx

import "github.com/tamnd/math3-handbook/examples/A10/chcx"

// Stairs is the result of Staircase. X holds x_0, ..., x_{R-1}, and End is
// the image of the last one under d_I. If Cocycle is true, the sum of the X
// is a cocycle of the total complex, and End is 0.
type Stairs struct {
	R       int
	X       [][]int64
	End     []int64
	Cocycle bool
}

// Staircase starts with an element x0 at (p, q) whose image under d_II is 0.
// It finds the largest r for which the class of x0 lives to the page r of
// the first spectral sequence.
func Staircase(c chcx.Double, prime int64, p, q int, x0 []int64) Stairs {
	_, last := columns(c)
	best := Stairs{R: 1, X: [][]int64{x0}}
	for r := 2; p+r-1 <= last; r++ {
		xs, ok := climb(c, prime, p, q, x0, r)
		if !ok {
			best.End = times(c.DI(p+best.R-1, q-best.R+1), best.X[best.R-1], prime)
			return best
		}
		best = Stairs{R: r, X: append([][]int64{x0}, xs...)}
	}
	best.Cocycle = true
	return best
}

// climb solves d_I x_{i-1} = (-1)^{p+i-1} d_II x_i for i = 1, ..., r-1, with
// all x_i together.
func climb(c chcx.Double, prime int64, p, q int, x0 []int64, r int) ([][]int64, bool) {
	at := make([]int, r+1) // the first unknown of x_i is at[i]
	for i := 1; i < r; i++ {
		at[i+1] = at[i] + c.Dims[[2]int{p + i, q - i}]
	}
	var m chcx.Matrix
	var b []int64
	for i := 1; i < r; i++ {
		s := int64(1)
		if (p+i-1)%2 != 0 {
			s = -1
		}
		up := c.DII(p+i, q-i)
		right := c.DI(p+i-1, q-i+1)
		for row := 0; row < c.Dims[[2]int{p + i, q - i + 1}]; row++ {
			line := make([]int64, at[r])
			for j := at[i]; j < at[i+1]; j++ {
				line[j] = s * up[row][j-at[i]]
			}
			rhs := int64(0)
			if i == 1 {
				for j, v := range x0 {
					rhs += right[row][j] * v
				}
			} else {
				for j := at[i-1]; j < at[i]; j++ {
					line[j] -= right[row][j-at[i-1]]
				}
			}
			m = append(m, line)
			b = append(b, rhs)
		}
	}
	x, ok := solve(m, b, at[r], prime)
	if !ok {
		return nil, false
	}
	var xs [][]int64
	for i := 1; i < r; i++ {
		xs = append(xs, x[at[i]:at[i+1]])
	}
	return xs, true
}

// solve returns a solution of m x = b with n unknowns modulo the prime.
func solve(m chcx.Matrix, b []int64, n int, prime int64) ([]int64, bool) {
	a := make([][]int64, len(m))
	for i := range m {
		a[i] = make([]int64, n+1)
		for j := 0; j < n; j++ {
			a[i][j] = mod(m[i][j], prime)
		}
		a[i][n] = mod(b[i], prime)
	}
	x := make([]int64, n)
	var pivots []int
	row := 0
	for col := 0; col < n && row < len(a); col++ {
		k := row
		for k < len(a) && a[k][col] == 0 {
			k++
		}
		if k == len(a) {
			continue
		}
		a[row], a[k] = a[k], a[row]
		inv := inverse(a[row][col], prime)
		for j := range a[row] {
			a[row][j] = a[row][j] * inv % prime
		}
		for i := range a {
			if t := a[i][col]; i != row && t != 0 {
				for j := range a[i] {
					a[i][j] = mod(a[i][j]-t*a[row][j], prime)
				}
			}
		}
		pivots = append(pivots, col)
		row++
	}
	for i := row; i < len(a); i++ {
		if a[i][n] != 0 {
			return nil, false
		}
	}
	for i, col := range pivots {
		x[col] = a[i][n]
	}
	return x, true
}

func times(m chcx.Matrix, x []int64, prime int64) []int64 {
	out := make([]int64, len(m))
	for i := range m {
		for j, v := range x {
			out[i] = mod(out[i]+m[i][j]*v, prime)
		}
	}
	return out
}

func mod(a, p int64) int64 { return (a%p + p) % p }

func inverse(a, p int64) int64 {
	for b := int64(1); b < p; b++ {
		if a*b%p == 1 {
			return b
		}
	}
	return 0
}
