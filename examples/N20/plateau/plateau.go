// Package plateau finds chains of least mass with a given boundary on a finite
// cell complex. The competitors are c + Dy, where D is the boundary matrix from
// top cells to facets. This is a linear program, and its dual solution is a
// calibration on the complex.
package plateau

import (
	"math"
	"math/big"
)

// Box returns the boundary matrix of a box of unit cubes with the given side
// lengths, with one row for each facet and one column for each cube. The
// function facet gives the row of the facet orthogonal to an axis at a corner.
func Box(dims ...int) (d [][]int, facet func(axis int, at ...int) int) {
	n := len(dims)
	start := make([]int, n+1)
	cubes := 1
	for k := range n {
		size := dims[k] + 1
		for j := range n {
			if j != k {
				size *= dims[j]
			}
		}
		start[k+1] = start[k] + size
		cubes *= dims[k]
	}
	facet = func(axis int, at ...int) int {
		i := 0
		for j := range n {
			side := dims[j]
			if j == axis {
				side++
			}
			i = i*side + at[j]
		}
		return start[axis] + i
	}
	d = table(start[n], cubes)
	at := make([]int, n)
	for s := range cubes {
		for j, r := n-1, s; j >= 0; j-- {
			at[j], r = r%dims[j], r/dims[j]
		}
		sign := 1
		for k := range n {
			d[facet(k, at...)][s] = -sign
			at[k]++
			d[facet(k, at...)][s] = sign
			at[k]--
			sign = -sign
		}
	}
	return d, facet
}

// Strip returns the boundary matrix of the strip of the triangles
// (i, i+1, i+2) with the corners modulo k. Row i is the edge from i to i+1, and
// row k+i is the edge from i to i+2. For odd k it is a Moebius strip, and for
// even k an annulus.
func Strip(k int) [][]int {
	d := table(2*k, k)
	for i := range k {
		d[i][i] = 1
		d[(i+1)%k][i] = 1
		d[k+i][i] = -1
	}
	return d
}

// Result is a chain of least mass and the proof of it.
type Result struct {
	Mass  *big.Rat   // the least mass
	Chain []*big.Rat // the chain c + Dy, one number for each facet
	Form  []*big.Rat // the calibration, one number for each facet
}

// Least minimizes the sum of |c + Dy| over all real vectors y. The variables
// are the positive and the negative parts of y, then the parts p and q of
// c + Dy = p - q.
func Least(d [][]int, c []int) Result {
	rows, cells := len(d), len(d[0])
	vars := 2*cells + 2*rows
	t := make([][]*big.Rat, rows+1) // the last row holds the reduced prices
	for i := range t {
		t[i] = make([]*big.Rat, vars+1)
		for j := range t[i] {
			t[i][j] = new(big.Rat)
		}
	}
	base := make([]int, rows)
	for i := range rows {
		s, part := 1, 0
		if c[i] < 0 {
			s, part = -1, 1
		}
		for j := range cells {
			t[i][j].SetInt64(int64(-s * d[i][j]))
			t[i][cells+j].SetInt64(int64(s * d[i][j]))
		}
		t[i][2*cells+2*i].SetInt64(int64(s))
		t[i][2*cells+2*i+1].SetInt64(int64(-s))
		t[i][vars].SetInt64(int64(s * c[i]))
		t[rows][2*cells+2*i].SetInt64(1)
		t[rows][2*cells+2*i+1].SetInt64(1)
		base[i] = 2*cells + 2*i + part
	}
	for i := range rows {
		for j := range t[rows] {
			t[rows][j].Sub(t[rows][j], t[i][j])
		}
	}
	Simplex(t, base)

	r := Result{Mass: new(big.Rat).Neg(t[rows][vars])}
	for i := range rows {
		r.Chain = append(r.Chain, new(big.Rat))
		r.Form = append(r.Form, new(big.Rat).Sub(big.NewRat(1, 1), t[rows][2*cells+2*i]))
	}
	for i, j := range base {
		if j < 2*cells {
			continue
		}
		e := (j - 2*cells) / 2
		if (j-2*cells)%2 == 0 {
			r.Chain[e].Add(r.Chain[e], t[i][vars])
		} else {
			r.Chain[e].Sub(r.Chain[e], t[i][vars])
		}
	}
	return r
}

// region simplex

