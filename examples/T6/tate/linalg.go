package tate

import (
	"errors"
	"math/big"
)

// mat is a matrix of big integers, stored by rows.
type mat [][]*big.Int

func toBig(a [][]int64) mat {
	m := make(mat, len(a))
	for i, row := range a {
		m[i] = make([]*big.Int, len(row))
		for j, x := range row {
			m[i][j] = big.NewInt(x)
		}
	}
	return m
}

func lessAbs(x, y *big.Int) bool { return x.CmpAbs(y) < 0 }

// smith returns the invariant factors d_1 | d_2 | ... | d_r of a, with r the rank, all positive.
func smith(a mat) []*big.Int {
	m := len(a)
	if m == 0 {
		return nil
	}
	n := len(a[0])
	b := make(mat, m)
	for i := range a {
		b[i] = make([]*big.Int, n)
		for j := range a[i] {
			b[i][j] = new(big.Int).Set(a[i][j])
		}
	}
	var diag []*big.Int
	q, t := new(big.Int), new(big.Int)
	for s := 0; s < m && s < n; s++ {
		// Move a nonzero entry of least size to (s, s).
		pi, pj := -1, -1
		for i := s; i < m; i++ {
			for j := s; j < n; j++ {
				if b[i][j].Sign() != 0 && (pi < 0 || lessAbs(b[i][j], b[pi][pj])) {
					pi, pj = i, j
				}
			}
		}
		if pi < 0 {
			break
		}
		for {
			b[s], b[pi] = b[pi], b[s]
			for i := range m {
				b[i][s], b[i][pj] = b[i][pj], b[i][s]
			}
			// Clear the column and the row of the pivot; a remainder gives a smaller pivot.
			pi, pj = -1, -1
			for i := s + 1; i < m; i++ {
				if b[i][s].Sign() != 0 {
					q.Quo(b[i][s], b[s][s])
					for j := s; j < n; j++ {
						b[i][j].Sub(b[i][j], t.Mul(q, b[s][j]))
					}
					if b[i][s].Sign() != 0 && (pi < 0 || lessAbs(b[i][s], b[pi][pj])) {
						pi, pj = i, s
					}
				}
			}
			for j := s + 1; j < n; j++ {
				if b[s][j].Sign() != 0 {
					q.Quo(b[s][j], b[s][s])
					for i := s; i < m; i++ {
						b[i][j].Sub(b[i][j], t.Mul(q, b[i][s]))
					}
					if b[s][j].Sign() != 0 && (pi < 0 || lessAbs(b[s][j], b[pi][pj])) {
						pi, pj = s, j
					}
				}
			}
			if pi < 0 {
				break
			}
		}
		diag = append(diag, new(big.Int).Abs(b[s][s]))
	}
	// Z/a + Z/b is Z/gcd(a,b) + Z/lcm(a,b); this puts the diagonal in the order of divisibility.
	for i := range diag {
		for j := i + 1; j < len(diag); j++ {
			g := new(big.Int).GCD(nil, nil, diag[i], diag[j])
			l := new(big.Int).Mul(diag[i], diag[j])
			l.Quo(l, g)
			diag[i], diag[j] = g, l
		}
	}
	return diag
}

// colEchelon brings a to column echelon form e = a u by unimodular column operations. It returns e, u and the
// number k of nonzero columns of e. The columns k, k+1, ... of u are a basis of the kernel of a. Column j < k of e has
// its first nonzero entry in a row p_j, the rows p_0 < p_1 < ... increase, and the later columns vanish in row p_j.
func colEchelon(a mat, n int) (mat, mat, int) {
	m := len(a)
	e := make(mat, m)
	for i := range a {
		e[i] = make([]*big.Int, n)
		for j := range n {
			e[i][j] = new(big.Int).Set(a[i][j])
		}
	}
	u := make(mat, n)
	for i := range n {
		u[i] = make([]*big.Int, n)
		for j := range n {
			u[i][j] = big.NewInt(0)
		}
		u[i][i].SetInt64(1)
	}
	swap := func(x mat, c, d int) {
		for i := range x {
			x[i][c], x[i][d] = x[i][d], x[i][c]
		}
	}
	sub := func(x mat, c, d int, q *big.Int) { // column c minus q times column d
		t := new(big.Int)
		for i := range x {
			x[i][c].Sub(x[i][c], t.Mul(q, x[i][d]))
		}
	}
	k := 0
	q := new(big.Int)
	for i := 0; i < m && k < n; i++ {
		for {
			p := -1
			for c := k; c < n; c++ {
				if e[i][c].Sign() != 0 && (p < 0 || lessAbs(e[i][c], e[i][p])) {
					p = c
				}
			}
			if p < 0 {
				break
			}
			swap(e, k, p)
			swap(u, k, p)
			done := true
			for c := k + 1; c < n; c++ {
				if e[i][c].Sign() != 0 {
					q.Quo(e[i][c], e[i][k])
					sub(e, c, k, q)
					sub(u, c, k, q)
					done = done && e[i][c].Sign() == 0
				}
			}
			if done {
				k++
				break
			}
		}
	}
	return e, u, k
}

