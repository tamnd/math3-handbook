// Package tableaux has the partitions, skew tableaux and bijections of D6,
// Chapter 1: chains in Young's lattice, hook lengths, the involution of Bender
// and Knuth, the bijection of Hillman and Grassl with its inverse, and the
// excited diagrams of Naruse's formula.
//
// Rows and columns count from 0 in the code and from 1 in the text.
package tableaux

import (
	"fmt"
	"math/big"
)

// A Partition is a list of positive parts in weakly decreasing order. The
// empty partition is an empty list.
type Partition []int

// A Filling gives an integer to each cell of a diagram, row by row.
type Filling [][]int

// A Cell is a pair of a row and a column.
type Cell struct{ Row, Col int }

// Size returns the sum of the parts.
func (p Partition) Size() int {
	n := 0
	for _, a := range p {
		n += a
	}
	return n
}

// Conjugate returns the lengths of the columns of the diagram.
func (p Partition) Conjugate() Partition {
	if len(p) == 0 {
		return nil
	}
	c := make(Partition, p[0])
	for _, a := range p {
		for j := range a {
			c[j]++
		}
	}
	return c
}

// Contains reports whether the diagram of p contains the diagram of q.
func (p Partition) Contains(q Partition) bool {
	if len(q) > len(p) {
		return false
	}
	for i := range q {
		if q[i] > p[i] {
			return false
		}
	}
	return true
}

// Partitions returns all partitions of n.
func Partitions(n int) []Partition {
	var out []Partition
	var rec func(left, most int, p Partition)
	rec = func(left, most int, p Partition) {
		if left == 0 {
			out = append(out, append(Partition{}, p...))
			return
		}
		for a := min(left, most); a > 0; a-- {
			rec(left-a, a, append(p, a))
		}
	}
	rec(n, n, nil)
	return out
}

// Down returns the partitions that p covers: p with one corner taken away.
func (p Partition) Down() []Partition {
	var out []Partition
	for i := range p {
		if i+1 < len(p) && p[i+1] == p[i] {
			continue
		}
		q := append(Partition{}, p...)
		q[i]--
		if q[i] == 0 {
			q = q[:i]
		}
		out = append(out, q)
	}
	return out
}

// Up returns the partitions that cover p: p with one addable cell.
func (p Partition) Up() []Partition {
	var out []Partition
	for i := range p {
		if i > 0 && p[i-1] == p[i] {
			continue
		}
		q := append(Partition{}, p...)
		q[i]++
		out = append(out, q)
	}
	return append(out, append(append(Partition{}, p...), 1))
}

// Chains counts the saturated chains from mu to lambda in Young's lattice,
// which is the number of standard tableaux of shape lambda/mu. It returns 0 if
// lambda does not contain mu.
func Chains(lambda, mu Partition) *big.Int {
	memo := map[string]*big.Int{}
	var rec func(p Partition) *big.Int
	rec = func(p Partition) *big.Int {
		if !p.Contains(mu) {
			return new(big.Int)
		}
		if p.Size() == mu.Size() {
			return big.NewInt(1)
		}
		key := fmt.Sprint(p)
		if v, ok := memo[key]; ok {
			return v
		}
		sum := new(big.Int)
		for _, q := range p.Down() {
			sum.Add(sum, rec(q))
		}
		memo[key] = sum
		return sum
	}
	return rec(lambda)
}

// Hook returns the hook length of the cell c of p.
func (p Partition) Hook(c Cell) int {
	return p[c.Row] - c.Col + p.Conjugate()[c.Col] - c.Row - 1
}

// HookCount returns the number of standard tableaux of shape p by the hook
// length formula (thm:ptab-hook-volume).
func HookCount(p Partition) *big.Int {
	conj := p.Conjugate()
	product := big.NewInt(1)
	for i, a := range p {
		for j := range a {
			product.Mul(product, big.NewInt(int64(a-j+conj[j]-i-1)))
		}
	}
	n := new(big.Int).MulRange(1, int64(p.Size()))
	return n.Quo(n, product)
}

// Involutions returns t_0, ..., t_n, where t_k counts the w in S_k with
// w^2 = 1, by the recurrence of thm:ptab-involutions.
func Involutions(n int) []*big.Int {
	t := []*big.Int{big.NewInt(1), big.NewInt(1)}
	for k := 1; k < n; k++ {
		next := new(big.Int).Mul(big.NewInt(int64(k)), t[k-1])
		t = append(t, next.Add(next, t[k]))
	}
	return t[:n+1]
}

// BenderKnuth applies the involution for i and i + 1 to a skew tableau, given
// as a map from its cells to their entries (thm:ptab-bender-knuth).
func BenderKnuth(t map[Cell]int, i int) map[Cell]int {
	free := func(c Cell) bool {
		switch t[c] {
		case i:
			return t[Cell{c.Row + 1, c.Col}] != i+1
		case i + 1:
			return t[Cell{c.Row - 1, c.Col}] != i
		}
		return false
	}
	out := make(map[Cell]int, len(t))
	rows := map[int][2]int{} // the numbers of free i and free i + 1 in a row
	first := map[int]int{}   // the first free column of a row
	for c, v := range t {
		out[c] = v
		if free(c) {
			n := rows[c.Row]
			n[v-i]++
			rows[c.Row] = n
			if f, ok := first[c.Row]; !ok || c.Col < f {
				first[c.Row] = c.Col
			}
		}
	}
	for c := range t {
		if free(c) {
			// The free cells of a row are neighbors. The first ones get i.
			out[c] = i
			if c.Col >= first[c.Row]+rows[c.Row][1] {
				out[c] = i + 1
			}
		}
	}
	return out
}

