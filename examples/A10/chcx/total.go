package chcx

import "sort"

// Double is a bounded double complex of free groups with commuting squares.
// The keys are the pairs (p, q). A pair that is not in Dims has the term 0,
// and a missing matrix is a zero matrix.
type Double struct {
	Dims map[[2]int]int
	I    map[[2]int]Matrix // from (p, q) to (p+1, q)
	II   map[[2]int]Matrix // from (p, q) to (p, q+1)
}

// DI returns the matrix of the horizontal differential from (p, q).
func (c Double) DI(p, q int) Matrix {
	if m, ok := c.I[[2]int{p, q}]; ok {
		return m
	}
	return Zero(c.Dims[[2]int{p + 1, q}], c.Dims[[2]int{p, q}])
}

// DII returns the matrix of the vertical differential from (p, q).
func (c Double) DII(p, q int) Matrix {
	if m, ok := c.II[[2]int{p, q}]; ok {
		return m
	}
	return Zero(c.Dims[[2]int{p, q + 1}], c.Dims[[2]int{p, q}])
}

// block is the place of the term (p, q) in the term p+q of the total complex.
type block struct{ p, q, offset int }

// Total returns the total complex with the differential d_I + (-1)^p d_II.
func Total(c Double) Complex {
	var keys [][2]int
	for k := range c.Dims {
		keys = append(keys, k)
	}
	if len(keys) == 0 {
		return Complex{Dims: []int{0}}
	}
	sort.Slice(keys, func(i, j int) bool { return keys[i][0] < keys[j][0] })
	low, high := keys[0][0]+keys[0][1], keys[0][0]+keys[0][1]
	for _, k := range keys {
		low, high = min(low, k[0]+k[1]), max(high, k[0]+k[1])
	}
	at := make(map[int][]block)
	offset := make(map[[2]int]int)
	t := Complex{Low: low, Dims: make([]int, high-low+1)}
	for _, k := range keys {
		n := k[0] + k[1]
		offset[k] = t.Dims[n-low]
		at[n] = append(at[n], block{k[0], k[1], offset[k]})
		t.Dims[n-low] += c.Dims[k]
	}
	for n := low; n < high; n++ {
		d := Zero(t.Dim(n+1), t.Dim(n))
		// region total
		for _, s := range at[n] { // the blocks (p, q) with p + q = n
			if t, ok := offset[[2]int{s.p + 1, s.q}]; ok {
				put(d, t, s.offset, 1, c.DI(s.p, s.q))
			}
			if t, ok := offset[[2]int{s.p, s.q + 1}]; ok {
				put(d, t, s.offset, sign(s.p), c.DII(s.p, s.q))
			}
		}
		// endregion
		t.Diff = append(t.Diff, d)
	}
	return t
}

// Tensor returns the tensor product over Z, with the differential
// d(a x b) = da x b + (-1)^i a x db for a in degree i.
func Tensor(a, b Complex) Complex { return Total(TensorDouble(a, b)) }

// TensorDouble returns the double complex with the terms A^p tensor B^q.
func TensorDouble(a, b Complex) Double {
	c := Double{map[[2]int]int{}, map[[2]int]Matrix{}, map[[2]int]Matrix{}}
	for p := a.Low; p <= a.High(); p++ {
		for q := b.Low; q <= b.High(); q++ {
			k, m, n := [2]int{p, q}, a.Dim(p), b.Dim(q)
			c.Dims[k] = m * n
			if p < a.High() {
				c.I[k] = kron(a.D(p), a.Dim(p+1), m, Identity(n), n, n)
			}
			if q < b.High() {
				c.II[k] = kron(Identity(m), m, m, b.D(q), b.Dim(q+1), n)
			}
		}
	}
	return c
}

// Hom returns the Hom complex. The term of degree n is the sum of the groups
// Hom(A^i, B^{i+n}), in the order of i, and the matrix unit with the entry 1
// in row r and column s has the number r*dim(A^i) + s in its group. The
// differential is d(f) = d_B f - (-1)^n f d_A.
func Hom(a, b Complex) Complex {
	low, high := b.Low-a.High(), b.High()-a.Low
	h := Complex{Low: low, Dims: make([]int, high-low+1)}
	offset := make(map[[2]int]int) // of the pair (n, i)
	for n := low; n <= high; n++ {
		for i := a.Low; i <= a.High(); i++ {
			offset[[2]int{n, i}] = h.Dims[n-low]
			h.Dims[n-low] += a.Dim(i) * b.Dim(i+n)
		}
	}
	for n := low; n < high; n++ {
		d := Zero(h.Dim(n+1), h.Dim(n))
		for i := a.Low; i <= a.High(); i++ {
			ai, bi := a.Dim(i), b.Dim(i+n)
			// f in Hom(A^i, B^{i+n}) goes to d_B f in Hom(A^i, B^{i+n+1}).
			put(d, offset[[2]int{n + 1, i}], offset[[2]int{n, i}], 1,
				kron(b.D(i+n), b.Dim(i+n+1), bi, Identity(ai), ai, ai))
			if i == a.Low {
				continue
			}
			// And it goes to f d_A in Hom(A^{i-1}, B^{i+n}).
			at := transpose(a.D(i-1), ai, a.Dim(i-1))
			put(d, offset[[2]int{n + 1, i - 1}], offset[[2]int{n, i}], -sign(n),
				kron(Identity(bi), bi, bi, at, a.Dim(i-1), ai))
		}
		h.Diff = append(h.Diff, d)
	}
	return h
}

// transpose returns the transpose of a matrix of the size rows x cols.
func transpose(m Matrix, rows, cols int) Matrix {
	t := Zero(cols, rows)
	for i := 0; i < rows; i++ {
		for j := 0; j < cols; j++ {
			t[j][i] = m[i][j]
		}
	}
	return t
}