// Simplex improves a corner of the program until no price is negative. The
// table t has one row for each equation and a last row for the prices. Its
// last column holds the values of the variables in base.
func Simplex(t [][]*big.Rat, base []int) {
	prices, last := t[len(base)], len(t[0])-1
	for {
		in := 0
		for in < last && prices[in].Sign() >= 0 {
			in++
		}
		if in == last {
			return
		}
		out := -1
		best := new(big.Rat)
		for i := range base {
			if t[i][in].Sign() <= 0 {
				continue
			}
			q := new(big.Rat).Quo(t[i][last], t[i][in])
			if out < 0 || q.Cmp(best) < 0 || q.Cmp(best) == 0 && base[i] < base[out] {
				out, best = i, q
			}
		}
		pivot(t, out, in)
		base[out] = in
	}
}

// endregion

// pivot solves the equation of row r for the variable k and puts the result
// into all other rows.
func pivot(t [][]*big.Rat, r, k int) {
	inv := new(big.Rat).Inv(t[r][k])
	var used []int
	for j := range t[r] {
		if t[r][j].Sign() != 0 {
			t[r][j].Mul(t[r][j], inv)
			used = append(used, j)
		}
	}
	for i := range t {
		if i == r || t[i][k].Sign() == 0 {
			continue
		}
		f := new(big.Rat).Set(t[i][k])
		for _, j := range used {
			t[i][j].Sub(t[i][j], new(big.Rat).Mul(f, t[r][j]))
		}
	}
}

// LeastWhole tries all whole vectors y with entries from -b to b and returns
// the least mass of c + Dy.
func LeastWhole(d [][]int, c []int, b int) int {
	y := make([]int, len(d[0]))
	for j := range y {
		y[j] = -b
	}
	best := -1
	for {
		mass := 0
		for i := range d {
			z := c[i]
			for j := range y {
				z += d[i][j] * y[j]
			}
			mass += max(z, -z)
		}
		if best < 0 || mass < best {
			best = mass
		}
		j := 0
		for j < len(y) && y[j] == b {
			y[j] = -b
			j++
		}
		if j == len(y) {
			return best
		}
		y[j]++
	}
}

// Det is the determinant of a small matrix of whole numbers, by expansion
// along the first row.
func Det(m [][]int) int {
	if len(m) == 0 {
		return 1
	}
	det, sign := 0, 1
	for j := range m[0] {
		if m[0][j] != 0 {
			minor := make([][]int, 0, len(m)-1)
			for _, row := range m[1:] {
				r := append([]int(nil), row[:j]...)
				minor = append(minor, append(r, row[j+1:]...))
			}
			det += sign * m[0][j] * Det(minor)
		}
		sign = -sign
	}
	return det
}

// Unimodular tells if each square block of d has the determinant 0, 1 or -1.
func Unimodular(d [][]int) bool {
	cols := len(d[0])
	for set := 1; set < 1<<cols; set++ {
		var pick []int
		for j := range cols {
			if set>>j&1 == 1 {
				pick = append(pick, j)
			}
		}
		if !blocks(d, pick, 0, nil) {
			return false
		}
	}
	return true
}

// blocks tests all blocks with the given columns whose first rows are m.
func blocks(d [][]int, pick []int, from int, m [][]int) bool {
	if len(m) == len(pick) {
		z := Det(m)
		return -1 <= z && z <= 1
	}
	for i := from; i < len(d); i++ {
		row := make([]int, len(pick))
		for k, j := range pick {
			row[k] = d[i][j]
		}
		if !blocks(d, pick, i+1, append(m[:len(m):len(m)], row)) {
			return false
		}
	}
	return true
}

func table(rows, cols int) [][]int {
	t := make([][]int, rows)
	for i := range t {
		t[i] = make([]int, cols)
	}
	return t
}

// Root finds a zero of f between a and b by bisection. The signs of f at the
// two ends must differ.
func Root(f func(float64) float64, a, b float64) float64 {
	up := f(a) > 0
	for range 200 {
		c := (a + b) / 2
		if (f(c) > 0) == up {
			a = c
		} else {
			b = c
		}
	}
	return (a + b) / 2
}

// Catenoid returns the distance of the two unit circles and the area for the
// catenoid with the radius c cosh(z/c).
func Catenoid(c float64) (h, area float64) {
	h = 2 * c * math.Acosh(1/c)
	return h, math.Pi * (c*c*math.Sinh(h/c) + c*h)
}

// CuspArea is the area of the surface w^2 = z^3 in the ball of radius r.
func CuspArea(r float64) float64 {
	s := Root(func(s float64) float64 { return s*s + s*s*s - r*r }, 0, r)
	return math.Pi * (2*s*s + 3*s*s*s)
}
