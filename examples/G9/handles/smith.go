// Package handles computes with the matrices of a handle decomposition
// (Chapter 7 of volume G9): the homology with generators, by the Smith normal
// form, and the reduction of a matrix by handle slides with a record of the
// steps. All numbers are exact integers.
package handles

import "math/big"

// Matrix is a matrix of integers. One of the two sizes can be 0.
type Matrix struct {
	Rows, Cols int
	A          [][]*big.Int
}

// Zero returns the zero matrix with r rows and c columns.
func Zero(r, c int) *Matrix {
	m := &Matrix{Rows: r, Cols: c, A: make([][]*big.Int, r)}
	for i := range m.A {
		m.A[i] = make([]*big.Int, c)
		for j := range m.A[i] {
			m.A[i][j] = new(big.Int)
		}
	}
	return m
}

// Identity returns the unit matrix with n rows.
func Identity(n int) *Matrix {
	m := Zero(n, n)
	for i := range m.A {
		m.A[i][i].SetInt64(1)
	}
	return m
}

// New returns the matrix with the given rows. There must be at least one row.
func New(rows ...[]int64) *Matrix {
	m := Zero(len(rows), len(rows[0]))
	for i, row := range rows {
		for j, x := range row {
			m.A[i][j].SetInt64(x)
		}
	}
	return m
}

// Copy returns a copy that has no number in common with m.
func (m *Matrix) Copy() *Matrix { return m.columns(0) }

// columns returns a copy of the columns with the numbers k, k+1, and so on.
func (m *Matrix) columns(k int) *Matrix {
	c := Zero(m.Rows, m.Cols-k)
	for i := range c.A {
		for j := range c.A[i] {
			c.A[i][j].Set(m.A[i][k+j])
		}
	}
	return c
}

// Times returns the product m b.
func (m *Matrix) Times(b *Matrix) *Matrix {
	if m.Cols != b.Rows {
		panic("handles: the sizes do not fit")
	}
	p := Zero(m.Rows, b.Cols)
	t := new(big.Int)
	for i := range p.A {
		for j := range p.A[i] {
			for k := 0; k < m.Cols; k++ {
				p.A[i][j].Add(p.A[i][j], t.Mul(m.A[i][k], b.A[k][j]))
			}
		}
	}
	return p
}

// IsZero says whether all entries are 0.
func (m *Matrix) IsZero() bool { r, _ := m.least(0, nil, nil); return r < 0 }

