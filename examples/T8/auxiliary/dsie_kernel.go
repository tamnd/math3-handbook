// Package auxiliary computes lattices of integer solutions, Thue's auxiliary
// polynomials and the numbers of the chapter on Siegel's lemma.
package auxiliary

import "sort"

func dot(u, v []int64) int64 {
	var s int64
	for i := range u {
		s += u[i] * v[i]
	}
	return s
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	if a < 0 {
		return -a
	}
	return a
}

// floorDiv rounds the quotient down, also for negative numbers.
func floorDiv(a, b int64) int64 {
	q := a / b
	if (a%b != 0) && ((a < 0) != (b < 0)) {
		q--
	}
	return q
}

// region kernel

// Kernel returns a basis of the lattice of integer solutions of ax = 0,
// sorted by length. It starts from the unit vectors and takes one row after
// the other. The Euclidean algorithm on the values of the row leaves one
// vector with a value that is not zero, and this vector is dropped.
func Kernel(a [][]int64) [][]int64 {
	n := len(a[0])
	vs := make([][]int64, n)
	for i := range vs {
		vs[i] = make([]int64, n)
		vs[i][i] = 1
	}
	for _, row := range a {
		for {
			p, nz := -1, 0
			for i, v := range vs {
				if d := dot(row, v); d != 0 {
					nz++
					if p < 0 || abs(d) < abs(dot(row, vs[p])) {
						p = i
					}
				}
			}
			if nz == 0 {
				break
			}
			if nz == 1 {
				vs = append(vs[:p], vs[p+1:]...)
				break
			}
			dp := dot(row, vs[p])
			for i, v := range vs {
				if d := dot(row, v); i != p && d != 0 {
					vs[i] = addMul(v, -floorDiv(d, dp), vs[p])
				}
			}
		}
		shorten(vs)
	}
	sort.SliceStable(vs, func(i, j int) bool { return dot(vs[i], vs[i]) < dot(vs[j], vs[j]) })
	return vs
}

// endregion

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

// addMul returns u + c v.
func addMul(u []int64, c int64, v []int64) []int64 {
	w := make([]int64, len(u))
	for i := range u {
		w[i] = u[i] + c*v[i]
	}
	return w
}

// shorten subtracts multiples of one vector from another as long as this
// makes a vector shorter. The vectors stay a basis of the same lattice.
func shorten(b [][]int64) {
	for again := true; again; {
		again = false
		for i := range b {
			for j := range b {
				if i == j {
					continue
				}
				n := dot(b[j], b[j])
				c := floorDiv(2*dot(b[i], b[j])+n, 2*n)
				if v := addMul(b[i], -c, b[j]); dot(v, v) < dot(b[i], b[i]) {
					b[i] = v
					again = true
				}
			}
		}
	}
}

// Det returns the determinant of a square integer matrix (Bareiss's method,
// exact as long as no number overflows).
func Det(m [][]int64) int64 {
	n := len(m)
	a := make([][]int64, n)
	for i := range m {
		a[i] = append([]int64(nil), m[i]...)
	}
	sign, prev := int64(1), int64(1)
	for k := 0; k < n-1; k++ {
		if a[k][k] == 0 {
			r := k + 1
			for r < n && a[r][k] == 0 {
				r++
			}
			if r == n {
				return 0
			}
			a[k], a[r] = a[r], a[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				a[i][j] = (a[i][j]*a[k][k] - a[i][k]*a[k][j]) / prev
			}
		}
		prev = a[k][k]
	}
	return sign * a[n-1][n-1]
}

// Gram returns the matrix of the scalar products of the rows of b.
func Gram(b [][]int64) [][]int64 {
	g := make([][]int64, len(b))
	for i := range b {
		g[i] = make([]int64, len(b))
		for j := range b {
			g[i][j] = dot(b[i], b[j])
		}
	}
	return g
}

// MinorGCD returns the greatest common divisor of the M x M minors of the
// M x N matrix a.
func MinorGCD(a [][]int64) int64 {
	m, n := len(a), len(a[0])
	cols := make([]int, m)
	var g int64
	var rec func(i, from int)
	rec = func(i, from int) {
		if i == m {
			sub := make([][]int64, m)
			for r := range a {
				for _, c := range cols {
					sub[r] = append(sub[r], a[r][c])
				}
			}
			g = gcd(g, Det(sub))
			return
		}
		for c := from; c < n; c++ {
			cols[i] = c
			rec(i+1, c+1)
		}
	}
	rec(0, 0)
	return g
}

// CovolumeSquared returns det(A A^T) and D, so that the covolume of the
// lattice of solutions is sqrt(det(A A^T))/D.
func CovolumeSquared(a [][]int64) (int64, int64) {
	return Det(Gram(a)), MinorGCD(a)
}
