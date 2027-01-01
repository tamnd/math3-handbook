// Package rsk computes the Robinson-Schensted-Knuth correspondence, as in D6,
// Chapter 6. It inserts letters into tableaux by rows, undoes an insertion
// from a corner, and builds the pair of tableaux of a word, of a matrix with
// entries in ℕ and of a 0-1 matrix. It also builds growth diagrams by the local
// rules, computes Greene's numbers of a word by a flow in a network, and finds
// the number of permutations without long increasing subsequences from a
// determinant of Bessel series.
//
// A tableau is stored as its list of rows, from the top row down, and the
// letters are positive integers. Rows and columns are counted from 0 in the
// code and from 1 in the text.
package rsk

import (
	"errors"
	"sort"
)

// A Tableau is a filling of a Young diagram, stored row by row.
type Tableau [][]int

// Copy returns a deep copy of t.
func (t Tableau) Copy() Tableau {
	u := make(Tableau, len(t))
	for i, row := range t {
		u[i] = append([]int(nil), row...)
	}
	return u
}

// Shape returns the row lengths of t.
func (t Tableau) Shape() Partition {
	p := make(Partition, len(t))
	for i, row := range t {
		p[i] = len(row)
	}
	return p
}

// Size returns the number of cells of t.
func (t Tableau) Size() int {
	n := 0
	for _, row := range t {
		n += len(row)
	}
	return n
}

// Transpose returns the tableau whose rows are the columns of t.
func (t Tableau) Transpose() Tableau {
	if len(t) == 0 {
		return Tableau{}
	}
	u := make(Tableau, len(t[0]))
	for _, row := range t {
		for j, v := range row {
			u[j] = append(u[j], v)
		}
	}
	return u
}

// Equal reports whether t and u have the same shape and entries.
func (t Tableau) Equal(u Tableau) bool {
	if len(t) != len(u) {
		return false
	}
	for i := range t {
		if len(t[i]) != len(u[i]) {
			return false
		}
		for j := range t[i] {
			if t[i][j] != u[i][j] {
				return false
			}
		}
	}
	return true
}

// IsSemistandard reports whether the shape of t is a partition, the rows
// increase weakly and the columns increase strictly.
func (t Tableau) IsSemistandard() bool {
	for i, row := range t {
		if len(row) == 0 || (i > 0 && len(row) > len(t[i-1])) {
			return false
		}
		for j, v := range row {
			if v < 1 || (j > 0 && row[j-1] > v) || (i > 0 && t[i-1][j] >= v) {
				return false
			}
		}
	}
	return true
}

// IsDualSemistandard reports whether the transpose of t is semistandard:
// the rows increase strictly and the columns weakly.
func (t Tableau) IsDualSemistandard() bool {
	return t.Transpose().IsSemistandard()
}

// IsStandard reports whether t is semistandard with the entries 1, ..., n,
// each once.
func (t Tableau) IsStandard() bool {
	seen := make([]bool, t.Size()+1)
	for _, row := range t {
		for _, v := range row {
			if v < 1 || v >= len(seen) || seen[v] {
				return false
			}
			seen[v] = true
		}
	}
	return t.IsSemistandard()
}

// Weight returns the number of entries equal to 1, 2, ..., m, where m is the
// largest entry.
func (t Tableau) Weight() []int {
	var w []int
	for _, row := range t {
		for _, v := range row {
			for len(w) < v {
				w = append(w, 0)
			}
			w[v-1]++
		}
	}
	return w
}

// Descents returns the descent set of a standard tableau: the j such that
// j+1 lies in a lower row than j.
func (t Tableau) Descents() []int {
	row := make([]int, t.Size()+2)
	for i, r := range t {
		for _, v := range r {
			row[v] = i
		}
	}
	var d []int
	for j := 1; j < t.Size(); j++ {
		if row[j+1] > row[j] {
			d = append(d, j)
		}
	}
	return d
}

// ReadingWord returns the row word of t: the rows from the bottom row up,
// each read from left to right.
func (t Tableau) ReadingWord() []int {
	var w []int
	for i := len(t) - 1; i >= 0; i-- {
		w = append(w, t[i]...)
	}
	return w
}

