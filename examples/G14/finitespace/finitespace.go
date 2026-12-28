// Package finitespace computes the cohomology of a sheaf of vector spaces over F_p on a finite space, by the first step
// of the Godement resolution and dimension shifting.
package finitespace

import "slices"

// This file serves G14, Chapter 1, "Derived functor cohomology of sheaves".

// A Sheaf is a sheaf of vector spaces over the field with P elements on a finite space with the points 0, ..., n-1.
// Opens[x] lists the smallest open set around x, with x in it, and different points have different sets. The order of
// the space is y <= x when y is in Opens[x], so the restrictions go down. The stalk at x is F_P^Dim[x]. For y != x in
// Opens[x] the matrix Res[{x, y}], with Dim[y] rows and Dim[x] columns, is the restriction from x to y. A missing
// matrix is the matrix 0.
type Sheaf struct {
	P     int
	Opens [][]int
	Dim   []int
	Res   map[[2]int][][]int
}

// Cohomology returns the dimensions of H^0, H^1, ..., H^top of the sheaf.
func (s *Sheaf) Cohomology(top int) []int {
	// region cohomology
	h := make([]int, top+1)
	h[0] = s.Sections()
	if top == 0 {
		return h
	}
	next := s.Next()
	stalks := 0 // the dimension of the sections of C^0(F), the product of all stalks
	for _, d := range s.Dim {
		stalks += d
	}
	shifted := next.Cohomology(top - 1)
	h[1] = h[0] - stalks + shifted[0]
	copy(h[2:], shifted[1:])
	return h
	// endregion
}

// Next returns the cokernel Z of F -> C^0(F). The stalk of C^0(F) at x is the product of the F_y over y in Opens[x]. The
// map v -> (v_y - r_xy v_x) identifies the stalk of Z with the product of the F_y over y != x in Opens[x].
func (s *Sheaf) Next() *Sheaf {
	// region next
	z := &Sheaf{P: s.P, Opens: s.Opens, Dim: make([]int, len(s.Dim)), Res: map[[2]int][][]int{}}
	at := make([]map[int]int, len(s.Dim)) // at[x][y] is the place of F_y in the stalk of Z at x
	for x, u := range s.Opens {
		at[x] = map[int]int{}
		for _, y := range u {
			if y != x {
				at[x][y] = z.Dim[x]
				z.Dim[x] += s.Dim[y]
			}
		}
	}
	for x, u := range s.Opens {
		for _, y := range u {
			if y == x {
				continue
			}
			m := zero(z.Dim[y], z.Dim[x])
			for w, row := range at[y] { // the part w of the image is v_w - r_yw v_y
				for i := range s.Dim[w] {
					m[row+i][at[x][w]+i] = 1
					for j := range s.Dim[y] {
						m[row+i][at[x][y]+j] = mod(-s.entry(y, w, i, j), s.P)
					}
				}
			}
			z.Res[[2]int{x, y}] = m
		}
	}
	return z
	// endregion
}

// Sections returns the dimension of the space of global sections. These are the vectors in the product of all stalks
// with r_xy v_x = v_y for all y in Opens[x].
func (s *Sheaf) Sections() int {
	at, n := make([]int, len(s.Dim)), 0
	for x, d := range s.Dim {
		at[x] = n
		n += d
	}
	var rows [][]int
	for x, u := range s.Opens {
		for _, y := range u {
			if y == x {
				continue
			}
			for i := range s.Dim[y] {
				row := make([]int, n)
				for j := range s.Dim[x] {
					row[at[x]+j] = mod(s.entry(x, y, i, j), s.P)
				}
				row[at[y]+i] = s.P - 1
				rows = append(rows, row)
			}
		}
	}
	return n - rank(rows, s.P)
}

// Constant returns the constant sheaf F_p on the space with the smallest open sets opens.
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

// ExtensionByZero returns the sheaf with the stalks of s at the points of the open set u, and the stalk 0 outside u.
func (s *Sheaf) ExtensionByZero(u []int) *Sheaf {
	t := &Sheaf{P: s.P, Opens: s.Opens, Dim: slices.Clone(s.Dim), Res: map[[2]int][][]int{}}
	for x := range t.Dim {
		if !slices.Contains(u, x) {
			t.Dim[x] = 0
		}
	}
	for e, m := range s.Res {
		if t.Dim[e[0]] > 0 && t.Dim[e[1]] > 0 {
			t.Res[e] = m
		}
	}
	return t
}

// Sphere returns the smallest open sets of the space with the 2n + 2 points a_0, b_0, ..., a_n, b_n, where a_m is the
// point 2m and b_m is the point 2m + 1. The smallest open set around a_m consists of a_m and all points before a_m.
func Sphere(n int) [][]int {
	opens := make([][]int, 2*n+2)
	for x := range opens {
		for y := range x / 2 * 2 {
			opens[x] = append(opens[x], y)
		}
		opens[x] = append(opens[x], x)
	}
	return opens
}

// Count runs through all sheaves over F_2 on the space with four points Sphere(1) with stalks of dimension at most 1.
// It returns the number of the sheaves for each pair (dim H^0, dim H^1).
func Count() map[[2]int]int {
	// region count
	count := map[[2]int]int{}
	arrows := [][2]int{{2, 0}, {2, 1}, {3, 0}, {3, 1}}
	for stalks := range 1 << 4 {
		for maps := range 1 << 4 {
			s := &Sheaf{P: 2, Opens: Sphere(1), Dim: make([]int, 4), Res: map[[2]int][][]int{}}
			for x := range 4 {
				s.Dim[x] = stalks >> x & 1
			}
			ok := true
			for i, e := range arrows {
				if maps>>i&1 == 1 {
					ok = ok && s.Dim[e[0]] == 1 && s.Dim[e[1]] == 1
					s.Res[e] = [][]int{{1}}
				}
			}
			if ok {
				h := s.Cohomology(2)
				count[[2]int{h[0], h[1]}]++
			}
		}
	}
	return count
	// endregion
}

// entry returns the entry (i, j) of the restriction from x to y.
func (s *Sheaf) entry(x, y, i, j int) int {
	if m, ok := s.Res[[2]int{x, y}]; ok {
		return m[i][j]
	}
	return 0
}

// zero returns the matrix 0 with r rows and c columns.
func zero(r, c int) [][]int {
	m := make([][]int, r)
	for i := range m {
		m[i] = make([]int, c)
	}
	return m
}

// rank returns the rank of the matrix over F_p. It changes the rows.
func rank(rows [][]int, p int) int {
	r := 0
	for c := 0; len(rows) > 0 && c < len(rows[0]); c++ {
		i := r
		for i < len(rows) && rows[i][c] == 0 {
			i++
		}
		if i == len(rows) {
			continue
		}
		rows[r], rows[i] = rows[i], rows[r]
		q := inverse(rows[r][c], p)
		for i := r + 1; i < len(rows); i++ {
			if f := mod(rows[i][c]*q, p); f != 0 {
				for j := range rows[i] {
					rows[i][j] = mod(rows[i][j]-f*rows[r][j], p)
				}
			}
		}
		r++
	}
	return r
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
