package strassen

// A2, Chapter 11: Tensor products. This file has Strassen's product of
// Section 11.7: seven products of half size in place of eight.

// Matrix is a dense square matrix of float64, stored by rows.
type Matrix [][]float64

// Zero returns the n by n zero matrix.
func Zero(n int) Matrix {
	c := make(Matrix, n)
	for i := range c {
		c[i] = make([]float64, n)
	}
	return c
}

// Plain returns ab by the loop with i, k, j: n^3 multiplications.
func Plain(a, b Matrix) Matrix {
	n := len(a)
	c := Zero(n)
	for i := 0; i < n; i++ {
		ci := c[i]
		for k := 0; k < n; k++ {
			aik, bk := a[i][k], b[k]
			for j := 0; j < n; j++ {
				ci[j] += aik * bk[j]
			}
		}
	}
	return c
}

func add(a, b Matrix) Matrix {
	c := Zero(len(a))
	for i := range a {
		for j := range a[i] {
			c[i][j] = a[i][j] + b[i][j]
		}
	}
	return c
}

func sub(a, b Matrix) Matrix {
	c := Zero(len(a))
	for i := range a {
		for j := range a[i] {
			c[i][j] = a[i][j] - b[i][j]
		}
	}
	return c
}

// block returns the h by h block of a that starts at row r and column s.
func block(a Matrix, r, s, h int) Matrix {
	c := Zero(h)
	for i := 0; i < h; i++ {
		copy(c[i], a[r+i][s:s+h])
	}
	return c
}

// pad returns a with one zero row and one zero column added.
func pad(a Matrix) Matrix {
	n := len(a)
	c := Zero(n + 1)
	for i := range a {
		copy(c[i], a[i])
	}
	return c
}

// Strassen returns ab for n by n matrices a and b. Below the size
// cutoff it uses Plain. An odd size gets one zero row and column.
func Strassen(a, b Matrix, cutoff int) Matrix {
	n := len(a)
	if n <= cutoff || n < 2 {
		return Plain(a, b)
	}
	if n%2 == 1 {
		c := Strassen(pad(a), pad(b), cutoff)
		out := Zero(n)
		for i := 0; i < n; i++ {
			copy(out[i], c[i][:n])
		}
		return out
	}
	h := n / 2
	a11, a12, a21, a22 := block(a, 0, 0, h), block(a, 0, h, h), block(a, h, 0, h), block(a, h, h, h)
	b11, b12, b21, b22 := block(b, 0, 0, h), block(b, 0, h, h), block(b, h, 0, h), block(b, h, h, h)
	// region seven
	m1 := Strassen(add(a11, a22), add(b11, b22), cutoff)
	m2 := Strassen(add(a21, a22), b11, cutoff)
	m3 := Strassen(a11, sub(b12, b22), cutoff)
	m4 := Strassen(a22, sub(b21, b11), cutoff)
	m5 := Strassen(add(a11, a12), b22, cutoff)
	m6 := Strassen(sub(a21, a11), add(b11, b12), cutoff)
	m7 := Strassen(sub(a12, a22), add(b21, b22), cutoff)
	c11 := add(sub(add(m1, m4), m5), m7)
	c12 := add(m3, m5)
	c21 := add(m2, m4)
	c22 := add(add(sub(m1, m2), m3), m6)
	// endregion
	c := Zero(n)
	for i := 0; i < h; i++ {
		copy(c[i][:h], c11[i])
		copy(c[i][h:], c12[i])
		copy(c[h+i][:h], c21[i])
		copy(c[h+i][h:], c22[i])
	}
	return c
}
