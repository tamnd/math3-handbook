// Package sheaves computes the sections of a sheaf of vector spaces over F_p on a finite space, as the kernel of a
// matrix, and the support of a section.
package sheaves

import (
	"fmt"
	"slices"
)

// This file serves G13, Chapter 1, "Sheaves and locally ringed spaces".

// A Sheaf is a sheaf of vector spaces over the field with P elements on a finite space with the points 0, ..., n-1.
// Opens[x] lists the smallest open set around x, with x in it. The stalk at x is F_P^Dim[x]. For y != x in Opens[x] the
// matrix Res[{x, y}], with Dim[y] rows and Dim[x] columns, is the restriction from the stalk at x to the stalk at y.
type Sheaf struct {
	P     int
	Opens [][]int
	Dim   []int
	Res   map[[2]int][][]int
}

// Sections returns a basis of the sections over the open set w. A section is one vector: the stalks of the points of w
// stand one after the other, in the order of w.
func (s *Sheaf) Sections(w []int) [][]int {
	// region sections
	at, n := s.offsets(w)
	var rows [][]int
	for _, x := range w {
		for _, y := range s.Opens[x] {
			if y == x {
				continue
			}
			for i, r := range s.Res[[2]int{x, y}] {
				row := make([]int, n) // the entry i of r s_x - s_y
				copy(row[at[x]:], r)
				row[at[y]+i] = s.P - 1
				rows = append(rows, row)
			}
		}
	}
	return kernel(rows, n, s.P)
	// endregion
}

// Support returns the points of the open set w at which the section v has a germ that is not 0.
func (s *Sheaf) Support(w, v []int) []int {
	// region support
	at, _ := s.offsets(w)
	var out []int
	for _, x := range w {
		germ := v[at[x] : at[x]+s.Dim[x]]
		if slices.ContainsFunc(germ, func(a int) bool { return a%s.P != 0 }) {
			out = append(out, x)
		}
	}
	return out
	// endregion
}

// offsets returns the place where the stalk of each point of w starts in the vector of a section, and its length.
func (s *Sheaf) offsets(w []int) (map[int]int, int) {
	at, n := map[int]int{}, 0
	for _, x := range w {
		at[x] = n
		n += s.Dim[x]
	}
	return at, n
}

// kernel returns a basis of the vectors v in F_p^n with row * v = 0 for all rows. It changes the rows.
func kernel(rows [][]int, n, p int) [][]int {
	pivot := make([]int, n) // the row with the pivot in this column, or -1
	r := 0
	for c := range n {
		pivot[c] = -1
		i := r
		for i < len(rows) && mod(rows[i][c], p) == 0 {
			i++
		}
		if i == len(rows) {
			continue
		}
		rows[r], rows[i] = rows[i], rows[r]
		q := inverse(rows[r][c], p)
		for j := range rows[r] {
			rows[r][j] = mod(rows[r][j]*q, p)
		}
		for i := range rows {
			if f := rows[i][c]; i != r && mod(f, p) != 0 {
				for j := range rows[i] {
					rows[i][j] = mod(rows[i][j]-f*rows[r][j], p)
				}
			}
		}
		pivot[c] = r
		r++
	}
	var basis [][]int
	for c := range n {
		if pivot[c] >= 0 {
			continue
		}
		v := make([]int, n)
		v[c] = 1
		for d := range n {
			if pivot[d] >= 0 {
				v[d] = mod(-rows[pivot[d]][c], p)
			}
		}
		basis = append(basis, v)
	}
	return basis
}

// mod returns the remainder of a modulo p in 0, ..., p-1.
func mod(a, p int) int { return ((a % p) + p) % p }

// inverse returns the inverse of a modulo the prime p.
func inverse(a, p int) int {
	b := 1
	for range p - 2 {
		b = mod(b*a, p)
	}
	return b
}

// Check reports whether the sets Opens[x] are the smallest open sets of a space on which they are all different, and
// whether the restrictions compose.
func (s *Sheaf) Check() error {
	for x, u := range s.Opens {
		if !slices.Contains(u, x) {
			return fmt.Errorf("sheaves: the point %d is not in its open set", x)
		}
		for _, y := range u {
			if y == x {
				continue
			}
			if m := s.Res[[2]int{x, y}]; len(m) != s.Dim[y] {
				return fmt.Errorf("sheaves: no restriction from %d to %d", x, y)
			}
			for _, z := range s.Opens[y] {
				if !slices.Contains(u, z) || (z == x) {
					return fmt.Errorf("sheaves: the open sets of %d and %d do not fit", x, y)
				}
				if z != y && !s.composes(x, y, z) {
					return fmt.Errorf("sheaves: the restrictions from %d by %d to %d do not compose", x, y, z)
				}
			}
		}
	}
	return nil
}

// composes reports whether the restriction from x to z is the one from x to y followed by the one from y to z.
func (s *Sheaf) composes(x, y, z int) bool {
	first, second, direct := s.Res[[2]int{x, y}], s.Res[[2]int{y, z}], s.Res[[2]int{x, z}]
	for i := range second {
		for j := range s.Dim[x] {
			sum := 0
			for l := range first {
				sum += second[i][l] * first[l][j]
			}
			if mod(sum-direct[i][j], s.P) != 0 {
				return false
			}
		}
	}
	return true
}

// OpenSets returns all open sets of the space, each one sorted. They are the unions of the smallest open sets.
func (s *Sheaf) OpenSets() [][]int {
	n := len(s.Opens)
	var out [][]int
	for m := range 1 << n {
		var w []int
		open := true
		for x := range n {
			if m>>x&1 == 0 {
				continue
			}
			w = append(w, x)
			for _, y := range s.Opens[x] {
				open = open && m>>y&1 == 1
			}
		}
		if open {
			out = append(out, w)
		}
	}
	return out
}

// Constant returns the constant sheaf with the value F_p on the space with the smallest open sets opens.
func Constant(opens [][]int, p int) *Sheaf {
	s := &Sheaf{P: p, Opens: opens, Dim: make([]int, len(opens)), Res: map[[2]int][][]int{}}
	for x, u := range opens {
		s.Dim[x] = 1
		for _, y := range u {
			if y != x {
				s.Res[[2]int{x, y}] = [][]int{{1}}
			}
		}
	}
	return s
}

// Arcs returns the sheaf on len(q) closed points 0, 1, ... and two open points d and e, where each smallest open set of
// a closed point x is {x, d, e}. All stalks are F_p. The restrictions are 1 to d and q[x] to e. For q = (1, 1) and
// q = (1, -1) this is the constant sheaf on the circle with four points and its twisted form.
func Arcs(q []int, p int) *Sheaf {
	d, e := len(q), len(q)+1
	var opens [][]int
	for x := range q {
		opens = append(opens, []int{x, d, e})
	}
	s := Constant(append(opens, []int{d}, []int{e}), p)
	for x, c := range q {
		s.Res[[2]int{x, e}] = [][]int{{mod(c, p)}}
	}
	return s
}
