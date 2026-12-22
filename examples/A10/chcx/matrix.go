package chcx

// Zero returns the zero matrix of the given size.
func Zero(rows, cols int) Matrix {
	m := make(Matrix, rows)
	for i := range m {
		m[i] = make([]int64, cols)
	}
	return m
}

// Identity returns the identity matrix of size n.
func Identity(n int) Matrix {
	m := Zero(n, n)
	for i := range m {
		m[i][i] = 1
	}
	return m
}

// Mul returns the product a b, where b has the given number of columns.
func Mul(a, b Matrix, cols int) Matrix {
	m := Zero(len(a), cols)
	for i, row := range a {
		for t, x := range row {
			if x == 0 {
				continue
			}
			for j := 0; j < cols; j++ {
				m[i][j] += x * b[t][j]
			}
		}
	}
	return m
}

// Scale returns c m.
func Scale(c int64, m Matrix) Matrix {
	r := make(Matrix, len(m))
	for i, row := range m {
		r[i] = make([]int64, len(row))
		for j, x := range row {
			r[i][j] = c * x
		}
	}
	return r
}

// IsZero reports whether all entries are 0.
func IsZero(m Matrix) bool {
	for _, row := range m {
		for _, x := range row {
			if x != 0 {
				return false
			}
		}
	}
	return true
}

// Equal reports whether two matrices of the same size agree.
func Equal(a, b Matrix) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if len(a[i]) != len(b[i]) {
			return false
		}
		for j := range a[i] {
			if a[i][j] != b[i][j] {
				return false
			}
		}
	}
	return true
}

// kron returns the matrix of f tensor g, where f has the size fr x fc and g
// has the size gr x gc. The basis element e_i tensor e_j has the number
// i*(size of the second factor) + j.
func kron(f Matrix, fr, fc int, g Matrix, gr, gc int) Matrix {
	m := Zero(fr*gr, fc*gc)
	for i := 0; i < fr; i++ {
		for k := 0; k < fc; k++ {
			if f[i][k] == 0 {
				continue
			}
			for j := 0; j < gr; j++ {
				for l := 0; l < gc; l++ {
					m[i*gr+j][k*gc+l] = f[i][k] * g[j][l]
				}
			}
		}
	}
	return m
}

// put adds c b to the block of m whose first row and first column are given.
func put(m Matrix, row, col int, c int64, b Matrix) {
	for i := range b {
		for j, x := range b[i] {
			m[row+i][col+j] += c * x
		}
	}
}

// sign returns (-1)^n.
func sign(n int) int64 {
	if n%2 == 0 {
		return 1
	}
	return -1
}
