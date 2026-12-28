package linear

import "fmt"

// Mat is a square matrix over a finite field, as a list of rows.
type Mat [][]int

// Diag returns the diagonal matrix with the entries d.
func Diag(d ...int) Mat {
	m := make(Mat, len(d))
	for i := range m {
		m[i] = make([]int, len(d))
		m[i][i] = d[i]
	}
	return m
}

// One returns the identity matrix of size n.
func One(n int) Mat {
	d := make([]int, n)
	for i := range d {
		d[i] = 1
	}
	return Diag(d...)
}

// Elementary returns the matrix 1 + cE_ij. The rows and columns have the
// numbers 0, 1, ..., n-1.
func Elementary(n, i, j, c int) Mat {
	m := One(n)
	m[i][j] = c
	return m
}

// Key is a name for m that can be a key of a map.
func (m Mat) Key() string { return fmt.Sprint([][]int(m)) }

func (m Mat) clone() Mat {
	c := make(Mat, len(m))
	for i, row := range m {
		c[i] = append([]int(nil), row...)
	}
	return c
}

// Apply returns the vector mv.
func (f *Field) Apply(m Mat, v []int) []int {
	w := make([]int, len(v))
	for i, row := range m {
		for j, a := range row {
			w[i] = f.Add[w[i]][f.Mul[a][v[j]]]
		}
	}
	return w
}

// Times returns the product of the matrices ms.
func (f *Field) Times(ms ...Mat) Mat {
	a := ms[0]
	for _, b := range ms[1:] {
		c := make(Mat, len(a))
		for i := range c {
			c[i] = make([]int, len(a))
			for j := range c[i] {
				for k := range b {
					c[i][j] = f.Add[c[i][j]][f.Mul[a[i][k]][b[k][j]]]
				}
			}
		}
		a = c
	}
	return a
}

// addRow adds c times row j to row i.
func (f *Field) addRow(m Mat, i, j, c int) {
	for k := range m[i] {
		m[i][k] = f.Add[m[i][k]][f.Mul[c][m[j][k]]]
	}
}

// addColumn adds c times column j to column i.
func (f *Field) addColumn(m Mat, i, j, c int) {
	for k := range m {
		m[k][i] = f.Add[m[k][i]][f.Mul[c][m[k][j]]]
	}
}

// Det returns the determinant of m.
func (f *Field) Det(m Mat) int {
	m, d := m.clone(), 1
	for k := range m {
		i := k
		for i < len(m) && m[i][k] == 0 {
			i++
		}
		if i == len(m) {
			return 0
		}
		if i > k {
			m[i], m[k], d = m[k], m[i], f.Neg(d)
		}
		d = f.Mul[d][m[k][k]]
		for i := k + 1; i < len(m); i++ {
			f.addRow(m, i, k, f.Neg(f.Mul[m[i][k]][f.Inv(m[k][k])]))
		}
	}
	return d
}

// A Step is the matrix 1 + CE_ij.
type Step struct{ I, J, C int }

// Transvections writes a matrix of determinant 1 as a product of matrices
// 1 + cE_ij, with the row operations of the proof of thm:pslq-generate.
func (f *Field) Transvections(m Mat) (steps []Step) {
	m = m.clone()
	add := func(i, j, c int) {
		if c != 0 {
			f.addRow(m, i, j, c)
			steps = append(steps, Step{i, j, f.Neg(c)})
		}
	}
	n := len(m)
	for k := range n - 1 {
		i := k + 1
		for i < n && m[i][k] == 0 {
			i++
		}
		if m[k][k] != 1 {
			if i == n { // only the diagonal entry of the column is not 0
				i = k + 1
				add(i, k, 1)
			}
			add(k, i, f.Mul[f.Add[1][f.Neg(m[k][k])]][f.Inv(m[i][k])])
		}
		for i := k + 1; i < n; i++ {
			add(i, k, f.Neg(m[i][k]))
		}
	}
	for k := n - 1; k > 0; k-- {
		for i := range k {
			add(i, k, f.Neg(m[i][k]))
		}
	}
	return steps
}

// Cell returns the permutation w for which the invertible matrix m lies in
// BwB: the matrix of w has its ones in the rows w[0], w[1], ... of the
// columns 0, 1, ... It uses the operations of the proof of thm:pslq-bruhat.
func (f *Field) Cell(m Mat) []int {
	m = m.clone()
	w := make([]int, len(m))
	for j := range m {
		r := len(m) - 1
		for m[r][j] == 0 {
			r--
		}
		w[j] = r
		c := f.Inv(m[r][j])
		for i := range r {
			f.addRow(m, i, r, f.Neg(f.Mul[m[i][j]][c]))
		}
		for k := j + 1; k < len(m); k++ {
			f.addColumn(m, k, j, f.Neg(f.Mul[m[r][k]][c]))
		}
	}
	return w
}

// Inversions counts the pairs i < j with w[i] > w[j].
func Inversions(w []int) (l int) {
	for j := range w {
		for i := range j {
			if w[i] > w[j] {
				l++
			}
		}
	}
	return l
}
