package swclasses

import "github.com/tamnd/math3-handbook/examples/G11/schubert"

// A Hom is a homogeneous polynomial of degree d in w1 (degree 1) and w2
// (degree 2) with coefficients in Z/2. Entry j is the coefficient of the
// monomial w1^(d-2j) w2^j, for j = 0, ..., d/2.
type Hom []bool

// region grassmann

// DualClasses returns the classes v_0, ..., v_m of the inverse of
// 1 + w1 + w2, by v_j = w1 v_(j-1) + w2 v_(j-2).
func DualClasses(m int) []Hom {
	v := []Hom{{true}}
	for j := 1; j <= m; j++ {
		h := make(Hom, j/2+1)
		copy(h, v[j-1]) // w1 v_(j-1) keeps the power of w2
		if j >= 2 {
			for k, x := range v[j-2] { // w2 v_(j-2) raises it by one
				if x {
					h[k+1] = !h[k+1]
				}
			}
		}
		v = append(v, h)
	}
	return v
}

// QuotientDims returns, for d = 0, ..., 2N, the dimension over Z/2 of the
// degree d part of Z/2[w1, w2] / (v_(N-1), v_N).
func QuotientDims(N int) []int {
	v := DualClasses(N)
	dims := make([]int, 2*N+1)
	for d := range dims {
		var rows []Hom
		for _, r := range []int{N - 1, N} {
			for j := 0; 2*j <= d-r; j++ { // the monomial w1^(d-r-2j) w2^j
				h := make(Hom, d/2+1)
				for k, x := range v[r] {
					if x {
						h[k+j] = true
					}
				}
				rows = append(rows, h)
			}
		}
		dims[d] = d/2 + 1 - rank(rows)
	}
	return dims
}

// CellDims returns, for d = 0, ..., 2N, the number of cells of dimension d
// of Gr_2(R^N), from the Schubert symbols of Chapter 1.
func CellDims(N int) []int {
	dims := make([]int, 2*N+1)
	copy(dims, schubert.CellCounts(2, N))
	return dims
}

// endregion

// rank returns the rank over Z/2 of the rows, by Gaussian elimination.
func rank(rows []Hom) int {
	r := 0
	for col := 0; len(rows) > 0 && col < len(rows[0]); col++ {
		p := -1
		for i := r; i < len(rows); i++ {
			if rows[i][col] {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		rows[r], rows[p] = rows[p], rows[r]
		for i := range rows {
			if i != r && rows[i][col] {
				for k := range rows[i] {
					rows[i][k] = rows[i][k] != rows[r][k]
				}
			}
		}
		r++
	}
	return r
}
