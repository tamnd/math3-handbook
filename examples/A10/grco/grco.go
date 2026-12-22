// Package grco computes the cohomology of small groups and the groups of
// factor sets, as in Chapter 6 of A10 Homological Algebra.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package grco

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

// Table is the multiplication table of a finite group with the elements
// 0, ..., len-1. The element 0 is the identity.
type Table [][]int

// Cyclic returns the cyclic group of order n, written with addition.
func Cyclic(n int) Table {
	t := make(Table, n)
	for g := range t {
		t[g] = make([]int, n)
		for h := range t[g] {
			t[g][h] = (g + h) % n
		}
	}
	return t
}

// Product returns the direct product. The pair (g, h) has the number
// g + len(a)*h.
func Product(a, b Table) Table {
	n := len(a)
	t := make(Table, n*len(b))
	for x := range t {
		t[x] = make([]int, len(t))
		for y := range t {
			t[x][y] = a[x%n][y%n] + n*b[x/n][y/n]
		}
	}
	return t
}

// Check tests the axioms of a group.
func (t Table) Check() error {
	for a := range t {
		if t[a][0] != a || t[0][a] != a {
			return errors.New("grco: 0 is not the identity")
		}
		inverse := false
		for b := range t {
			inverse = inverse || t[a][b] == 0
			for c := range t {
				if t[t[a][b]][c] != t[a][t[b][c]] {
					return errors.New("grco: the product is not associative")
				}
			}
		}
		if !inverse {
			return errors.New("grco: an element has no inverse")
		}
	}
	return nil
}

// Center returns the number of elements that commute with all elements.
func (t Table) Center() int {
	n := 0
	for a := range t {
		central := true
		for b := range t {
			central = central && t[a][b] == t[b][a]
		}
		if central {
			n++
		}
	}
	return n
}

// Profile returns the number of elements of each order.
func (t Table) Profile() map[int]int {
	p := make(map[int]int)
	for a := range t {
		k := 1
		for x := a; x != 0; x = t[x][a] {
			k++
		}
		p[k]++
	}
	return p
}

// Module is the module Z^Rank, or F_p^Rank, with one matrix for each group
// element.
type Module struct {
	Rank int
	Act  []chcx.Matrix
}

// Trivial returns the module of rank 1 with the trivial action of g.
func Trivial(g Table) Module {
	m := Module{Rank: 1, Act: make([]chcx.Matrix, len(g))}
	for i := range m.Act {
		m.Act[i] = chcx.Identity(1)
	}
	return m
}

// Cochains returns the complex of the normalized cochains of the degrees
// 0, ..., top. Its cohomology in the degrees below top is H^n(G, A).
func Cochains(g Table, m Module, top int) chcx.Complex {
	c := chcx.Complex{Dims: []int{m.Rank}}
	for n := range top {
		rows := c.Dims[n] * (len(g) - 1)
		c.Dims = append(c.Dims, rows)
		c.Diff = append(c.Diff, differential(g, m, n, rows, c.Dims[n]))
	}
	return c
}

// differential returns the matrix from degree n to degree n+1. The tuple
// (g_1, ..., g_n) with all g_i > 0 has the number with the digits g_i - 1 in
// base len(g) - 1.
func differential(g Table, m Module, n, rows, cols int) chcx.Matrix {
	d := chcx.Zero(rows, cols)
	add := func(row int, tuple []int, sign int64, block chcx.Matrix) {
		col := 0
		for _, x := range tuple {
			if x == 0 {
				return // a normalized cochain is 0 here
			}
			col = col*(len(g)-1) + x - 1
		}
		for i, line := range block {
			for j, v := range line {
				d[row*m.Rank+i][col*m.Rank+j] += sign * v
			}
		}
	}
	id := chcx.Identity(m.Rank)
	for row := range rows / m.Rank {
		x := digits(row, len(g)-1, n+1)
		// region differential
		add(row, x[1:], 1, m.Act[x[0]])
		sign := int64(1)
		for i := range n {
			sign = -sign
			y := append([]int(nil), x[:i]...)
			y = append(y, g[x[i]][x[i+1]])
			add(row, append(y, x[i+2:]...), sign, id)
		}
		add(row, x[:n], -sign, id)
		// endregion
	}
	return d
}

func digits(row, base, n int) []int {
	x := make([]int, n)
	for i := n - 1; i >= 0; i-- {
		x[i] = row%base + 1
		row /= base
	}
	return x
}

// Cohomology returns H^0, ..., H^top of the group with values in the module
// over Z.
func Cohomology(g Table, m Module, top int) ([]chcx.Group, error) {
	h, err := chcx.Cohomology(Cochains(g, m, top+1))
	if err != nil {
		return nil, err
	}
	list := make([]chcx.Group, top+1)
	for n := range list {
		list[n] = h[n]
	}
	return list, nil
}

// Dimensions returns the dimensions of H^0, ..., H^top over F_p.
func Dimensions(g Table, m Module, top int, p int64) []int {
	c := Cochains(g, m, top+1)
	dim := make([]int, top+1)
	before := 0
	for n := range dim {
		r := chcx.RankMod(c.Diff[n], p)
		dim[n] = c.Dims[n] - r - before
		before = r
	}
	return dim
}

// Kernel is a finite abelian group with an action: Act[g][a] is ga.
type Kernel struct {
	Add Table
	Act [][]int
}

// Extension returns the group of the normalized cocycle f on g with values
// in k. The pair (a, g) has the number a + |A| g.
func Extension(g Table, k Kernel, f func(g, h int) int) Table {
	n := len(k.Add)
	e := make(Table, n*len(g))
	for i := range e {
		e[i] = make([]int, len(e))
	}
	// region product
	for x := range e {
		for y := range e {
			a, s, b, t := x%n, x/n, y%n, y/n
			c := k.Add[k.Add[a][k.Act[s][b]]][f(s, t)]
			e[x][y] = c + n*g[s][t]
		}
	}
	// endregion
	return e
}
