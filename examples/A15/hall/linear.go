// Package hall finds complements and Hall subgroups in small finite groups,
// as in Chapter 3 of A15. A group is given by its multiplication table, and
// the element 0 is 1. A subgroup is the sorted list of its elements.
package hall

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/A15/pgroup"
)

// Group is a multiplication table.
type Group = pgroup.Table

// form is the element v(u)g of a group modulo N. Here g is a known element,
// and v(u) = A u is a vector of L/N that depends on the unknown vector u.
type form struct {
	a [][]int // the matrix A, with one row for each coordinate of L/N
	g int
}

// section is a quotient L/N that is a vector space over F_p.
type section struct {
	t     Group
	p     int
	basis []int
	coord map[int][]int // the coordinates of each element of L
}

func newSection(t Group, l, n []int, p int) *section {
	s := &section{t: t, p: p, coord: map[int][]int{}}
	for _, x := range n {
		s.coord[x] = nil
	}
	for _, y := range l {
		if _, ok := s.coord[y]; ok {
			continue
		}
		s.basis = append(s.basis, y)
		next := map[int][]int{}
		for x, c := range s.coord {
			for k := range p {
				next[t[t.Pow(y, k)][x]] = append(slices.Clone(c), k)
			}
		}
		s.coord = next
	}
	return s
}

// mul multiplies two forms: (v g)(w h) = (v + g w) gh.
func (s *section) mul(x, y form) form {
	d, m := len(s.basis), len(x.a[0])
	z := form{a: make([][]int, d), g: s.t[x.g][y.g]}
	inv := s.t.Inv(x.g)
	for i := range d {
		z.a[i] = slices.Clone(x.a[i])
	}
	for j, b := range s.basis {
		c := s.coord[s.t[s.t[x.g][b]][inv]] // the image of a basis vector under g
		for i := range d {
			for k := range m {
				z.a[i][k] = (z.a[i][k] + c[i]*y.a[j][k]) % s.p
			}
		}
	}
	return z
}

// Complement looks for a subgroup H of K with HL = K and H ∩ L = N. Here N and
// L are normal subgroups of K, and L/N is an elementary abelian p-group. The
// second result is the number of these subgroups. If it is 0, H is nil.
func Complement(t Group, k, l, n []int, p int) (h []int, count int) {
	s := newSection(t, l, n, p)
	d := len(s.basis)
	// Elements g_1, ..., g_r of K that generate K together with L.
	var g []int
	for gen := l; len(gen) < len(k); gen = t.Generate(slices.Concat(l, g)) {
		for _, x := range k {
			if !slices.Contains(gen, x) {
				g = append(g, x)
				break
			}
		}
	}
	if len(g) == 0 {
		return n, 1
	}
	// The unknown elements v_i g_i, where u = (v_1, ..., v_r).
	x := make([]form, len(g))
	for i := range g {
		x[i] = form{a: zero(d, d*len(g)), g: g[i]}
		for j := range d {
			x[i].a[j][i*d+j] = 1
		}
	}
	coset := func(y int) int { // the smallest element of Ly
		m := y
		for _, z := range l {
			m = min(m, t[z][y])
		}
		return m
	}
	// Walk through K/L. Each step to a coset that is already known is a
	// relation of K/L, and it gives d equations for u.
	one := form{a: zero(d, d*len(g)), g: 0}
	known := map[int]form{coset(0): one}
	queue := []form{one}
	var eq [][]int
	for len(queue) > 0 {
		q := queue[0]
		queue = queue[1:]
		for i := range x {
			// region relation
			z := s.mul(x[i], q)
			c := coset(z.g)
			w, ok := known[c]
			if !ok {
				known[c] = z
				queue = append(queue, z)
				continue
			}
			b := s.coord[t[z.g][t.Inv(w.g)]] // z.g = b w.g with b in L
			for j := range d {
				row := make([]int, len(z.a[j])+1)
				for m := range z.a[j] {
					row[m] = (z.a[j][m] - w.a[j][m] + p) % p
				}
				row[len(row)-1] = (p - b[j]) % p
				eq = append(eq, row)
			}
			// endregion
		}
	}
	u, free, ok := Solve(eq, d*len(g), p)
	if !ok {
		return nil, 0
	}
	h = slices.Clone(n)
	for i := range g {
		v := 0
		for j, b := range s.basis {
			v = t[t.Pow(b, u[i*d+j])][v]
		}
		h = append(h, t[v][g[i]])
	}
	count = 1
	for range free {
		count *= p
	}
	return t.Generate(h), count
}

func zero(m, n int) [][]int {
	a := make([][]int, m)
	for i := range a {
		a[i] = make([]int, n)
	}
	return a
}

// Solve finds one solution of a system of linear equations in n unknowns over
// F_p. The last entry of a row is the right side. It also returns the
// dimension of the space of solutions.
func Solve(eq [][]int, n, p int) (u []int, free int, ok bool) {
	var pivots []int
	row := 0
	for c := 0; c < n; c++ {
		i := row
		for i < len(eq) && eq[i][c] == 0 {
			i++
		}
		if i == len(eq) {
			continue
		}
		eq[row], eq[i] = eq[i], eq[row]
		inv := 1
		for inv*eq[row][c]%p != 1 {
			inv++
		}
		for k := range eq[row] {
			eq[row][k] = eq[row][k] * inv % p
		}
		for i := range eq {
			if f := eq[i][c]; i != row && f != 0 {
				for k := range eq[i] {
					eq[i][k] = (eq[i][k] + (p-f)*eq[row][k]) % p
				}
			}
		}
		pivots = append(pivots, c)
		row++
	}
	for _, r := range eq[row:] {
		if r[n] != 0 {
			return nil, 0, false
		}
	}
	u = make([]int, n)
	for i, c := range pivots {
		u[c] = eq[i][n]
	}
	return u, n - len(pivots), true
}
