package sparse

import "math"

// BasisPursuit returns a solution of Ax = y with the smallest sum of sizes.
// The slice a holds the real columns of A, and the first m of them must be
// linearly independent. It is the simplex method on x = u - v: a tableau of
// the current basis in which each basic entry has its sign taken out, so that
// the sum over a column of the tableau is the product of the column of A with
// the current dual vector. The method stops when no such product exceeds 1.
// A slightly changed copy of y picks the pivots, so that no step has length 0
// and the method cannot run in a cycle; the values belong to y itself.
func BasisPursuit(a [][]float64, y []float64) []float64 {
	m, n := len(y), len(a)
	t := make([][]float64, m) // row i: the n columns, then the value of the basic entry, then its changed copy
	r := Rand(1)
	for i := range t {
		t[i] = make([]float64, n+2)
		for j := range a {
			t[i][j] = a[j][i]
		}
		t[i][n], t[i][n+1] = y[i], y[i]+1e-7*(1+r.Float())
	}
	basis, sign := make([]int, m), make([]float64, m)
	for j := range m { // Gauss-Jordan elimination on the first m columns
		p := j
		for i := j; i < m; i++ {
			if math.Abs(t[i][j]) > math.Abs(t[p][j]) {
				p = i
			}
		}
		t[j], t[p] = t[p], t[j]
		pivot(t, j, j)
		basis[j] = j
	}
	for i := range t {
		sign[i] = 1
		if t[i][n+1] < 0 {
			sign[i] = -1
			scale(t[i], -1)
		}
	}
	const eps = 1e-9
	price := make([]float64, n)
	for {
		clear(price)
		for i := range t {
			for j, v := range t[i][:n] {
				price[j] += v
			}
		}
		enter, most, s := -1, 1+eps, 0.0
		for j, c := range price {
			if math.Abs(c) > most {
				enter, most, s = j, math.Abs(c), math.Copysign(1, c)
			}
		}
		if enter < 0 {
			break
		}
		leave, step := -1, math.Inf(1)
		for i := range t {
			if d := s * t[i][enter]; d > eps && t[i][n+1]/d < step {
				leave, step = i, t[i][n+1]/d
			}
		}
		pivot(t, leave, enter)
		scale(t[leave], s) // the new entry has the sign s
		basis[leave], sign[leave] = enter, s
	}
	x := make([]float64, n)
	for i, j := range basis {
		x[j] = sign[i] * t[i][n]
	}
	return x
}

func scale(r []float64, c float64) {
	for i := range r {
		r[i] *= c
	}
}

// pivot makes column j of the tableau the unit vector with its 1 in row p.
func pivot(t [][]float64, p, j int) {
	scale(t[p], 1/t[p][j])
	for i := range t {
		if r, q, c := t[i], t[p], t[i][j]; i != p && c != 0 {
			for l := range r {
				r[l] -= c * q[l]
			}
		}
	}
}
