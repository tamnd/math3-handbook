// Package ternary has the programs of G25 Chapter 6. It makes planes from planar ternary rings, from quasifields and
// from spreads, builds the near-field of order q^2, the Hall planes and the Hughes planes for q = 3 and q = 5, reads the
// ternary ring off a plane, searches open figures of Desargues and subplanes of order 2, computes the kernel of a spread,
// and computes with the Cayley-Dickson doubling over the integers and modulo a prime. It uses only the standard library.
package ternary

import (
	"fmt"
	"slices"

	"github.com/tamnd/math3-handbook/examples/G25/desargues"
	"github.com/tamnd/math3-handbook/examples/G25/finiteplanes"
	"github.com/tamnd/math3-handbook/examples/G25/planes"
)

// region ternary

// Ring is a ternary function on the numbers 0, ..., N-1. The number 0 is the zero and the number 1 is the one.
type Ring struct {
	N int
	T func(m, x, b int) int
}

// Planar tests the five rules of def:ndpl-ternary and returns the first rule that fails.
func (r Ring) Planar() error {
	n := r.N
	for a := range n {
		for b := range n {
			if r.T(a, 0, b) != b || r.T(0, a, b) != b {
				return fmt.Errorf("rule 1 fails at %d, %d", a, b)
			}
		}
		if r.T(1, a, 0) != a || r.T(a, 1, 0) != a {
			return fmt.Errorf("rule 2 fails at %d", a)
		}
	}
	for m := range n {
		for x := range n {
			seen := make([]bool, n)
			for b := range n {
				seen[r.T(m, x, b)] = true
			}
			if slices.Contains(seen, false) {
				return fmt.Errorf("rule 3 fails at m = %d, x = %d", m, x)
			}
		}
	}
	for m := range n {
		for m2 := range n {
			if m == m2 {
				continue
			}
			for b := range n {
				for b2 := range n {
					count := 0
					for x := range n {
						if r.T(m, x, b) == r.T(m2, x, b2) {
							count++
						}
					}
					if count != 1 {
						return fmt.Errorf("rule 4 fails at %d, %d, %d, %d", m, b, m2, b2)
					}
				}
			}
		}
	}
	for x := range n {
		for x2 := range n {
			if x == x2 {
				continue
			}
			seen := make([]bool, n*n)
			for m := range n {
				for b := range n {
					seen[r.T(m, x, b)*n+r.T(m, x2, b)] = true
				}
			}
			if slices.Contains(seen, false) {
				return fmt.Errorf("rule 5 fails at x = %d, x' = %d", x, x2)
			}
		}
	}
	return nil
}

// Point returns the number of the point (x, y). The point (m) has the number N*N + m, and the point (inf) has the
// number N*N + N.
func (r Ring) Point(x, y int) int { return x*r.N + y }

// Plane returns the geometry of the proof of thm:ndpl-ternary. Line number m*N + b is [m, b], line number N*N + c is
// [c], and line number N*N + N is the line at infinity.
func (r Ring) Plane() planes.Geometry {
	n := r.N
	g := planes.Geometry{Points: n*n + n + 1}
	for m := range n {
		for b := range n {
			var line []int
			for x := range n {
				line = append(line, r.Point(x, r.T(m, x, b)))
			}
			g.Lines = append(g.Lines, append(line, n*n+m))
		}
	}
	for c := range n {
		var line []int
		for y := range n {
			line = append(line, r.Point(c, y))
		}
		g.Lines = append(g.Lines, append(line, n*n+n))
	}
	var inf []int
	for m := range n + 1 {
		inf = append(inf, n*n+m)
	}
	g.Lines = append(g.Lines, inf)
	for _, line := range g.Lines {
		slices.Sort(line)
	}
	return g
}