// Equal says whether the two matrices have the same size and entries.
func (m *Matrix) Equal(b *Matrix) bool {
	if m.Rows != b.Rows || m.Cols != b.Cols {
		return false
	}
	for i := range m.A {
		for j := range m.A[i] {
			if m.A[i][j].Cmp(b.A[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// addRow adds x times row j to row i.
func (m *Matrix) addRow(i, j int, x *big.Int) {
	t := new(big.Int)
	for k := 0; k < m.Cols; k++ {
		m.A[i][k].Add(m.A[i][k], t.Mul(x, m.A[j][k]))
	}
}

// addCol adds x times column j to column i.
func (m *Matrix) addCol(i, j int, x *big.Int) {
	t := new(big.Int)
	for k := 0; k < m.Rows; k++ {
		m.A[k][i].Add(m.A[k][i], t.Mul(x, m.A[k][j]))
	}
}

func (m *Matrix) swapRows(i, j int) { m.A[i], m.A[j] = m.A[j], m.A[i] }

func (m *Matrix) swapCols(i, j int) {
	for _, row := range m.A {
		row[i], row[j] = row[j], row[i]
	}
}

// least returns the place of a nonzero entry with the least absolute value.
// It looks only at rows and columns from t on that are not marked as done. If
// all these entries are 0, it returns -1, -1.
func (m *Matrix) least(t int, rowDone, colDone []bool) (int, int) {
	r, c := -1, -1
	for i := t; i < m.Rows; i++ {
		for j := t; j < m.Cols; j++ {
			if rowDone != nil && (rowDone[i] || colDone[j]) || m.A[i][j].Sign() == 0 {
				continue
			}
			if r < 0 || m.A[i][j].CmpAbs(m.A[r][c]) < 0 {
				r, c = i, j
			}
		}
	}
	return r, c
}

// minus returns -(a/b), with the quotient rounded towards 0.
func minus(a, b *big.Int) *big.Int { q := new(big.Int).Quo(a, b); return q.Neg(q) }

// region smith
// Form is the Smith normal form S = U D V of an integer matrix D. P is the
// inverse of U, and Rank is the number of entries of S that are not 0.
type Form struct {
	S, U, P, V *Matrix
	Rank       int
}

// Smith computes the normal form of d.
func Smith(d *Matrix) *Form {
	f := &Form{S: d.Copy(), U: Identity(d.Rows), P: Identity(d.Rows), V: Identity(d.Cols)}
	for {
		t := f.Rank
		r, c := f.S.least(t, nil, nil)
		if r < 0 {
			return f
		}
		f.S.swapRows(t, r)
		f.U.swapRows(t, r)
		f.P.swapCols(t, r)
		f.S.swapCols(t, c)
		f.V.swapCols(t, c)
		if f.clear(t) {
			f.Rank++
		}
	}
}

// row adds x times row j != i to row i of S and keeps S = U D V and U P = 1.
func (f *Form) row(i, j int, x *big.Int) {
	f.S.addRow(i, j, x)
	f.U.addRow(i, j, x)
	f.P.addCol(j, i, new(big.Int).Neg(x))
}

// clear uses the pivot at (t, t) on its column, its row and the block behind
// it. It returns false if an entry with a smaller absolute value appeared.
func (f *Form) clear(t int) bool {
	s, done := f.S, true
	for i := t + 1; i < s.Rows; i++ {
		f.row(i, t, minus(s.A[i][t], s.A[t][t]))
		done = done && s.A[i][t].Sign() == 0
	}
	for j := t + 1; j < s.Cols; j++ {
		q := minus(s.A[t][j], s.A[t][t])
		s.addCol(j, t, q)
		f.V.addCol(j, t, q)
		done = done && s.A[t][j].Sign() == 0
	}
	for i := t + 1; done && i < s.Rows; i++ {
		for j := t + 1; j < s.Cols; j++ {
			if new(big.Int).Rem(s.A[i][j], s.A[t][t]).Sign() != 0 {
				f.row(t, i, big.NewInt(1)) // the next pass finds a remainder in row t
				return false
			}
		}
	}
	if done && s.A[t][t].Sign() < 0 {
		x := big.NewInt(-2) // the factor 1 - 2 = -1, which is its own inverse
		s.addRow(t, t, x)
		f.U.addRow(t, t, x)
		f.P.addCol(t, t, x)
	}
	return done
}

// endregion

// region homology
// Group is a homology group: Z^Free and the cyclic groups of the orders in
// Torsion. Column i of Cycles is a cycle that generates the summand i, where
// the summands of finite order come first.
type Group struct {
	Free    int
	Torsion []*big.Int
	Cycles  *Matrix
}

// Homology returns the groups H_0, ..., H_n of the complex with the matrices
// d[1], ..., d[n]. The entry d[0] has no rows and one column for each 0-handle.
func Homology(d []*Matrix) []Group {
	groups := make([]Group, len(d))
	for k := range d {
		next := Zero(d[k].Cols, 0)
		if k+1 < len(d) {
			next = d[k+1]
		}
		f := Smith(next)
		rest := f.P.columns(f.Rank)
		g := Smith(d[k].Times(rest))
		free := rest.Times(g.V).columns(g.Rank)
		h := Group{Free: free.Cols, Cycles: free}
		for i := f.Rank - 1; i >= 0; i-- {
			if a := f.S.A[i][i]; a.Cmp(big.NewInt(1)) > 0 {
				h.Torsion = append([]*big.Int{a}, h.Torsion...)
				h.Cycles = before(f.P, i, h.Cycles)
			}
		}
		groups[k] = h
	}
	return groups
}

// endregion

// before returns m with the column i of p in front of it.
func before(p *Matrix, i int, m *Matrix) *Matrix {
	b := Zero(m.Rows, m.Cols+1)
	for r := range b.A {
		b.A[r][0].Set(p.A[r][i])
		for c := range m.A[r] {
			b.A[r][c+1].Set(m.A[r][c])
		}
	}
	return b
}
