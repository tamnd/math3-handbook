// Package cubic finds the lines of a cubic surface over a small finite field
// and counts in the configuration of the 27 lines. It goes with Chapter 11 of
// volume G7, Algebraic Varieties.
package cubic

import "math/rand/v2"

// A Field is a finite field with Q elements 0, ..., Q-1, given by its tables.
type Field struct {
	Q        int
	Add, Mul [][]int
}

// Prime returns the field of the residues modulo a prime p.
func Prime(p int) Field {
	return table(p, func(a, b int) int { return (a + b) % p }, func(a, b int) int { return a * b % p })
}

// Four returns the field with 4 elements. The element 2 is a root u of
// u*u = u + 1, and 3 is u + 1.
func Four() Field {
	add := func(a, b int) int { return a ^ b }
	mul := func(a, b int) int {
		c := (a & 1) * b
		if a&2 != 0 {
			c ^= b << 1
		}
		if c&4 != 0 {
			c ^= 7
		}
		return c
	}
	return table(4, add, mul)
}

func table(q int, add, mul func(a, b int) int) Field {
	f := Field{Q: q}
	for a := range q {
		s, m := make([]int, q), make([]int, q)
		for b := range q {
			s[b], m[b] = add(a, b), mul(a, b)
		}
		f.Add, f.Mul = append(f.Add, s), append(f.Mul, m)
	}
	return f
}

// Neg returns -a.
func (f Field) Neg(a int) int {
	for b := range f.Q {
		if f.Add[a][b] == 0 {
			return b
		}
	}
	panic("cubic: no negative element")
}

// A Vec is a vector of four coordinates. If it is not 0, it is a point of space.
type Vec [4]int

// A Term is C times the product of the coordinates I, J and K.
type Term struct{ C, I, J, K int }

// A Cubic is a form of degree 3 in four variables.
type Cubic []Term

// At returns the value of F at the vector v.
func (F Cubic) At(f Field, v Vec) int {
	s := 0
	for _, t := range F {
		s = f.Add[s][f.Mul[f.Mul[t.C][v[t.I]]][f.Mul[v[t.J]][v[t.K]]]]
	}
	return s
}

// Fermat returns the sum of the four cubes.
func Fermat() Cubic { return Cubic{{1, 0, 0, 0}, {1, 1, 1, 1}, {1, 2, 2, 2}, {1, 3, 3, 3}} }

// Cayley returns the sum of the four products of three different variables.
func Cayley() Cubic { return Cubic{{1, 0, 1, 2}, {1, 0, 1, 3}, {1, 0, 2, 3}, {1, 1, 2, 3}} }

// Clebsch returns the sum of the four cubes minus the cube of the sum.
func Clebsch(f Field) Cubic {
	F := Fermat()
	for n := range 64 {
		F = append(F, Term{f.Neg(1), n / 16, n / 4 % 4, n % 4})
	}
	return F
}

// A Line is a line of space, given by the reduced echelon form of a basis.
type Line struct{ U, V Vec }

// region lines

// Contains tells whether F is 0 on L. It looks at the points sU + V and U.
// These are at least four points if the field has three or more elements.
func (F Cubic) Contains(f Field, L Line) bool {
	if F.At(f, L.U) != 0 {
		return false
	}
	for s := range f.Q {
		v := L.V
		for i := range v {
			v[i] = f.Add[f.Mul[s][L.U[i]]][v[i]]
		}
		if F.At(f, v) != 0 {
			return false
		}
	}
	return true
}

// endregion

// Lines returns all lines over f that lie on the surface F = 0.
func Lines(f Field, F Cubic) []Line {
	var on []Line
	for _, L := range AllLines(f) {
		if F.Contains(f, L) {
			on = append(on, L)
		}
	}
	return on
}