// Coordinates reads the ternary ring off a plane with the quadrangle O, X, Y, I, as in the proof of thm:ndpl-ternary.
// The points of OI other than its point at infinity get the numbers 0, 1, ..., with O first and I second. The second
// result gives the point of each pair (x, y), and the third gives the point (m).
func Coordinates(p *desargues.Plane, o, x, y, i int) (Ring, [][]int, []int) {
	inf := p.Join[x][y]
	oi := p.Join[o][i]
	j := p.Meet[oi][inf]
	label := map[int]int{o: 0, i: 1}
	var axis []int
	axis = append(axis, o, i)
	for _, z := range p.Lines[oi] {
		if z != o && z != i && z != j {
			label[z] = len(axis)
			axis = append(axis, z)
		}
	}
	n := len(axis)
	pt := make([][]int, n)
	for a := range n {
		pt[a] = make([]int, n)
		for b := range n {
			pt[a][b] = p.Meet[p.Join[axis[a]][y]][p.Join[axis[b]][x]]
		}
	}
	slope := make([]int, n)
	for _, z := range p.Lines[inf] {
		if z == y {
			continue
		}
		q := p.Meet[p.Join[o][z]][p.Join[i][y]]
		slope[label[p.Meet[p.Join[q][x]][oi]]] = z
	}
	t := make([]int, n*n*n)
	for m := range n {
		for b := range n {
			line := p.Join[slope[m]][pt[0][b]]
			for a := range n {
				q := p.Meet[line][p.Join[axis[a]][y]]
				t[(m*n+a)*n+b] = label[p.Meet[p.Join[q][x]][oi]]
			}
		}
	}
	return Ring{N: n, T: func(m, a, b int) int { return t[(m*n+a)*n+b] }}, pt, slope
}

// Moulton returns T(m, x, b) for Moulton's plane in the coordinates of ex:ndpl-moulton-ternary, where the bends lie on
// the y-axis: m x + b, except for m < 0 and x < 0, where it is 2 m x + b.
func Moulton(m, x, b int) int {
	if m < 0 && x < 0 {
		return 2*m*x + b
	}
	return m*x + b
}

// endregion

// region quasifields

// Quasifield is a quasifield on the elements of a finite field, with the addition of the field and the product
// Mul[a][b] = a o b.
type Quasifield struct {
	F   *finiteplanes.Field
	Mul [][]int
}

// FieldQ returns the field with n elements as a quasifield.
func FieldQ(n int) Quasifield {
	f := finiteplanes.NewField(n)
	return Quasifield{F: f, Mul: f.Mul}
}

// IsSquare tests that a is a square in the field; 0 counts as a square.
func IsSquare(f *finiteplanes.Field, a int) bool { return a == 0 || f.Log[a]%2 == 0 }

// NearField returns the product of prop:ndpl-near-field on the field with q^2 elements, for odd q: a o b = a b if a is
// a square, and a o b = a b^q if not.
func NearField(q int) Quasifield {
	f := finiteplanes.NewField(q * q)
	n := q * q
	mul := make([][]int, n)
	for a := range n {
		mul[a] = make([]int, n)
		for b := range n {
			if IsSquare(f, a) {
				mul[a][b] = f.Mul[a][b]
			} else {
				mul[a][b] = f.Mul[a][f.Pow(b, q)]
			}
		}
	}
	return Quasifield{F: f, Mul: mul}
}

// N returns the number of elements.
func (k Quasifield) N() int { return k.F.Q }

// Ring returns T(m, x, b) = m o x + b.
func (k Quasifield) Ring() Ring {
	return Ring{N: k.N(), T: func(m, x, b int) int { return k.F.Add[k.Mul[m][x]][b] }}
}

// IsQuasifield tests the rules of def:ndpl-quasifield that involve the product.
func (k Quasifield) IsQuasifield() bool {
	n, add := k.N(), k.F.Add
	for a := range n {
		if k.Mul[0][a] != 0 || k.Mul[a][0] != 0 || k.Mul[1][a] != a || k.Mul[a][1] != a {
			return false
		}
		for x := range n {
			for y := range n {
				if k.Mul[a][add[x][y]] != add[k.Mul[a][x]][k.Mul[a][y]] {
					return false
				}
			}
		}
	}
	for a := 1; a < n; a++ {
		seen := make([]bool, n)
		for x := range n {
			seen[k.Mul[x][a]] = true
		}
		if slices.Contains(seen, false) {
			return false
		}
	}
	for m := range n {
		for m2 := range n {
			if m == m2 {
				continue
			}
			seen := make([]bool, n)
			for x := range n {
				seen[k.F.Sub(k.Mul[m][x], k.Mul[m2][x])] = true
			}
			if slices.Contains(seen, false) {
				return false
			}
		}
	}
	return true
}

// Associative tests (a o b) o c = a o (b o c).
func (k Quasifield) Associative() bool {
	n := k.N()
	for a := range n {
		for b := range n {
			for c := range n {
				if k.Mul[k.Mul[a][b]][c] != k.Mul[a][k.Mul[b][c]] {
					return false
				}
			}
		}
	}
	return true
}