// Remove does one removal step of Hillman and Grassl on a reverse plane
// partition that is not 0. It lowers the entries on the path by 1 and returns
// the recorded cell.
func Remove(shape Partition, a Filling) Cell {
	conj := shape.Conjugate()
	// region remove
	s := 0
	for a[conj[s]-1][s] == 0 { // the first column that is not all 0
		s++
	}
	i, j := conj[s]-1, s // its lowest cell
	for {
		v := a[i][j]
		a[i][j]--
		if i > 0 && a[i-1][j] == v {
			i-- // up to an equal entry
		} else if j+1 < shape[i] {
			j++ // right
		} else {
			break // the end of row i
		}
	}
	return Cell{i, s}
	// endregion
}

// Insert undoes a removal step that recorded the cell c: it adds 1 along the
// reverse path. It reports whether c was allowed, that is, whether the path
// stopped at the lowest cell of the column of c.
func Insert(shape Partition, a Filling, c Cell) bool {
	i, j := c.Row, shape[c.Row]-1
	for {
		v := a[i][j]
		a[i][j]++
		if i+1 < len(shape) && j < shape[i+1] && a[i+1][j] == v {
			i++
		} else if j > c.Col {
			j--
		} else {
			break
		}
	}
	return i+1 == len(shape) || shape[i+1] <= j
}

// zero returns the filling 0 of a shape.
func zero(shape Partition) Filling {
	a := make(Filling, len(shape))
	for i := range a {
		a[i] = make([]int, shape[i])
	}
	return a
}

// Sum returns the sum of the entries.
func (a Filling) Sum() int {
	n := 0
	for _, row := range a {
		for _, v := range row {
			n += v
		}
	}
	return n
}

// HillmanGrassl returns the table m that counts how often each cell is
// recorded, for a reverse plane partition a (thm:ptab-hillman-grassl).
func HillmanGrassl(shape Partition, a Filling) Filling {
	b := make(Filling, len(a))
	for i := range a {
		b[i] = append([]int{}, a[i]...)
	}
	m := zero(shape)
	for b.Sum() > 0 {
		c := Remove(shape, b)
		m[c.Row][c.Col]++
	}
	return m
}

// Inverse returns the reverse plane partition with the table m. It goes through
// the columns from right to left and through each column from the top to the
// bottom. The second result is false if some cell was not allowed, which never
// happens by lem:ptab-order.
func Inverse(shape Partition, m Filling) (Filling, bool) {
	a := zero(shape)
	conj := shape.Conjugate()
	ok := true
	for s := len(conj) - 1; s >= 0; s-- {
		for r := range conj[s] {
			for range m[r][s] {
				ok = Insert(shape, a, Cell{r, s}) && ok
			}
		}
	}
	return a, ok
}

// Excited returns the excited diagrams of mu in lambda (def:ptab-excited).
func Excited(lambda, mu Partition) []map[Cell]bool {
	start := map[Cell]bool{}
	for i, a := range mu {
		for j := range a {
			start[Cell{i, j}] = true
		}
	}
	in := func(c Cell) bool { return c.Row < len(lambda) && c.Col < lambda[c.Row] }
	seen := map[string]bool{fmt.Sprint(start): true}
	out := []map[Cell]bool{start}
	for k := 0; k < len(out); k++ {
		d := out[k]
		for c := range d {
			below, right, corner := Cell{c.Row + 1, c.Col}, Cell{c.Row, c.Col + 1}, Cell{c.Row + 1, c.Col + 1}
			if !in(corner) || d[below] || d[right] || d[corner] {
				continue
			}
			e := map[Cell]bool{corner: true}
			for b := range d {
				if b != c {
					e[b] = true
				}
			}
			if key := fmt.Sprint(e); !seen[key] {
				seen[key] = true
				out = append(out, e)
			}
		}
	}
	return out
}

// Naruse returns the number of standard tableaux of shape lambda/mu by the sum
// over the excited diagrams (thm:ptab-naruse).
func Naruse(lambda, mu Partition) *big.Rat {
	conj := lambda.Conjugate()
	sum := new(big.Rat)
	for _, d := range Excited(lambda, mu) {
		product := int64(1)
		for i, a := range lambda {
			for j := range a {
				if !d[Cell{i, j}] {
					product *= int64(a - j + conj[j] - i - 1)
				}
			}
		}
		sum.Add(sum, big.NewRat(1, product))
	}
	n := new(big.Int).MulRange(1, int64(lambda.Size()-mu.Size()))
	return sum.Mul(sum, new(big.Rat).SetInt(n))
}
