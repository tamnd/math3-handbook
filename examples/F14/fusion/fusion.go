// Package fusion works with the tensor products of the representations of a
// finite group. It reads all numbers from a character table with integer
// entries. It also finds the integrals of a finite-dimensional Hopf algebra.
// This is the program of F14, Chapter 9.
package fusion

import "github.com/tamnd/math3-handbook/examples/F14/hopf"

// Table is a character table with integer entries. The first class is the
// class of the unit, and Chi[i][c] is the value of χ_i on the class c.
type Table struct {
	Size   []int // the number of elements of each class
	Square []int // the class of the squares of the elements of each class
	Chi    [][]int
}

// S3 has the classes 1, (12), (123) and the characters 1, sign, V.
var S3 = Table{
	Size:   []int{1, 3, 2},
	Square: []int{0, 0, 2},
	Chi:    [][]int{{1, 1, 1}, {1, -1, 1}, {2, 0, -1}},
}

var orderEight = [][]int{
	{1, 1, 1, 1, 1}, {1, 1, 1, -1, -1}, {1, 1, -1, 1, -1}, {1, 1, -1, -1, 1}, {2, -2, 0, 0, 0},
}

// D4 has the classes 1, r², r, s, rs, and Q8 has the classes 1, -1, i, j, k.
// The two tables differ only in the squares.
var (
	D4 = Table{[]int{1, 1, 2, 2, 2}, []int{0, 0, 1, 0, 0}, orderEight}
	Q8 = Table{[]int{1, 1, 2, 2, 2}, []int{0, 0, 1, 1, 1}, orderEight}
)

// Order returns the order of the group.
func (t Table) Order() int {
	n := 0
	for _, s := range t.Size {
		n += s
	}
	return n
}

// region fusion

// Multiplicities returns the multiplicity of each irreducible
// representation in a representation with the character chi.
func (t Table) Multiplicities(chi []int) []int {
	m := make([]int, len(t.Chi))
	for k, irreducible := range t.Chi {
		sum := 0
		for c, size := range t.Size {
			sum += size * chi[c] * irreducible[c]
		}
		m[k] = sum / t.Order()
	}
	return m
}

// endregion

// Power returns the multiplicities in the n-th tensor power of V_k.
func (t Table) Power(k, n int) []int {
	chi := make([]int, len(t.Size))
	for c := range chi {
		chi[c] = 1
		for range n {
			chi[c] *= t.Chi[k][c]
		}
	}
	return t.Multiplicities(chi)
}

// Fusion returns the numbers N(i, j, k) for all k: the multiplicities of the
// irreducible representations in V_i ⊗ V_j.
func (t Table) Fusion(i, j int) []int {
	chi := make([]int, len(t.Size))
	for c := range chi {
		chi[c] = t.Chi[i][c] * t.Chi[j][c]
	}
	return t.Multiplicities(chi)
}

// Indicator returns 1/|G| times the sum of χ_k(g²) over all g in G.
func (t Table) Indicator(k int) int {
	sum := 0
	for c, size := range t.Size {
		sum += size * t.Chi[k][t.Square[c]]
	}
	return sum / t.Order()
}

// LeftIntegrals returns a basis of the space of all t with xt = ε(x)t.
func LeftIntegrals(h *hopf.Hopf) []hopf.Vector {
	var rows []hopf.Vector // one equation for each x = e_i and each coordinate k
	for i := range h.N {
		for k := range h.N {
			row := make(hopf.Vector, h.N)
			for j := range h.N {
				row[j] = h.Mul[i][j][k]
			}
			row[k] = (row[k] + h.P - h.Counit[i]) % h.P
			rows = append(rows, row)
		}
	}
	return kernel(rows, h.P)
}

// Counit returns ε(x).
func Counit(h *hopf.Hopf, x hopf.Vector) int {
	s := 0
	for i, a := range x {
		s = (s + a*h.Counit[i]) % h.P
	}
	return s
}

// kernel returns a basis of the solutions of the homogeneous linear equations
// with the given rows, modulo the prime p.
func kernel(rows []hopf.Vector, p int) []hopf.Vector {
	n := len(rows[0])
	pivotRow := make([]int, n) // the row with the pivot in this column, or -1
	r := 0
	for c := range n {
		pivotRow[c] = -1
		i := r
		for i < len(rows) && rows[i][c] == 0 {
			i++
		}
		if i == len(rows) {
			continue
		}
		rows[r], rows[i] = rows[i], rows[r]
		inverse := 1
		for inverse*rows[r][c]%p != 1 {
			inverse++
		}
		for k := range n {
			rows[r][k] = rows[r][k] * inverse % p
		}
		for i := range rows {
			if f := rows[i][c]; i != r && f != 0 {
				for k := range n {
					rows[i][k] = (rows[i][k] + (p-f)*rows[r][k]) % p
				}
			}
		}
		pivotRow[c] = r
		r++
	}
	var basis []hopf.Vector
	for free := range n {
		if pivotRow[free] >= 0 {
			continue
		}
		x := make(hopf.Vector, n)
		x[free] = 1
		for c, i := range pivotRow {
			if i >= 0 {
				x[c] = (p - rows[i][free]) % p
			}
		}
		basis = append(basis, x)
	}
	return basis
}
