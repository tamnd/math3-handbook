// Package smith computes the Smith normal form of a matrix over a Euclidean
// domain, as in Chapter 9 of A4, with the invertible matrices P and Q such
// that P A Q = D. The domains Z (with math/big integers) and Q[x] (with
// rational coefficients) are given; Chapter 10 of A4 uses the second for the
// matrices x I - A. For a matrix of integers the package also reads the
// structure of Z^n / A Z^k: its free rank, its invariant factors and its
// elementary divisors. The tests compare the order with the package zmodule
// of Chapter 8.
package smith

// Result is a Smith normal form D = P A Q. D has the diagonal entries
// d_1, ..., d_r, each in normal form, with d_1 | d_2 | ... | d_r and r the
// rank; all its other entries are zero.
type Result[T any] struct {
	D, P, Q [][]T
	Rank    int
}

// Diagonal returns d_1, ..., d_r.
func (s Result[T]) Diagonal() []T {
	d := make([]T, s.Rank)
	for i := range d {
		d[i] = s.D[i][i]
	}
	return d
}

func identity[T any](R Domain[T], n int) [][]T {
	m := make([][]T, n)
	for i := range m {
		m[i] = make([]T, n)
		for j := range m[i] {
			if i == j {
				m[i][j] = R.One()
			} else {
				m[i][j] = R.Zero()
			}
		}
	}
	return m
}

func clone[T any](a [][]T) [][]T {
	m := make([][]T, len(a))
	for i := range a {
		m[i] = append([]T(nil), a[i]...)
	}
	return m
}

// row i -= c row t, in D and in P
func rowSub[T any](R Domain[T], m [][]T, i, t int, c T) {
	for j := range m[i] {
		m[i][j] = R.Sub(m[i][j], R.Mul(c, m[t][j]))
	}
}

// column j -= c column t, in D and in Q
func colSub[T any](R Domain[T], m [][]T, j, t int, c T) {
	for i := range m {
		m[i][j] = R.Sub(m[i][j], R.Mul(c, m[i][t]))
	}
}

func colSwap[T any](m [][]T, j, t int) {
	for i := range m {
		m[i][j], m[i][t] = m[i][t], m[i][j]
	}
}

// region smith
// Smith returns the Smith normal form of a, with D = P a Q.
func Smith[T any](R Domain[T], a [][]T) Result[T] {
	n := len(a)
	k := 0
	if n > 0 {
		k = len(a[0])
	}
	d, p, q := clone(a), identity(R, n), identity(R, k)
	t := 0
	for ; t < n && t < k; t++ {
		// Move a nonzero entry of least size to the corner (t, t).
		bi, bj := -1, -1
		for i := t; i < n; i++ {
			for j := t; j < k; j++ {
				if !R.IsZero(d[i][j]) && (bi < 0 || R.Less(d[i][j], d[bi][bj])) {
					bi, bj = i, j
				}
			}
		}
		if bi < 0 {
			break // the rest of the matrix is zero
		}
		d[t], d[bi] = d[bi], d[t]
		p[t], p[bi] = p[bi], p[t]
		colSwap(d, t, bj)
		colSwap(q, t, bj)
		for {
			// Clear column t and row t by division. A nonzero
			// remainder is smaller than the corner and replaces it.
			moved := false
			for i := t + 1; i < n && !moved; i++ {
				if R.IsZero(d[i][t]) {
					continue
				}
				c, r := R.DivMod(d[i][t], d[t][t])
				rowSub(R, d, i, t, c)
				rowSub(R, p, i, t, c)
				if !R.IsZero(r) {
					d[t], d[i] = d[i], d[t]
					p[t], p[i] = p[i], p[t]
					moved = true
				}
			}
			for j := t + 1; j < k && !moved; j++ {
				if R.IsZero(d[t][j]) {
					continue
				}
				c, r := R.DivMod(d[t][j], d[t][t])
				colSub(R, d, j, t, c)
				colSub(R, q, j, t, c)
				if !R.IsZero(r) {
					colSwap(d, t, j)
					colSwap(q, t, j)
					moved = true
				}
			}
			if moved {
				continue
			}
			// Row t and column t are clear. If the corner does not
			// divide some entry, add that row to row t and go on.
			bad := -1
			for i := t + 1; i < n && bad < 0; i++ {
				for j := t + 1; j < k; j++ {
					if _, r := R.DivMod(d[i][j], d[t][t]); !R.IsZero(r) {
						bad = i
						break
					}
				}
			}
			if bad < 0 {
				break
			}
			for j := range d[t] {
				d[t][j] = R.Add(d[t][j], d[bad][j])
			}
			for j := range p[t] {
				p[t][j] = R.Add(p[t][j], p[bad][j])
			}
		}
		u := R.Normal(d[t][t])
		for j := range d[t] {
			d[t][j] = R.Mul(u, d[t][j])
		}
		for j := range p[t] {
			p[t][j] = R.Mul(u, p[t][j])
		}
	}
	return Result[T]{D: d, P: p, Q: q, Rank: t}
}

// endregion

// MatMul returns the product a b.
func MatMul[T any](R Domain[T], a, b [][]T) [][]T {
	m := make([][]T, len(a))
	for i := range a {
		m[i] = make([]T, len(b[0]))
		for j := range m[i] {
			s := R.Zero()
			for l := range b {
				s = R.Add(s, R.Mul(a[i][l], b[l][j]))
			}
			m[i][j] = s
		}
	}
	return m
}

// Det is the determinant of a small square matrix, by expansion along the
// first row. It takes n! steps, so it serves the tests only.
func Det[T any](R Domain[T], a [][]T) T {
	n := len(a)
	if n == 0 {
		return R.One()
	}
	s := R.Zero()
	for j := 0; j < n; j++ {
		if R.IsZero(a[0][j]) {
			continue
		}
		minor := make([][]T, n-1)
		for i := 1; i < n; i++ {
			minor[i-1] = append(append([]T(nil), a[i][:j]...), a[i][j+1:]...)
		}
		term := R.Mul(a[0][j], Det(R, minor))
		if j%2 == 0 {
			s = R.Add(s, term)
		} else {
			s = R.Sub(s, term)
		}
	}
	return s
}
