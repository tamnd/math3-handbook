// Package structures has the programs of F11 Chapter 11. It models a finite set by {0, ..., n-1}, a binary
// operation on it by its table, and a renaming of the elements by a permutation. Two tables are isomorphic when a
// permutation carries one to the other, and the automorphisms of a table are the permutations that carry it to
// itself. The package lists all tables on 2 and 3 names, sorts them into classes of isomorphic tables, finds the
// tables of groups on 4 names, and does the same for the partial orders on a few names.
//
// A finite model shows examples. It proves no theorem of type theory.
package structures

import "math/big"

// Op is a binary operation on {0, ..., n-1}: op[x][y] is the value at (x, y).
type Op [][]int

// Perm is a permutation of {0, ..., n-1}: p[i] is the image of i.
type Perm []int

// Rel is a relation on {0, ..., n-1}: r[x][y] says that x is related to y.
type Rel [][]bool

// Perms returns the n! permutations of {0, ..., n-1}, in lexicographic order.
func Perms(n int) []Perm {
	var out []Perm
	p := make(Perm, n)
	used := make([]bool, n)
	var rec func(i int)
	rec = func(i int) {
		if i == n {
			out = append(out, append(Perm(nil), p...))
			return
		}
		for v := 0; v < n; v++ {
			if !used[v] {
				used[v] = true
				p[i] = v
				rec(i + 1)
				used[v] = false
			}
		}
	}
	rec(0)
	return out
}

// Inverse returns the inverse permutation of p.
func Inverse(p Perm) Perm {
	q := make(Perm, len(p))
	for i, v := range p {
		q[v] = i
	}
	return q
}

// Carry renames the elements of the table op by p: the result sends (p(x), p(y)) to p(op(x, y)). This is the
// transport of the operation along the bijection p, as in Section 4.8.
func Carry(op Op, p Perm) Op {
	n := len(op)
	out := make(Op, n)
	for i := range out {
		out[i] = make([]int, n)
	}
	for x := 0; x < n; x++ {
		for y := 0; y < n; y++ {
			out[p[x]][p[y]] = p[op[x][y]]
		}
	}
	return out
}

// Equal reports whether two tables are the same.
func Equal(a, b Op) bool {
	if len(a) != len(b) {
		return false
	}
	for x := range a {
		for y := range a[x] {
			if a[x][y] != b[x][y] {
				return false
			}
		}
	}
	return true
}

// Respects reports whether f(op1(x, y)) = op2(f(x), f(y)) for all x and y: f is a homomorphism of magmas.
func Respects(f Perm, op1, op2 Op) bool {
	for x := range op1 {
		for y := range op1 {
			if f[op1[x][y]] != op2[f[x]][f[y]] {
				return false
			}
		}
	}
	return true
}

// Isos returns the bijections from the names of a to the names of b that respect the two tables.
func Isos(a, b Op) []Perm {
	if len(a) != len(b) {
		return nil
	}
	var out []Perm
	for _, p := range Perms(len(a)) {
		if Respects(p, a, b) {
			out = append(out, p)
		}
	}
	return out
}

// Aut returns the automorphisms of the table op.
func Aut(op Op) []Perm { return Isos(op, op) }

// AllOps returns the n^(n*n) tables on {0, ..., n-1}.
func AllOps(n int) []Op {
	cells := n * n
	total := 1
	for i := 0; i < cells; i++ {
		total *= n
	}
	out := make([]Op, 0, total)
	for code := 0; code < total; code++ {
		op := make(Op, n)
		c := code
		for x := 0; x < n; x++ {
			op[x] = make([]int, n)
			for y := 0; y < n; y++ {
				op[x][y] = c % n
				c /= n
			}
		}
		out = append(out, op)
	}
	return out
}

// Associative reports whether op(op(x, y), z) = op(x, op(y, z)) for all x, y and z.
func Associative(op Op) bool {
	n := len(op)
	for x := 0; x < n; x++ {
		for y := 0; y < n; y++ {
			for z := 0; z < n; z++ {
				if op[op[x][y]][z] != op[x][op[y][z]] {
					return false
				}
			}
		}
	}
	return true
}

// IsGroup reports whether op is the table of a group: it is associative, it has a unit, and each element has an
// inverse for that unit.
func IsGroup(op Op) bool {
	n := len(op)
	if !Associative(op) {
		return false
	}
	for e := 0; e < n; e++ {
		unit := true
		for x := 0; x < n && unit; x++ {
			unit = op[e][x] == x && op[x][e] == x
		}
		if !unit {
			continue
		}
		for x := 0; x < n; x++ {
			found := false
			for y := 0; y < n && !found; y++ {
				found = op[x][y] == e && op[y][x] == e
			}
			if !found {
				return false
			}
		}
		return true
	}
	return false
}

// key is a code of a table that serves as a map key.
func key(op Op) string {
	b := make([]byte, 0, len(op)*len(op))
	for _, row := range op {
		for _, v := range row {
			b = append(b, byte(v))
		}
	}
	return string(b)
}

