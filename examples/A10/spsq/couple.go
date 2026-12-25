// Package spsq derives exact couples of finite groups and finds the pages of
// filtered complexes over a finite field, as in Chapter 8 of A10 Homological
// Algebra.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package spsq

// Group is the addition table of a finite abelian group with the elements
// 0, ..., len-1. The element 0 is the neutral one.
type Group [][]int

// Cyclic returns the cyclic group of order n.
func Cyclic(n int) Group {
	g := make(Group, n)
	for a := range g {
		g[a] = make([]int, n)
		for b := range g[a] {
			g[a][b] = (a + b) % n
		}
	}
	return g
}

// Couple is an exact couple of finite groups with one group D[p] and one
// group E[p] for each index p. The indices are read modulo len(D), and
//
//	I[p]: D[p] -> D[p-1],  J[p]: D[p] -> E[p+Step],  K[p]: E[p] -> D[p+1].
//
// A couple without a grading has one index. For a finite filtration with
// F^0 = C and F^t = 0 the indices are 0, ..., t. The group D[t] = 0 cuts the
// circle, so no map passes from the end to the start. Then exactness fails at
// D[0], where the groups D[-1], D[-2], ... are left out, and no page needs it.
type Couple struct {
	D, E    []Group
	I, J, K [][]int
	Step    int
}

// Derive returns the derived couple.
func (c Couple) Derive() Couple {
	m := len(c.D)
	at := func(p int) int { return ((p % m) + m) % m }
	next := Couple{Step: c.Step + 1}
	im, newD, back := make([][]int, m), make([][]int, m), make([][]int, m)
	rep, newE := make([][]int, m), make([][]int, m)

	// region image
	for p := range m { // the image of i in D[p]
		newD[p], back[p] = fill(len(c.D[p])), fill(len(c.D[p]))
		for x, y := range c.I[at(p+1)] {
			if newD[p][y] < 0 {
				newD[p][y] = len(im[p])
				im[p] = append(im[p], y)
				back[p][y] = x // i(x) = y
			}
		}
	}
	// endregion
	for p := range m {
		// The image of d in E[p], which comes from E[p-1-Step].
		q := at(p - 1 - c.Step)
		var bound []int
		for e := range c.E[q] {
			bound = append(bound, c.J[at(q+1)][c.K[q][e]])
		}
		// The cosets of the image in the kernel of d.
		newE[p] = fill(len(c.E[p]))
		for e := range c.E[p] {
			if newE[p][e] >= 0 || c.J[at(p+1)][c.K[p][e]] != 0 {
				continue
			}
			for _, b := range bound {
				newE[p][c.E[p][e][b]] = len(rep[p])
			}
			rep[p] = append(rep[p], e)
		}
		next.D = append(next.D, table(c.D[p], im[p], newD[p]))
		next.E = append(next.E, table(c.E[p], rep[p], newE[p]))
	}
	next.I, next.J, next.K = make([][]int, m), make([][]int, m), make([][]int, m)
	for p := range m {
		// region derive
		for _, y := range im[p] {
			x := back[p][y] // x lies in D[p+1], and i(x) = y
			next.I[p] = append(next.I[p], newD[at(p-1)][c.I[p][y]])
			next.J[p] = append(next.J[p], newE[at(p+1+c.Step)][c.J[at(p+1)][x]])
		}
		for _, e := range rep[p] {
			next.K[p] = append(next.K[p], newD[at(p+1)][c.K[p][e]])
		}
		// endregion
	}
	return next
}

// Differential returns the values of d = jk on E[p]. The values lie in
// E[p+1+Step].
func (c Couple) Differential(p int) []int {
	var d []int
	for _, y := range c.K[p] {
		d = append(d, c.J[(p+1)%len(c.D)][y])
	}
	return d
}

// table restricts an addition to the listed elements, with new numbers.
func table(g Group, list, number []int) Group {
	t := make(Group, len(list))
	for a, x := range list {
		t[a] = make([]int, len(list))
		for b, y := range list {
			t[a][b] = number[g[x][y]]
		}
	}
	return t
}

func fill(n int) []int {
	v := make([]int, n)
	for i := range v {
		v[i] = -1
	}
	return v
}

// Bockstein returns the couple of the complex Z -> Z, multiplication by n,
// with the reduction modulo the prime l. The element a + l*b of E stands for
// a times the class e of degree 0 plus b times the class f of degree 1. The
// prime l has to divide n.
func Bockstein(n, l int) Couple {
	e := make(Group, l*l)
	k := make([]int, l*l)
	for x := range e {
		e[x] = make([]int, l*l)
		for y := range e[x] {
			e[x][y] = (x+y)%l + l*((x/l+y/l)%l)
		}
		k[x] = (x % l) * (n / l) % n
	}
	i, j := make([]int, n), make([]int, n)
	for x := range n {
		i[x], j[x] = l*x%n, l*(x%l)
	}
	return Couple{D: []Group{Cyclic(n)}, E: []Group{e}, I: [][]int{i}, J: [][]int{j}, K: [][]int{k}}
}