// RightDistributive returns a, b, c with (a + b) o c != a o c + b o c, if there are such elements.
func (k Quasifield) RightDistributive() (a, b, c int, ok bool) {
	n, add := k.N(), k.F.Add
	for a := range n {
		for b := range n {
			for c := range n {
				if k.Mul[add[a][b]][c] != add[k.Mul[a][c]][k.Mul[b][c]] {
					return a, b, c, false
				}
			}
		}
	}
	return 0, 0, 0, true
}

// GaussI returns the element i of the field with 9 elements with i^2 = -1. The element a + b i is then
// Add[a][Mul[b][i]], for a, b in {0, 1, 2}.
func GaussI(f *finiteplanes.Field) int {
	for i := range f.Q {
		if f.Mul[i][i] == f.Neg[1] {
			return i
		}
	}
	return -1
}

// endregion

// region spreads

// Spread is a set of subgroups of V = F^2 for a finite field F with Q elements. The vector (x, y) has the number x*Q + y,
// and each member is a sorted list of vectors.
type Spread struct {
	F       *finiteplanes.Field
	Members [][]int
}

// Vec returns the number of the vector (x, y).
func (s Spread) Vec(x, y int) int { return x*s.F.Q + y }

// graph returns the member {(x, f(x))}.
func (s Spread) graph(f func(x int) int) []int {
	var m []int
	for x := range s.F.Q {
		m = append(m, s.Vec(x, f(x)))
	}
	slices.Sort(m)
	return m
}

// yaxis returns the member x = 0.
func (s Spread) yaxis() []int {
	var m []int
	for y := range s.F.Q {
		m = append(m, s.Vec(0, y))
	}
	return m
}

// QuasifieldSpread returns the members x = 0 and y = m o x of a quasifield, as in the proof of thm:ndpl-spread.
func QuasifieldSpread(k Quasifield) Spread {
	s := Spread{F: k.F}
	s.Members = append(s.Members, s.yaxis())
	for m := range k.N() {
		s.Members = append(s.Members, s.graph(func(x int) int { return k.Mul[m][x] }))
	}
	return s
}

// HallSpread returns the spread of thm:ndpl-hall over the field with q^2 elements: x = 0, y = m x for m^(q+1) != 1, and
// y = m x^q for m^(q+1) = 1.
func HallSpread(q int) Spread {
	f := finiteplanes.NewField(q * q)
	s := Spread{F: f}
	s.Members = append(s.Members, s.yaxis())
	for m := range f.Q {
		if f.Pow(m, q+1) == 1 {
			s.Members = append(s.Members, s.graph(func(x int) int { return f.Mul[m][f.Pow(x, q)] }))
		} else {
			s.Members = append(s.Members, s.graph(func(x int) int { return f.Mul[m][x] }))
		}
	}
	return s
}

// IsSpread tests that each member is a subgroup with Q elements and that each nonzero vector is in exactly one member.
func (s Spread) IsSpread() bool {
	q := s.F.Q
	count := make([]int, q*q)
	for _, m := range s.Members {
		if len(m) != q {
			return false
		}
		for _, u := range m {
			for _, v := range m {
				if _, ok := slices.BinarySearch(m, s.add(u, v)); !ok {
					return false
				}
			}
			count[u]++
		}
	}
	for v := 1; v < q*q; v++ {
		if count[v] != 1 {
			return false
		}
	}
	return true
}

func (s Spread) add(u, v int) int {
	q := s.F.Q
	return s.F.Add[u/q][v/q]*q + s.F.Add[u%q][v%q]
}

// Plane returns the completion of the affine plane of the spread. The vectors are the points 0, ..., Q*Q-1, and member
// number i gives the point Q*Q + i at infinity.
func (s Spread) Plane() planes.Geometry {
	q := s.F.Q
	g := planes.Geometry{Points: q*q + len(s.Members)}
	var inf []int
	for i, m := range s.Members {
		seen := make([]bool, q*q)
		for v := range q * q {
			if seen[v] {
				continue
			}
			var line []int
			for _, u := range m {
				w := s.add(v, u)
				seen[w] = true
				line = append(line, w)
			}
			line = append(line, q*q+i)
			slices.Sort(line)
			g.Lines = append(g.Lines, line)
		}
		inf = append(inf, q*q+i)
	}
	g.Lines = append(g.Lines, inf)
	return g
}

