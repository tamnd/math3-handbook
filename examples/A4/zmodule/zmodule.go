// Package zmodule works with finitely generated modules over Z given by a
// presentation, as in Chapter 8 of A4. A matrix A with n rows and m columns
// presents the module Z^n / A Z^m: it has n generators, and each column of A
// is a relation among them. The package brings A to a Hermite form by column
// operations, reduces a vector to a normal form modulo the image A Z^m, tests
// membership in the image, finds the order of the module and lists its
// elements when it is finite. The entries are int64, and the package panics
// when a sum or a product overflows. Chapter 9 of A4 imports the package.
package zmodule

import (
	"fmt"
	"math"
)

// Matrix is a matrix of integers, stored by rows. All rows have the same
// length.
type Matrix [][]int64

func add(a, b int64) int64 {
	s := a + b
	if (a > 0 && b > 0 && s < 0) || (a < 0 && b < 0 && s >= 0) {
		panic(fmt.Sprintf("zmodule: %d + %d overflows int64", a, b))
	}
	return s
}

func mul(a, b int64) int64 {
	if a == 0 || b == 0 {
		return 0
	}
	p := a * b
	if p/b != a || (a == -1 && b == math.MinInt64) || (b == -1 && a == math.MinInt64) {
		panic(fmt.Sprintf("zmodule: %d * %d overflows int64", a, b))
	}
	return p
}

// floorDiv returns the floor of a / b for b > 0.
func floorDiv(a, b int64) int64 {
	q := a / b
	if a%b < 0 {
		q--
	}
	return q
}

// Hermite is a column echelon form of a matrix A: the columns of H span the
// same subgroup A Z^m of Z^n as the columns of A, and they are independent.
// Column k of H is zero above row Pivot[k], positive in row Pivot[k], and
// the pivot rows increase with k.
type Hermite struct {
	Rows  int
	H     Matrix // Rows by len(Pivot)
	Pivot []int
}

// region hermite
// HermiteForm brings the columns of a to echelon form by the column
// operations of Z: swap two columns, subtract a multiple of one column from
// another, change the sign of a column. Each operation keeps the subgroup
// spanned by the columns. Row i is cleared to the right of the next pivot
// column by Euclid's algorithm on the columns.
func HermiteForm(a Matrix) Hermite {
	n := len(a)
	m := 0
	if n > 0 {
		m = len(a[0])
	}
	h := make(Matrix, n)
	for i := range a {
		h[i] = append([]int64(nil), a[i]...)
	}
	subCol := func(k, j int, q int64) { // column k -= q * column j
		for i := range h {
			h[i][k] = add(h[i][k], -mul(q, h[i][j]))
		}
	}
	swapCol := func(k, j int) {
		for i := range h {
			h[i][k], h[i][j] = h[i][j], h[i][k]
		}
	}
	var pivot []int
	k := 0
	for i := 0; i < n && k < m; i++ {
		for j := k + 1; j < m; j++ {
			for h[i][j] != 0 {
				subCol(k, j, h[i][k]/h[i][j])
				swapCol(k, j)
			}
		}
		if h[i][k] == 0 {
			continue // no pivot in row i
		}
		if h[i][k] < 0 {
			subCol(k, k, 2) // column k -= 2 * column k changes its sign
		}
		pivot = append(pivot, i)
		k++
	}
	for i := range h {
		h[i] = h[i][:k]
	}
	return Hermite{Rows: n, H: h, Pivot: pivot}
}

// endregion

// region reduce
// Reduce returns the normal form of b modulo the span of the columns of H.
// Row by row, a pivot row is brought into the range from 0 to the pivot
// minus 1 by subtracting a multiple of its column, and the other rows are
// left alone. Two vectors have the same normal form exactly when their
// difference lies in the span.
func (h Hermite) Reduce(b []int64) []int64 {
	if len(b) != h.Rows {
		panic("zmodule: the vector has the wrong length")
	}
	r := append([]int64(nil), b...)
	for k, i := range h.Pivot {
		q := floorDiv(r[i], h.H[i][k])
		for row := i; row < h.Rows; row++ {
			r[row] = add(r[row], -mul(q, h.H[row][k]))
		}
	}
	return r
}

// Contains reports whether b lies in the span of the columns of H.
func (h Hermite) Contains(b []int64) bool {
	for _, v := range h.Reduce(b) {
		if v != 0 {
			return false
		}
	}
	return true
}

// endregion

// region order
// Order returns the number of elements of Z^n / A Z^m. The module is finite
// exactly when every row of the Hermite form has a pivot, and then its order
// is the product of the pivots. For a square matrix A this product is
// |det A|.
func Order(a Matrix) (order int64, finite bool) {
	h := HermiteForm(a)
	if len(h.Pivot) < h.Rows {
		return 0, false
	}
	order = 1
	for k, i := range h.Pivot {
		order = mul(order, h.H[i][k])
	}
	return order, true
}

// endregion

// Elements lists the normal forms of the elements of Z^n / A Z^m, one for
// each element, in lexicographic order. Entry i of a normal form runs from
// 0 to the pivot of row i minus 1. It returns nil when the module is
// infinite.
func Elements(a Matrix) [][]int64 {
	h := HermiteForm(a)
	if len(h.Pivot) < h.Rows {
		return nil
	}
	out := [][]int64{make([]int64, h.Rows)}
	for k := h.Rows - 1; k >= 0; k-- {
		var next [][]int64
		for v := int64(0); v < h.H[k][k]; v++ {
			for _, e := range out {
				f := append([]int64(nil), e...)
				f[k] = v
				next = append(next, f)
			}
		}
		out = next
	}
	sortLex(out)
	return out
}

func sortLex(vs [][]int64) {
	less := func(a, b []int64) bool {
		for i := range a {
			if a[i] != b[i] {
				return a[i] < b[i]
			}
		}
		return false
	}
	for i := 1; i < len(vs); i++ {
		for j := i; j > 0 && less(vs[j], vs[j-1]); j-- {
			vs[j], vs[j-1] = vs[j-1], vs[j]
		}
	}
}

// Det returns the determinant of a square matrix by the fraction-free
// elimination of Bareiss, in which every division is exact.
func Det(a Matrix) int64 {
	n := len(a)
	m := make(Matrix, n)
	for i := range a {
		if len(a[i]) != n {
			panic("zmodule: Det needs a square matrix")
		}
		m[i] = append([]int64(nil), a[i]...)
	}
	sign, prev := int64(1), int64(1)
	for k := 0; k < n-1; k++ {
		if m[k][k] == 0 {
			p := k + 1
			for p < n && m[p][k] == 0 {
				p++
			}
			if p == n {
				return 0
			}
			m[k], m[p] = m[p], m[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				m[i][j] = add(mul(m[i][j], m[k][k]), -mul(m[i][k], m[k][j])) / prev
			}
		}
		prev = m[k][k]
	}
	if n == 0 {
		return 1
	}
	return sign * m[n-1][n-1]
}
