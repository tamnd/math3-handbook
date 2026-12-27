// Package tannaka finds a finite group again from matrices of its
// representations over the field with p elements. The natural families are the
// solutions of linear equations, and the monoidal ones are the elements of the
// group. This is the program of F14, Chapter 10.
package tannaka

import (
	"iter"
	"slices"
)

// Vector is a vector over the field with p elements.
type Vector = []int

// Matrix is a matrix over the field with p elements, given by its rows.
type Matrix [][]int

// Rep is a representation: one matrix for each element of the group.
type Rep []Matrix

// Group is a finite group with the elements from 0 to n - 1, where 0 is the unit.
// Each element is a word in the generators.
type Group struct {
	P     int     // the prime p of the field
	Mul   [][]int // the multiplication table
	words [][]int
}

// New returns the group that some matrices modulo p generate.
func New(p int, generators ...Matrix) *Group {
	g := &Group{P: p, words: [][]int{nil}}
	elements := []Matrix{identity(len(generators[0]))}
	find := func(m Matrix) int {
		return slices.IndexFunc(elements, func(x Matrix) bool { return equal(x, m) })
	}
	for i := 0; i < len(elements); i++ {
		for s, m := range generators {
			if y := product(elements[i], m, p); find(y) < 0 {
				elements = append(elements, y)
				g.words = append(g.words, append(slices.Clone(g.words[i]), s))
			}
		}
	}
	for _, x := range elements {
		row := make([]int, len(elements))
		for j, y := range elements {
			row[j] = find(product(x, y, p))
		}
		g.Mul = append(g.Mul, row)
	}
	return g
}

// Rep returns the representation with these matrices for the generators.
func (g *Group) Rep(generators ...Matrix) Rep {
	var v Rep
	for _, w := range g.words {
		m := identity(len(generators[0]))
		for _, s := range w {
			m = product(m, generators[s], g.P)
		}
		v = append(v, m)
	}
	return v
}

// Regular returns the regular representation: x sends the basis vector y to xy.
func (g *Group) Regular() Rep {
	var v Rep
	for _, row := range g.Mul {
		m := zero(len(row), len(row))
		for y, xy := range row {
			m[xy][y] = 1
		}
		v = append(v, m)
	}
	return v
}

// Tensor returns V ⊗ W, on which x acts as x ⊗ x.
func (g *Group) Tensor(v, w Rep) Rep {
	var t Rep
	for x := range v {
		t = append(t, tensor(v[x], w[x], g.P))
	}
	return t
}

// Act returns the matrix of the element a of the group algebra on V.
func (g *Group) Act(a Vector, v Rep) Matrix {
	m := zero(len(v[0]), len(v[0]))
	for x, c := range a {
		for i, row := range v[x] {
			for j, entry := range row {
				m[i][j] = (m[i][j] + c*entry) % g.P
			}
		}
	}
	return m
}

// Hom returns a basis of the maps of representations V → W.
func (g *Group) Hom(v, w Rep) []Matrix {
	m, n := len(w[0]), len(v[0])
	var rows []Vector // f x = x f, one equation for each x and each entry (i, j)
	for x := range v {
		for i := range m {
			for j := range n {
				row := make(Vector, m*n)
				for k := range n {
					row[i*n+k] += v[x][k][j]
				}
				for k := range m {
					row[k*n+j] += g.P - w[x][i][k]
				}
				rows = append(rows, reduce(row, g.P))
			}
		}
	}
	var basis []Matrix
	for _, f := range kernel(rows, m*n, g.P) {
		basis = append(basis, slices.Collect(slices.Chunk(f, n)))
	}
	return basis
}

// Natural returns a basis of the families (θ_V) with θ_W f = f θ_V for all
// maps f between the given representations. A family is written as the list of
// all entries of its matrices.
func (g *Group) Natural(reps ...Rep) []Vector {
	start, size := []int{}, 0 // the place of the entries of each θ_V
	for _, v := range reps {
		start = append(start, size)
		size += len(v[0]) * len(v[0])
	}
	var rows []Vector
	for a, v := range reps {
		for b, w := range reps {
			m, n := len(w[0]), len(v[0])
			for _, f := range g.Hom(v, w) {
				for i := range m {
					for j := range n {
						row := make(Vector, size)
						for k := range m {
							row[start[b]+i*m+k] += f[k][j]
						}
						for k := range n {
							row[start[a]+k*n+j] += g.P - f[i][k]
						}
						rows = append(rows, reduce(row, g.P))
					}
				}
			}
		}
	}
	return kernel(rows, size, g.P)
}

// Monoidal returns the elements a of K[G] with Δ(a) = a ⊗ a and ε(a) = 1.
func (g *Group) Monoidal() []Vector {
	var found []Vector
	// region monoidal
	for a := range vectors(len(g.Mul), g.P) { // a[x] is the coefficient of x
		sum, ok := 0, true
		for x := range a {
			sum += a[x]
			for y := range a { // a ⊗ a = Δ(a) at x ⊗ y
				ok = ok && (x == y && a[x]*a[x]%g.P == a[x] || x != y && a[x]*a[y] == 0)
			}
		}
		if ok && sum%g.P == 1 {
			found = append(found, slices.Clone(a))
		}
	}
	// endregion
	return found
}

// Homs returns all homomorphisms from h to g, as lists of the images.
func Homs(h, g *Group) [][]int {
	var found [][]int
	for f := range vectors(len(h.Mul), len(g.Mul)) {
		ok := true
		for x, row := range h.Mul {
			for y, xy := range row {
				ok = ok && f[xy] == g.Mul[f[x]][f[y]]
			}
		}
		if ok {
			found = append(found, slices.Clone(f))
		}
	}
	return found
}

// vectors runs through all vectors of length n with entries from 0 to p - 1. It
// uses the same slice each time.
func vectors(n, p int) iter.Seq[Vector] {
	return func(yield func(Vector) bool) {
		a := make(Vector, n)
		for {
			if !yield(a) {
				return
			}
			i := 0
			for i < n && a[i] == p-1 {
				a[i] = 0
				i++
			}
			if i == n {
				return
			}
			a[i]++
		}
	}
}

func zero(m, n int) Matrix {
	z := make(Matrix, m)
	for i := range z {
		z[i] = make([]int, n)
	}
	return z
}

func identity(n int) Matrix {
	m := zero(n, n)
	for i := range m {
		m[i][i] = 1
	}
	return m
}

func equal(a, b Matrix) bool {
	return slices.EqualFunc(a, b, func(x, y []int) bool { return slices.Equal(x, y) })
}

func product(a, b Matrix, p int) Matrix {
	c := zero(len(a), len(b[0]))
	for i, row := range a {
		for k, x := range row {
			for j, y := range b[k] {
				c[i][j] = (c[i][j] + x*y) % p
			}
		}
	}
	return c
}

func tensor(a, b Matrix, p int) Matrix {
	m, n := len(b), len(b[0])
	c := zero(len(a)*m, len(a[0])*n)
	for i := range c {
		for j := range c[i] {
			c[i][j] = a[i/m][j/n] * b[i%m][j%n] % p
		}
	}
	return c
}

func reduce(row Vector, p int) Vector {
	for i := range row {
		row[i] %= p
	}
	return row
}

// kernel returns a basis of the vectors of length n that solve the homogeneous
// linear equations with the given rows modulo p.
func kernel(rows []Vector, n, p int) []Vector {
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
	var basis []Vector
	for free := range n {
		if pivotRow[free] >= 0 {
			continue
		}
		x := make(Vector, n)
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