// Map returns the members f(S) for a map f of the vectors.
func (s Spread) Map(f func(v int) int) Spread {
	t := Spread{F: s.F}
	for _, m := range s.Members {
		var n []int
		for _, v := range m {
			n = append(n, f(v))
		}
		slices.Sort(n)
		t.Members = append(t.Members, n)
	}
	return t
}

// Same tests that two spreads have the same members.
func (s Spread) Same(t Spread) bool {
	key := func(s Spread) []string {
		var k []string
		for _, m := range s.Members {
			k = append(k, fmt.Sprint(m))
		}
		slices.Sort(k)
		return k
	}
	return slices.Equal(key(s), key(t))
}

// coords returns the coordinates of a vector over the prime field.
func (s Spread) coords(v int) []int {
	p, q := s.F.P, s.F.Q
	var c []int
	for _, z := range []int{v / q, v % q} {
		for e := 1; e < q; e *= p {
			c = append(c, z/e%p)
		}
	}
	return c
}

// KernelSize returns the number of additive maps of V that map each member into itself: the kernel of the translation
// plane, by thm:ndpl-spread. Additive maps are linear over the prime field, so this solves a linear system.
func (s Spread) KernelSize() int {
	p := s.F.P
	d := len(s.coords(0))
	var rows [][]int
	for _, m := range s.Members {
		basis := spanBasis(s, m)
		ann := annihilator(basis, d, p)
		// For each basis vector b and each functional a, sum_{i,j} a_i M_ij b_j = 0.
		for _, b := range basis {
			for _, a := range ann {
				row := make([]int, d*d)
				for i := range d {
					for j := range d {
						row[i*d+j] = a[i] * b[j] % p
					}
				}
				rows = append(rows, row)
			}
		}
	}
	r := rankMod(rows, p)
	size := 1
	for range d*d - r {
		size *= p
	}
	return size
}

// spanBasis returns a basis over the prime field of the subgroup m.
func spanBasis(s Spread, m []int) [][]int {
	var basis [][]int
	for _, v := range m {
		c := s.coords(v)
		if rankMod(append(slices.Clone(basis), c), s.F.P) > len(basis) {
			basis = append(basis, c)
		}
	}
	return basis
}

// annihilator returns a basis of the functionals that vanish on the span of the rows.
func annihilator(basis [][]int, d, p int) [][]int {
	var out [][]int
	// A search: d is at most 4 in our uses, so the p^d functionals are few.
	total := 1
	for range d {
		total *= p
	}
	for n := 1; n < total; n++ {
		a := make([]int, d)
		for i, x := 0, n; i < d; i, x = i+1, x/p {
			a[i] = x % p
		}
		ok := true
		for _, b := range basis {
			s := 0
			for i := range d {
				s += a[i] * b[i]
			}
			if s%p != 0 {
				ok = false
				break
			}
		}
		if ok && rankMod(append(slices.Clone(out), a), p) > len(out) {
			out = append(out, a)
		}
	}
	return out
}

// rankMod returns the rank of a matrix over the field with p elements, for a prime p.
func rankMod(a [][]int, p int) int {
	m := make([][]int, len(a))
	for i := range a {
		m[i] = make([]int, len(a[i]))
		for j, x := range a[i] {
			m[i][j] = ((x % p) + p) % p
		}
	}
	inv := func(x int) int {
		for y := 1; y < p; y++ {
			if x*y%p == 1 {
				return y
			}
		}
		return 0
	}
	r := 0
	for c := 0; len(m) > 0 && c < len(m[0]); c++ {
		piv := -1
		for i := r; i < len(m); i++ {
			if m[i][c] != 0 {
				piv = i
				break
			}
		}
		if piv < 0 {
			continue
		}
		m[r], m[piv] = m[piv], m[r]
		iv := inv(m[r][c])
		for j := range m[r] {
			m[r][j] = m[r][j] * iv % p
		}
		for i := range m {
			if i != r && m[i][c] != 0 {
				f := m[i][c]
				for j := range m[i] {
					m[i][j] = ((m[i][j]-f*m[r][j])%p + p) % p
				}
			}
		}
		r++
	}
	return r
}

// endregion

// region hughes