// insert is row insertion (dual false) or dual row insertion (dual true). It
// returns the new tableau and the row and column of the new cell, and it
// does not change t.
func insert(t Tableau, x int, dual bool) (Tableau, int, int) {
	u := t.Copy()
	// region row-insert
	for r := 0; ; r++ {
		if r == len(u) {
			return append(u, []int{x}), r, 0
		}
		row := u[r]
		c := sort.Search(len(row), func(k int) bool {
			if dual {
				return row[k] >= x
			}
			return row[k] > x
		})
		if c == len(row) {
			u[r] = append(row, x)
			return u, r, c
		}
		row[c], x = x, row[c]
	}
	// endregion
}

// Insert returns T ← x and the row and column of its new cell. The letter x
// replaces the leftmost entry of the row that is greater than x, and the
// replaced entry goes to the next row.
func Insert(t Tableau, x int) (Tableau, int, int) { return insert(t, x, false) }

// DualInsert is dual row insertion: x replaces the leftmost entry that is
// greater than or equal to x.
func DualInsert(t Tableau, x int) (Tableau, int, int) { return insert(t, x, true) }

// ErrNotCorner reports a reverse bump from a cell that is not a corner.
var ErrNotCorner = errors.New("rsk: the last cell of this row is not a corner")

// reverseBump removes the last cell of row r, which must be a corner, and
// moves its entry up: in each higher row it replaces the rightmost entry
// that is less than it (dual: less than or equal to it). It returns the new
// tableau and the letter that leaves the first row.
func reverseBump(t Tableau, r int, dual bool) (Tableau, int, error) {
	if r < 0 || r >= len(t) || (r+1 < len(t) && len(t[r+1]) == len(t[r])) {
		return nil, 0, ErrNotCorner
	}
	u := t.Copy()
	x := u[r][len(u[r])-1]
	u[r] = u[r][:len(u[r])-1]
	if len(u[r]) == 0 {
		u = u[:r]
	}
	for q := r - 1; q >= 0; q-- {
		row := u[q]
		d := len(row) - 1
		for d >= 0 && (row[d] > x || (!dual && row[d] == x)) {
			d--
		}
		if d < 0 {
			return nil, 0, errors.New("rsk: no entry to replace")
		}
		row[d], x = x, row[d]
	}
	return u, x, nil
}

// ReverseBump undoes a row insertion whose new cell is the last cell of row r.
func ReverseBump(t Tableau, r int) (Tableau, int, error) { return reverseBump(t, r, false) }

// DualReverseBump undoes a dual row insertion.
func DualReverseBump(t Tableau, r int) (Tableau, int, error) { return reverseBump(t, r, true) }

// RS returns the insertion tableau P(w) and the recording tableau Q(w) of a
// word w with positive letters. The entry k of Q(w) sits in the cell that the
// k-th insertion creates.
func RS(w []int) (Tableau, Tableau) {
	top := make([]int, len(w))
	for i := range top {
		top[i] = i + 1
	}
	return ArrayRSK(top, w, false)
}

// ArrayRSK inserts the bottom line of a two-line array into P and records the
// top line in Q. With dual true it uses dual row insertion.
func ArrayRSK(top, bottom []int, dual bool) (Tableau, Tableau) {
	p, q := Tableau{}, Tableau{}
	// region rsk-array
	for k := range bottom {
		var r int
		p, r, _ = insert(p, bottom[k], dual)
		if r == len(q) {
			q = append(q, nil)
		}
		q[r] = append(q[r], top[k]) // Q gets the new cell of P
	}
	// endregion
	return p, q
}

// InverseArrayRSK returns the two-line array of a pair (P, Q) of the same
// shape. It removes the cells of the largest entry of Q from right to left
// and undoes the insertions in P.
func InverseArrayRSK(p, q Tableau, dual bool) ([]int, []int, error) {
	if !p.Shape().Equal(q.Shape()) {
		return nil, nil, errors.New("rsk: the shapes differ")
	}
	p, q = p.Copy(), q.Copy()
	n := p.Size()
	top, bottom := make([]int, n), make([]int, n)
	for k := n - 1; k >= 0; k-- {
		// the rightmost cell with the largest entry of Q
		br, bc, bv := -1, -1, 0
		for r, row := range q {
			for c, v := range row {
				if v > bv || (v == bv && c > bc) {
					br, bc, bv = r, c, v
				}
			}
		}
		if bc != len(q[br])-1 {
			return nil, nil, ErrNotCorner
		}
		var x int
		var err error
		p, x, err = reverseBump(p, br, dual)
		if err != nil {
			return nil, nil, err
		}
		q[br] = q[br][:bc]
		if len(q[br]) == 0 {
			q = q[:br]
		}
		top[k], bottom[k] = bv, x
	}
	return top, bottom, nil
}