// Classes sorts the tables into classes of isomorphic tables and returns the classes. Each table must have the
// same number of names n, and the list must be closed under renaming by permutations of {0, ..., n-1}.
func Classes(ops []Op) [][]Op {
	if len(ops) == 0 {
		return nil
	}
	perms := Perms(len(ops[0]))
	seen := map[string]bool{}
	var out [][]Op
	for _, op := range ops {
		if seen[key(op)] {
			continue
		}
		var class []Op
		for _, p := range perms {
			c := Carry(op, p)
			if !seen[key(c)] {
				seen[key(c)] = true
				class = append(class, c)
			}
		}
		out = append(out, class)
	}
	return out
}

// GroupOps returns the tables of groups on {0, ..., n-1}. It runs through the Latin squares, since the table of a
// group has each name once in each row and each column, and keeps those that pass IsGroup.
func GroupOps(n int) []Op {
	op := make(Op, n)
	for i := range op {
		op[i] = make([]int, n)
	}
	var out []Op
	var rec func(cell int)
	rec = func(cell int) {
		if cell == n*n {
			if IsGroup(op) {
				c := make(Op, n)
				for i := range op {
					c[i] = append([]int(nil), op[i]...)
				}
				out = append(out, c)
			}
			return
		}
		x, y := cell/n, cell%n
		for v := 0; v < n; v++ {
			ok := true
			for k := 0; k < y && ok; k++ {
				ok = op[x][k] != v
			}
			for k := 0; k < x && ok; k++ {
				ok = op[k][y] != v
			}
			if ok {
				op[x][y] = v
				rec(cell + 1)
			}
		}
	}
	rec(0)
	return out
}

// SumInverseAut returns the sum of 1/|Aut(c)| over the classes, with one table c from each class.
func SumInverseAut(classes [][]Op) *big.Rat {
	s := new(big.Rat)
	for _, class := range classes {
		s.Add(s, big.NewRat(1, int64(len(Aut(class[0])))))
	}
	return s
}

// HasElementOfOrder4 reports whether the group table op, with unit e, has an element x with x^4 = e and x^2 != e.
func HasElementOfOrder4(op Op, e int) bool {
	for x := range op {
		x2 := op[x][x]
		if x2 != e && op[x2][x2] == e {
			return true
		}
	}
	return false
}

// Unit returns the unit of a group table, or -1 if it has none.
func Unit(op Op) int {
	for e := range op {
		unit := true
		for x := range op {
			unit = unit && op[e][x] == x && op[x][e] == x
		}
		if unit {
			return e
		}
	}
	return -1
}

// PartialOrders returns the partial orders on {0, ..., n-1}: the reflexive, antisymmetric and transitive relations.
func PartialOrders(n int) []Rel {
	var out []Rel
	pairs := [][2]int{}
	for x := 0; x < n; x++ {
		for y := 0; y < n; y++ {
			if x != y {
				pairs = append(pairs, [2]int{x, y})
			}
		}
	}
	for mask := 0; mask < 1<<len(pairs); mask++ {
		r := make(Rel, n)
		for x := range r {
			r[x] = make([]bool, n)
			r[x][x] = true
		}
		for i, pr := range pairs {
			if mask>>i&1 == 1 {
				r[pr[0]][pr[1]] = true
			}
		}
		if partialOrder(r) {
			out = append(out, r)
		}
	}
	return out
}

func partialOrder(r Rel) bool {
	n := len(r)
	for x := 0; x < n; x++ {
		for y := 0; y < n; y++ {
			if x != y && r[x][y] && r[y][x] {
				return false
			}
			for z := 0; z < n; z++ {
				if r[x][y] && r[y][z] && !r[x][z] {
					return false
				}
			}
		}
	}
	return true
}

// Monotone reports whether x r1 y gives f(x) r2 f(y) for all x and y.
func Monotone(f Perm, r1, r2 Rel) bool {
	for x := range r1 {
		for y := range r1 {
			if r1[x][y] && !r2[f[x]][f[y]] {
				return false
			}
		}
	}
	return true
}

// OrderIsos returns the bijections f with f monotone from r1 to r2 and the inverse of f monotone from r2 to r1.
func OrderIsos(r1, r2 Rel) []Perm {
	var out []Perm
	for _, p := range Perms(len(r1)) {
		if Monotone(p, r1, r2) && Monotone(Inverse(p), r2, r1) {
			out = append(out, p)
		}
	}
	return out
}

// OrderClasses returns the number of classes of isomorphic partial orders in the list, and the number of
// automorphisms of one order in each class.
func OrderClasses(orders []Rel) (int, []int) {
	done := make([]bool, len(orders))
	var auts []int
	for i := range orders {
		if done[i] {
			continue
		}
		for j := range orders {
			if len(OrderIsos(orders[i], orders[j])) > 0 {
				done[j] = true
			}
		}
		auts = append(auts, len(OrderIsos(orders[i], orders[i])))
	}
	return len(auts), auts
}