// Hughes is the Hughes plane of order q^2 of def:ndpl-hughes, for an odd prime q. Pts[i] is a vector of the point i, and
// Lines lists the lines L_t A^k.
type Hughes struct {
	K   Quasifield // the near-field of order q^2
	Q   int
	A   [3][3]int // a matrix over the prime field whose powers act regularly on the points of P^2(F_q)
	Pts [][3]int
	idx map[[3]int]int
	planes.Geometry
	T []int // T[j] is the number t of line j: 1 for the lines of the subplane, t outside F_q for the others
	E []int // E[j] is the exponent k of line j
}

// key returns the smallest vector k o v, which stands for the point of v.
func (h *Hughes) key(v [3]int) [3]int {
	best := v
	for k := 1; k < h.K.N(); k++ {
		w := [3]int{h.K.Mul[k][v[0]], h.K.Mul[k][v[1]], h.K.Mul[k][v[2]]}
		if slices.Compare(w[:], best[:]) < 0 {
			best = w
		}
	}
	return best
}

// Index returns the number of the point of a nonzero vector.
func (h *Hughes) Index(v [3]int) int { return h.idx[h.key(v)] }

// Apply returns the vector v A, where the entries of A lie in the prime field.
func (h *Hughes) Apply(v [3]int, a [3][3]int) [3]int {
	f := h.K.F
	var w [3]int
	for j := range 3 {
		for i := range 3 {
			w[j] = f.Add[w[j]][f.Mul[a[i][j]%f.Q][v[i]]]
		}
	}
	return w
}

// InSub tests that the point i has a vector with coordinates in F_q.
func (h *Hughes) InSub(i int) bool {
	v := h.Pts[i]
	for k := 1; k < h.K.N(); k++ {
		ok := true
		for _, c := range v {
			if w := h.K.Mul[k][c]; w >= h.Q {
				ok = false
			}
		}
		if ok {
			return true
		}
	}
	return false
}

// NewHughes makes the Hughes plane of order q^2 for an odd prime q. It searches a companion matrix whose powers act as
// one cycle on the q^2 + q + 1 points of the subplane, as in thm:fnpl-singer.
func NewHughes(q int) *Hughes {
	k := NearField(q)
	f := k.F
	n := f.Q
	h := &Hughes{K: k, Q: q, idx: map[[3]int]int{}}
	for a := range n {
		for b := range n {
			for c := range n {
				v := [3]int{a, b, c}
				if v == [3]int{} {
					continue
				}
				if kv := h.key(v); kv == v {
					h.idx[v] = len(h.Pts)
					h.Pts = append(h.Pts, v)
				}
			}
		}
	}
	h.Points = len(h.Pts)
	v := q*q + q + 1
	for c := 0; c < q*q*q; c++ {
		if c%q == 0 {
			continue // the matrix must be invertible
		}
		a := [3][3]int{{0, 0, c % q}, {1, 0, c / q % q}, {0, 1, c / (q * q)}}
		start := h.Index([3]int{1, 0, 0})
		p, length := start, 0
		for length <= v {
			p = h.Index(h.Apply(h.Pts[p], a))
			length++
			if p == start {
				break
			}
		}
		if length == v {
			h.A = a
			break
		}
	}
	// The lines L_t with t = 1 and t outside F_q, moved by the powers of A.
	var ts []int
	ts = append(ts, 1)
	for t := q; t < n; t++ { // the numbers 0, ..., q-1 are the elements of the prime field
		ts = append(ts, t)
	}
	for _, t := range ts {
		var base [][3]int
		for _, p := range h.Pts {
			if f.Add[f.Add[p[0]][k.Mul[p[1]][t]]][p[2]] == 0 {
				base = append(base, p)
			}
		}
		for e := range v {
			var line []int
			for _, p := range base {
				w := p
				for range e {
					w = h.Apply(w, h.A)
				}
				line = append(line, h.Index(w))
			}
			slices.Sort(line)
			h.Lines = append(h.Lines, line)
			h.T = append(h.T, t)
			h.E = append(h.E, e)
		}
	}
	return h
}