// homology returns the invariant factors of Z/B, where Z is the set of x in Z^b with g x in the lattice LC and B is
// the image of f plus the lattice LB. Here f maps Z^a to Z^b and g maps Z^b to Z^c. A free part is an error.
func homology(f, g, lb, lc [][]int64) ([]int64, error) {
	b := len(g[0])
	// The kernel of the map (x, y) -> g x + LC y, cut to its first b coordinates, is Z.
	joint := make([][]int64, len(g))
	for i := range g {
		joint[i] = append(append([]int64{}, g[i]...), lc[i]...)
	}
	width := b + len(lc[0])
	_, u, k := colEchelon(toBig(joint), width)
	gens := make(mat, b)
	for i := range b {
		gens[i] = u[i][k:]
	}
	zb, _, rank := colEchelon(gens, width-k)
	// Write each generator of B in the basis of Z, by the echelon form.
	var bgens [][]*big.Int
	for j := range len(f[0]) {
		v := make([]*big.Int, b)
		for i := range b {
			v[i] = big.NewInt(f[i][j])
		}
		bgens = append(bgens, v)
	}
	for j := range len(lb[0]) {
		v := make([]*big.Int, b)
		for i := range b {
			v[i] = big.NewInt(lb[i][j])
		}
		bgens = append(bgens, v)
	}
	y := make(mat, rank)
	for i := range y {
		y[i] = make([]*big.Int, len(bgens))
	}
	q, r, t := new(big.Int), new(big.Int), new(big.Int)
	for col, v := range bgens {
		row := 0
		for l := range rank {
			for zb[row][l].Sign() == 0 {
				row++
			}
			q.QuoRem(v[row], zb[row][l], r)
			if r.Sign() != 0 {
				return nil, errors.New("tate: an image vector is not a cycle")
			}
			y[l][col] = new(big.Int).Set(q)
			for i := range b {
				v[i].Sub(v[i], t.Mul(q, zb[i][l]))
			}
		}
		for i := range b {
			if v[i].Sign() != 0 {
				return nil, errors.New("tate: an image vector is not a cycle")
			}
		}
	}
	var inv []int64
	d := smith(y)
	if len(d) < rank {
		return nil, errors.New("tate: the homology group is infinite")
	}
	for _, x := range d {
		if x.Cmp(big.NewInt(1)) > 0 {
			inv = append(inv, x.Int64())
		}
	}
	return inv, nil
}

// det returns the determinant of a square matrix, by the fraction-free elimination of Bareiss.
func det(a mat) *big.Int {
	n := len(a)
	b := make(mat, n)
	for i := range a {
		b[i] = make([]*big.Int, n)
		for j := range a[i] {
			b[i][j] = new(big.Int).Set(a[i][j])
		}
	}
	s, prev := int64(1), big.NewInt(1)
	for k := 0; k < n-1; k++ {
		if b[k][k].Sign() == 0 {
			p := -1
			for i := k + 1; i < n; i++ {
				if b[i][k].Sign() != 0 {
					p = i
					break
				}
			}
			if p < 0 {
				return big.NewInt(0)
			}
			b[k], b[p], s = b[p], b[k], -s
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				x := new(big.Int).Mul(b[i][j], b[k][k])
				x.Sub(x, new(big.Int).Mul(b[i][k], b[k][j]))
				b[i][j] = x.Quo(x, prev)
			}
		}
		prev = b[k][k]
	}
	return new(big.Int).Mul(b[n-1][n-1], big.NewInt(s))
}