// InverseRS returns the word w with RS(w) = (P, Q), for a standard Q.
func InverseRS(p, q Tableau) ([]int, error) {
	_, w, err := InverseArrayRSK(p, q, false)
	return w, err
}

// A Matrix has entries in ℕ; a[i][j] is the entry in row i+1 and column j+1.
type Matrix [][]int

// Array returns the two-line array of a: the pair (i, j) occurs a[i-1][j-1]
// times, and the pairs are sorted by i and then by j.
func (a Matrix) Array() ([]int, []int) {
	var top, bottom []int
	for i, row := range a {
		for j, v := range row {
			for range v {
				top = append(top, i+1)
				bottom = append(bottom, j+1)
			}
		}
	}
	return top, bottom
}

// Transpose returns the transpose of a, with as many rows as the longest row
// of a.
func (a Matrix) Transpose() Matrix {
	m := 0
	for _, row := range a {
		m = max(m, len(row))
	}
	b := make(Matrix, m)
	for j := range b {
		b[j] = make([]int, len(a))
		for i, row := range a {
			if j < len(row) {
				b[j][i] = row[j]
			}
		}
	}
	return b
}

// MatrixOf returns the matrix with rows rows and cols columns of a two-line
// array.
func MatrixOf(top, bottom []int, rows, cols int) Matrix {
	a := make(Matrix, rows)
	for i := range a {
		a[i] = make([]int, cols)
	}
	for k := range top {
		a[top[k]-1][bottom[k]-1]++
	}
	return a
}

// RSK returns the pair (P, Q) of a matrix with entries in ℕ.
func RSK(a Matrix) (Tableau, Tableau) {
	top, bottom := a.Array()
	return ArrayRSK(top, bottom, false)
}

// DualRSK returns the pair (P, Q) of a 0-1 matrix by dual row insertion.
func DualRSK(a Matrix) (Tableau, Tableau) {
	top, bottom := a.Array()
	return ArrayRSK(top, bottom, true)
}

// Standardize numbers the letters of w by size, and equal letters from left
// to right, so that the result is a permutation of 1, ..., len(w).
func Standardize(w []int) []int {
	idx := make([]int, len(w))
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(a, b int) bool { return w[idx[a]] < w[idx[b]] })
	s := make([]int, len(w))
	for rank, i := range idx {
		s[i] = rank + 1
	}
	return s
}

// Inverse returns the inverse of a permutation of 1, ..., n.
func Inverse(w []int) []int {
	v := make([]int, len(w))
	for i, x := range w {
		v[x-1] = i + 1
	}
	return v
}

// WordDescents returns the i with w_i > w_{i+1}, counted from 1.
func WordDescents(w []int) []int {
	var d []int
	for i := 0; i+1 < len(w); i++ {
		if w[i] > w[i+1] {
			d = append(d, i+1)
		}
	}
	return d
}

// KnuthNeighbors returns the words that differ from w by one elementary Knuth
// move: xzy ↔ zxy for x ≤ y < z, and yxz ↔ yzx for x < y ≤ z.
func KnuthNeighbors(w []int) [][]int {
	var out [][]int
	swap := func(i int) {
		v := append([]int(nil), w...)
		v[i], v[i+1] = v[i+1], v[i]
		out = append(out, v)
	}
	for i := 0; i+2 < len(w); i++ {
		a, b, c := w[i], w[i+1], w[i+2]
		if a <= c && c < b { // x z y -> z x y
			swap(i)
		}
		if b <= c && c < a { // z x y -> x z y
			swap(i)
		}
		if b < a && a <= c { // y x z -> y z x
			swap(i + 1)
		}
		if c < a && a <= b { // y z x -> y x z
			swap(i + 1)
		}
	}
	return out
}