// SLines returns the lines of the subplane and the sets S(P, X) = {a o p + b o x} of the proof of thm:ndpl-hughes, for
// each point P of the subplane and each point X off it, without repeats.
func (h *Hughes) SLines() [][]int {
	f, k := h.K.F, h.K
	seen := map[string]bool{}
	var out [][]int
	var sub [][3]int
	for a := range h.Q {
		for b := range h.Q {
			for c := range h.Q {
				v := [3]int{a, b, c}
				if v != [3]int{} && firstOne(v) {
					sub = append(sub, v)
				}
			}
		}
	}
	for _, p := range sub {
		for x := range h.Pts {
			if h.InSub(x) {
				continue
			}
			xv := h.Pts[x]
			set := map[int]bool{}
			for al := range f.Q {
				for be := range f.Q {
					if al == 0 && be == 0 {
						continue
					}
					var w [3]int
					for i := range 3 {
						w[i] = f.Add[k.Mul[al][p[i]]][k.Mul[be][xv[i]]]
					}
					set[h.Index(w)] = true
				}
			}
			var line []int
			for y := range set {
				line = append(line, y)
			}
			slices.Sort(line)
			if key := fmt.Sprint(line); !seen[key] {
				seen[key] = true
				out = append(out, line)
			}
		}
	}
	return out
}

// firstOne tests that the first nonzero coordinate is 1.
func firstOne(v [3]int) bool {
	for _, c := range v {
		if c != 0 {
			return c == 1
		}
	}
	return false
}

// endregion

// region search

// OpenFigure returns a pair of triangles in perspective from a point for which the points X, Y, Z of eq:dsrg-meets are
// not on one line, if there is one. The search visits the centres in the order of their numbers.
func OpenFigure(p *desargues.Plane) (desargues.Figure, bool) {
	for f := range p.Figures {
		if !p.Collinear(p.Meets(f)) {
			return f, true
		}
	}
	return desargues.Figure{}, false
}

// FanoCount returns the number of subplanes of order 2: the quadrangles whose three diagonal points lie on one line,
// divided by the 168 ordered quadrangles of the Fano plane.
func FanoCount(p *desargues.Plane) int {
	n := p.Points
	count := 0
	for a := range n {
		for b := range n {
			if b == a {
				continue
			}
			for c := range n {
				if c == a || c == b || p.Collinear(a, b, c) {
					continue
				}
				for d := range n {
					if d == a || d == b || d == c || p.Collinear(a, b, d) || p.Collinear(a, c, d) || p.Collinear(b, c, d) {
						continue
					}
					if p.Collinear(p.Cross(a, b, c, d), p.Cross(a, c, b, d), p.Cross(a, d, b, c)) {
						count++
					}
				}
			}
		}
	}
	return count / 168
}

// endregion

// region isomorphisms

// Isomorphism searches a map of the points of g onto the points of h that maps lines onto lines, for two projective
// planes of the same order. It takes a quadrangle of g that generates g and tries each ordered quadrangle of h as its
// image. The result lists the image of each point.
func Isomorphism(g, h planes.Geometry) ([]int, bool) {
	a, b := desargues.New(g), desargues.New(h)
	n := g.Points
	// ops: joins of points and meets of lines, in the order in which a closure meets them.
	var quad [4]int
	var ops []step
	found := false
	for q0 := 0; q0 < n && !found; q0++ {
		for q1 := q0 + 1; q1 < n && !found; q1++ {
			for q2 := q1 + 1; q2 < n && !found; q2++ {
				if a.Collinear(q0, q1, q2) {
					continue
				}
				for q3 := q2 + 1; q3 < n && !found; q3++ {
					if a.Collinear(q0, q1, q3) || a.Collinear(q0, q2, q3) || a.Collinear(q1, q2, q3) {
						continue
					}
					quad = [4]int{q0, q1, q2, q3}
					ops = closure(a, quad)
					pts := 0
					for _, o := range ops {
						if !o.line {
							pts++
						}
					}
					found = pts == n*(n-1)/2
				}
			}
		}
	}
	if !found {
		return nil, false
	}
	pimg := make([]int, n)
	limg := make([]int, len(g.Lines))
	pused := make([]int, n)
	lused := make([]int, len(g.Lines))
	stamp := 0
	try := func(c [4]int) bool {
		stamp++
		for i := range pimg {
			pimg[i] = -1
		}
		for i := range limg {
			limg[i] = -1
		}
		for k, p := range quad {
			pimg[p] = c[k]
			pused[c[k]] = stamp
		}
		for _, o := range ops {
			if !o.line {
				e := b.Join[pimg[o.i]][pimg[o.j]]
				if limg[o.e] >= 0 {
					if limg[o.e] != e {
						return false
					}
					continue
				}
				if lused[e] == stamp {
					return false
				}
				limg[o.e], lused[e] = e, stamp
			} else {
				e := b.Meet[limg[o.i]][limg[o.j]]
				if pimg[o.e] >= 0 {
					if pimg[o.e] != e {
						return false
					}
					continue
				}
				if pused[e] == stamp {
					return false
				}
				pimg[o.e], pused[e] = e, stamp
			}
		}
		return true
	}
	for c0 := range n {
		for c1 := range n {
			if c1 == c0 {
				continue
			}
			for c2 := range n {
				if c2 == c0 || c2 == c1 || b.Collinear(c0, c1, c2) {
					continue
				}
				for c3 := range n {
					if c3 == c0 || c3 == c1 || c3 == c2 || b.Collinear(c0, c1, c3) || b.Collinear(c0, c2, c3) || b.Collinear(c1, c2, c3) {
						continue
					}
					if try([4]int{c0, c1, c2, c3}) {
						return slices.Clone(pimg), true
					}
				}
			}
		}
	}
	return nil, false
}