// AllLines returns all lines of space over f, cell by cell: the pivots of the
// echelon form are in the columns i < j.
func AllLines(f Field) []Line {
	var all []Line
	for i := range 4 {
		for j := i + 1; j < 4; j++ {
			var free [][2]int // the places (row, column) without a condition
			for c := i + 1; c < 4; c++ {
				if c != j {
					free = append(free, [2]int{0, c})
				}
				if c > j {
					free = append(free, [2]int{1, c})
				}
			}
			n := 1
			for range free {
				n *= f.Q
			}
			for m := range n {
				var b [2]Vec
				b[0][i], b[1][j] = 1, 1
				for _, at := range free {
					b[at[0]][at[1]] = m % f.Q
					m /= f.Q
				}
				all = append(all, Line{b[0], b[1]})
			}
		}
	}
	return all
}

// Points returns the points of the surface F = 0 over f. The first coordinate
// of a point that is not 0 is 1.
func Points(f Field, F Cubic) []Vec {
	var on []Vec
	n := f.Q * f.Q * f.Q * f.Q
	for m := 1; m < n; m++ {
		v := Vec{m / (f.Q * f.Q * f.Q), m / (f.Q * f.Q) % f.Q, m / f.Q % f.Q, m % f.Q}
		first := 0
		for v[first] == 0 {
			first++
		}
		if v[first] == 1 && F.At(f, v) == 0 {
			on = append(on, v)
		}
	}
	return on
}

// On tells whether the point v is on the line L.
func (L Line) On(f Field, v Vec) bool {
	i, j := 0, 0
	for L.U[i] == 0 {
		i++
	}
	for L.V[j] == 0 {
		j++
	}
	for c := range 4 {
		if v[c] != f.Add[f.Mul[v[i]][L.U[c]]][f.Mul[v[j]][L.V[c]]] {
			return false
		}
	}
	return true
}

// Eckardt returns the number of the points over f that are on three of the lines.
func Eckardt(f Field, F Cubic) int {
	lines, n := Lines(f, F), 0
	for _, v := range Points(f, F) {
		on := 0
		for _, L := range lines {
			if L.On(f, v) {
				on++
			}
		}
		if on == 3 {
			n++
		}
	}
	return n
}

// Smooth tells whether the form F over the prime field f has no singular point
// over the algebraic closure. The characteristic must not be 3. The products of
// the four derivatives with the 20 monomials of degree 3 must span the space of
// the forms of degree 5, which has dimension 56.
func Smooth(f Field, F Cubic) bool {
	type mono [4]int
	index := map[mono]int{}
	var cubics []mono
	for a := range 6 {
		for b := range 6 - a {
			for c := range 6 - a - b {
				index[mono{a, b, c, 5 - a - b - c}] = len(index)
				if a+b+c <= 3 {
					cubics = append(cubics, mono{a, b, c, 3 - a - b - c})
				}
			}
		}
	}
	var rows [][]int
	for d := range 4 {
		for _, m := range cubics {
			row := make([]int, len(index))
			for _, t := range F {
				e := m
				e[t.I]++
				e[t.J]++
				e[t.K]++
				k := e[d] - m[d] // the exponent of variable d in the term
				if k == 0 {
					continue
				}
				e[d]--
				i := index[e]
				for range k {
					row[i] = f.Add[row[i]][t.C]
				}
			}
			rows = append(rows, row)
		}
	}
	return rank(f, rows) == len(index)
}

func rank(f Field, rows [][]int) int {
	r := 0
	for c := range rows[0] {
		p := r
		for p < len(rows) && rows[p][c] == 0 {
			p++
		}
		if p == len(rows) {
			continue
		}
		rows[r], rows[p] = rows[p], rows[r]
		inv := 1
		for f.Mul[inv][rows[r][c]] != 1 {
			inv++
		}
		for i := r + 1; i < len(rows); i++ {
			if rows[i][c] == 0 {
				continue
			}
			m := f.Neg(f.Mul[inv][rows[i][c]])
			for j := c; j < len(rows[i]); j++ {
				rows[i][j] = f.Add[rows[i][j]][f.Mul[m][rows[r][j]]]
			}
		}
		r++
	}
	return r
}

// Random returns a form with random coefficients.
func Random(f Field, rng *rand.Rand) Cubic {
	var F Cubic
	for i := range 4 {
		for j := i; j < 4; j++ {
			for k := j; k < 4; k++ {
				F = append(F, Term{rng.IntN(f.Q), i, j, k})
			}
		}
	}
	return F
}
