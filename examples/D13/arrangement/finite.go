package arrangement

import (
	"math/big"
)

// IntRow returns integers c_1, ..., c_n, d with the same hyperplane c·x = d as h.
func (h Hyperplane) IntRow() []*big.Int {
	l := big.NewInt(1)
	for _, v := range h.row() {
		d := v.Denom()
		g := new(big.Int).GCD(nil, nil, l, d)
		l.Mul(l, new(big.Int).Quo(d, g))
	}
	out := make([]*big.Int, len(h.A)+1)
	for i, v := range h.row() {
		w := new(big.Rat).Mul(v, new(big.Rat).SetInt(l))
		out[i] = new(big.Int).Set(w.Num())
	}
	return out
}

// Count returns the number of points of F_p^n that lie on none of the hyperplanes, with the equations IntRow
// read modulo the prime p. It checks all p^n points.
func (a Arr) Count(p int64) int64 {
	// region count
	rows := make([][]int64, len(a.H))
	for i, h := range a.H {
		for _, v := range h.IntRow() {
			rows[i] = append(rows[i], new(big.Int).Mod(v, big.NewInt(p)).Int64())
		}
	}
	x := make([]int64, a.N)
	var free int64
	for {
		off := true
		for _, r := range rows {
			var s int64
			for c, v := range x {
				s = (s + r[c]*v) % p
			}
			if s == r[a.N] {
				off = false // x lies on this hyperplane
				break
			}
		}
		if off {
			free++
		}
		c := 0 // the next point, as a number in base p
		for c < a.N && x[c] == p-1 {
			x[c] = 0
			c++
		}
		if c == a.N {
			return free
		}
		x[c]++
	}
	// endregion
}

// det is the determinant of a square integer matrix, by elimination over Q.
func det(m [][]*big.Int) *big.Int {
	n := len(m)
	q := make([][]*big.Rat, n)
	for i := range m {
		q[i] = make([]*big.Rat, n)
		for j := range m[i] {
			q[i][j] = new(big.Rat).SetInt(m[i][j])
		}
	}
	d := big.NewRat(1, 1)
	for c := range n {
		p := -1
		for i := c; i < n; i++ {
			if q[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			return big.NewInt(0)
		}
		if p != c {
			q[p], q[c] = q[c], q[p]
			d.Neg(d)
		}
		d.Mul(d, q[c][c])
		for i := c + 1; i < n; i++ {
			f := new(big.Rat).Quo(q[i][c], q[c][c])
			for j := c; j < n; j++ {
				q[i][j].Sub(q[i][j], new(big.Rat).Mul(f, q[c][j]))
			}
		}
	}
	return new(big.Int).Set(d.Num())
}

// maxMinor returns a nonzero minor of the largest size of an integer matrix, or 1 for a matrix of rank 0. It picks
// independent rows one by one, and then independent columns of these rows.
func maxMinor(m [][]*big.Int) *big.Int {
	toRat := func(r []*big.Int) []*big.Rat {
		out := make([]*big.Rat, len(r))
		for i, v := range r {
			out[i] = new(big.Rat).SetInt(v)
		}
		return out
	}
	var rows [][]*big.Rat
	var ri []int
	for i, r := range m {
		if Rank(append(rows, toRat(r))) > len(rows) {
			rows = append(rows, toRat(r))
			ri = append(ri, i)
		}
	}
	if len(ri) == 0 {
		return big.NewInt(1)
	}
	var cols [][]*big.Rat
	var ci []int
	for c := range m[0] {
		col := make([]*big.Rat, len(ri))
		for k, i := range ri {
			col[k] = new(big.Rat).SetInt(m[i][c])
		}
		if Rank(append(cols, col)) > len(cols) {
			cols = append(cols, col)
			ci = append(ci, c)
		}
	}
	sub := make([][]*big.Int, len(ri))
	for k, i := range ri {
		for _, c := range ci {
			sub[k] = append(sub[k], m[i][c])
		}
	}
	return new(big.Int).Abs(det(sub))
}

// GoodN returns the number N of the finite field theorem: the product, over all subsets B of A, of a nonzero
// minor of the largest size of the matrix of the normal vectors of B and of the augmented matrix of B. For each
// prime p that does not divide N, the count over F_p equals χ(A, p).
func (a Arr) GoodN() *big.Int {
	n := big.NewInt(1)
	m := len(a.H)
	ints := make([][]*big.Int, m)
	for i, h := range a.H {
		ints[i] = h.IntRow()
	}
	for mask := 1; mask < 1<<m; mask++ {
		var aug, lin [][]*big.Int
		for k := range m {
			if mask>>k&1 == 1 {
				aug = append(aug, ints[k])
				lin = append(lin, ints[k][:a.N])
			}
		}
		n.Mul(n, maxMinor(aug))
		n.Mul(n, maxMinor(lin))
	}
	return n
}