// step is a join of the points i and j, or a meet of the lines i and j if line is true, with the result e.
type step struct {
	line    bool
	i, j, e int
}

// closure lists the joins of pairs of points and the meets of pairs of lines in the order in which the subplane
// generated by the quadrangle grows. A join of two points appears once for each pair of known points.
func closure(p *desargues.Plane, quad [4]int) []step {
	var ops []step
	var pts, lns []int
	hasP := make([]bool, p.Points)
	hasL := make([]bool, len(p.Lines))
	for _, q := range quad {
		pts = append(pts, q)
		hasP[q] = true
	}
	doneP, doneL := 0, 0
	for doneP < len(pts) || doneL < len(lns) {
		for ; doneP < len(pts); doneP++ {
			for k := range doneP {
				e := p.Join[pts[doneP]][pts[k]]
				ops = append(ops, step{false, pts[doneP], pts[k], e})
				if !hasL[e] {
					hasL[e] = true
					lns = append(lns, e)
				}
			}
		}
		for ; doneL < len(lns); doneL++ {
			for k := range doneL {
				e := p.Meet[lns[doneL]][lns[k]]
				ops = append(ops, step{true, lns[doneL], lns[k], e})
				if !hasP[e] {
					hasP[e] = true
					pts = append(pts, e)
				}
			}
		}
	}
	return ops
}

// endregion

// region reguli

// Subspaces2 returns the subgroups of order p^2 of V = F^2 that are closed under the factors of the prime field: the
// subspaces of dimension 2 over F_p, for a field F with p^2 elements.
func (s Spread) Subspaces2() [][]int {
	q, p := s.F.Q, s.F.P
	scale := func(c, v int) int { return s.Vec(s.F.Mul[c][v/q], s.F.Mul[c][v%q]) }
	seen := map[string]bool{}
	var out [][]int
	for u := 1; u < q*q; u++ {
		for v := u + 1; v < q*q; v++ {
			set := map[int]bool{}
			for a := range p {
				for b := range p {
					set[s.add(scale(a, u), scale(b, v))] = true
				}
			}
			if len(set) != p*p {
				continue
			}
			var m []int
			for w := range set {
				m = append(m, w)
			}
			slices.Sort(m)
			if k := fmt.Sprint(m); !seen[k] {
				seen[k] = true
				out = append(out, m)
			}
		}
	}
	return out
}

// Completions returns the spreads that contain the given members and consist of subspaces of dimension 2 over F_p.
func (s Spread) Completions(given [][]int) []Spread {
	q := s.F.Q
	subs := s.Subspaces2()
	covered := make([]bool, q*q)
	for _, m := range given {
		for _, v := range m {
			covered[v] = true
		}
	}
	var out []Spread
	var chosen [][]int
	var rec func()
	rec = func() {
		v := -1
		for w := 1; w < q*q; w++ {
			if !covered[w] {
				v = w
				break
			}
		}
		if v < 0 {
			t := Spread{F: s.F, Members: append(slices.Clone(given), chosen...)}
			out = append(out, t)
			return
		}
		for _, m := range subs {
			if _, ok := slices.BinarySearch(m, v); !ok {
				continue
			}
			free := true
			for _, w := range m {
				if w != 0 && covered[w] {
					free = false
					break
				}
			}
			if !free {
				continue
			}
			for _, w := range m {
				covered[w] = true
			}
			chosen = append(chosen, m)
			rec()
			chosen = chosen[:len(chosen)-1]
			for _, w := range m {
				if w != 0 {
					covered[w] = false
				}
			}
		}
	}
	covered[0] = true
	rec()
	return out
}

// endregion

// region doubling

// Algebra is a Cayley-Dickson algebra over the integers, or over the integers modulo Mod if Mod > 0. An element of the
// doubling number k has 2^k coordinates, and Gamma[k-1] is the number gamma of that doubling, as in thm:ndpl-doubling:
// (a, b)(c, d) = (a c + gamma conj(d) b, d a + b conj(c)).
type Algebra struct {
	Gamma []int64
	Mod   int64
}

func (A Algebra) red(x int64) int64 {
	if A.Mod > 0 {
		x %= A.Mod
		if x < 0 {
			x += A.Mod
		}
	}
	return x
}

func (A Algebra) level(n int) int {
	k := 0
	for 1<<k < n {
		k++
	}
	return k
}

// Add returns x + y.
func (A Algebra) Add(x, y []int64) []int64 {
	z := make([]int64, len(x))
	for i := range x {
		z[i] = A.red(x[i] + y[i])
	}
	return z
}

// Scale returns c x.
func (A Algebra) Scale(c int64, x []int64) []int64 {
	z := make([]int64, len(x))
	for i := range x {
		z[i] = A.red(c * x[i])
	}
	return z
}

// Conj returns the conjugate: (a, b) becomes (conj(a), -b).
func (A Algebra) Conj(x []int64) []int64 {
	if len(x) == 1 {
		return []int64{x[0]}
	}
	h := len(x) / 2
	return append(A.Conj(x[:h]), A.Scale(-1, x[h:])...)
}

// Mul returns the product x y.
func (A Algebra) Mul(x, y []int64) []int64 {
	if len(x) == 1 {
		return []int64{A.red(x[0] * y[0])}
	}
	h := len(x) / 2
	a, b, c, d := x[:h], x[h:], y[:h], y[h:]
	g := A.Gamma[A.level(len(x))-1]
	first := A.Add(A.Mul(a, c), A.Scale(g, A.Mul(A.Conj(d), b)))
	second := A.Add(A.Mul(d, a), A.Mul(b, A.Conj(c)))
	return append(first, second...)
}

// Norm returns N(x) = x conj(x), which is a number.
func (A Algebra) Norm(x []int64) int64 { return A.Mul(x, A.Conj(x))[0] }

// Octonions returns the doubling of the quaternions with gamma = -1, three times from the integers.
func Octonions() Algebra { return Algebra{Gamma: []int64{-1, -1, -1}} }

// M2 is a 2 x 2 matrix (a, b; c, d) modulo a prime, or over the integers if the modulus is 0.
type M2 [4]int64

// Split is the doubling of M2 with the adjugate as conjugation and gamma = 1: the split octonions of Section 8.7.
type Split struct{ Mod int64 }

func (s Split) red(x int64) int64 {
	if s.Mod > 0 {
		x %= s.Mod
		if x < 0 {
			x += s.Mod
		}
	}
	return x
}

func (s Split) mul(x, y M2) M2 {
	return M2{s.red(x[0]*y[0] + x[1]*y[2]), s.red(x[0]*y[1] + x[1]*y[3]), s.red(x[2]*y[0] + x[3]*y[2]), s.red(x[2]*y[1] + x[3]*y[3])}
}

func (s Split) add(x, y M2) M2 {
	return M2{s.red(x[0] + y[0]), s.red(x[1] + y[1]), s.red(x[2] + y[2]), s.red(x[3] + y[3])}
}

// Adj returns the adjugate, the conjugation of M2.
func (s Split) Adj(x M2) M2 { return M2{x[3], s.red(-x[1]), s.red(-x[2]), x[0]} }

// Det returns the determinant, the norm of M2.
func (s Split) Det(x M2) int64 { return s.red(x[0]*x[3] - x[1]*x[2]) }

// MulM returns the product of two matrices.
func (s Split) MulM(x, y M2) M2 { return s.mul(x, y) }

// Mul returns (a, b)(c, d) = (a c + adj(d) b, d a + b adj(c)).
func (s Split) Mul(x, y [2]M2) [2]M2 {
	a, b, c, d := x[0], x[1], y[0], y[1]
	return [2]M2{s.add(s.mul(a, c), s.mul(s.Adj(d), b)), s.add(s.mul(d, a), s.mul(b, s.Adj(c)))}
}

// Norm returns det(a) - det(b).
func (s Split) Norm(x [2]M2) int64 { return s.red(s.Det(x[0]) - s.Det(x[1])) }

// endregion
