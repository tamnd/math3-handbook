// Package polar has the programs of G25 Chapter 7. It makes the polar spaces of the six families of forms over small
// finite fields, counts their points and their maximal singular subspaces, tests the one-or-all axiom, splits the
// maximal subspaces of a hyperbolic quadric into two families, and checks the correspondence between the lines of
// P^3(F_q) and the points of the Klein quadric.
package polar

import (
	"fmt"
	"slices"
)

// Field is a finite field with Q elements, where Q = P or Q = P*P for a prime P. The elements are the numbers
// 0, ..., Q-1. If Q = P*P, the number a + P*b stands for a + b*t, where t is a root of a fixed irreducible polynomial.
type Field struct {
	Q, P     int
	add, mul [][]int
	neg, inv []int
}

// square gives c0 and c1 with t*t = c0 + c1*t for the fields with P*P elements.
var square = map[int][2]int{4: {1, 1}, 9: {2, 0}}

// NewField makes the field with q elements, for q = 2, 3, 4, 5, 7, 9.
func NewField(q int) Field {
	p := q
	c, ok := square[q]
	if ok {
		p = isqrt(q)
	} else if !slices.Contains([]int{2, 3, 5, 7}, q) {
		panic(fmt.Sprintf("polar: no field with %d elements here", q))
	}
	f := Field{Q: q, P: p, add: grid(q, q), mul: grid(q, q), neg: make([]int, q), inv: make([]int, q)}
	for x := range q {
		for y := range q {
			a, b, u, v := x%p, x/p, y%p, y/p
			f.add[x][y] = (a+u)%p + p*((b+v)%p)
			// (a + b t)(u + v t) = au + bv c0 + (av + bu + bv c1) t
			f.mul[x][y] = (a*u+b*v*c[0])%p + p*((a*v+b*u+b*v*c[1])%p)
		}
	}
	for x := range q {
		for y := range q {
			if f.add[x][y] == 0 {
				f.neg[x] = y
			}
			if f.mul[x][y] == 1 {
				f.inv[x] = y
			}
		}
	}
	return f
}

func grid(n, m int) [][]int {
	t := make([][]int, n)
	for i := range t {
		t[i] = make([]int, m)
	}
	return t
}

func isqrt(n int) int {
	r := 0
	for (r+1)*(r+1) <= n {
		r++
	}
	return r
}

// Add, Mul, Neg and Inv are the operations of the field.
func (f Field) Add(x, y int) int { return f.add[x][y] }
func (f Field) Mul(x, y int) int { return f.mul[x][y] }
func (f Field) Neg(x int) int    { return f.neg[x] }
func (f Field) Inv(x int) int    { return f.inv[x] }

// Sigma is the map x -> x^r, where r*r = Q. It is the automorphism of order 2 of a field with a square number of
// elements.
func (f Field) Sigma(x int) int {
	y := 1
	for range isqrt(f.Q) {
		y = f.Mul(y, x)
	}
	return y
}

// Kind names the six families of forms over a finite field.
type Kind int

const (
	Alternating   Kind = iota // alternating form on F^(2n), e = 1
	Hyperbolic                // quadratic form on F^(2n), e = 0
	Parabolic                 // quadratic form on F^(2n+1), e = 1
	Elliptic                  // quadratic form on F^(2n+2), e = 2
	HermitianEven             // Hermitian form on F^(2n), e = 1/2
	HermitianOdd              // Hermitian form on F^(2n+1), e = 3/2
)

// twiceE is 2e for each family.
var twiceE = map[Kind]int{Alternating: 2, Hyperbolic: 0, Parabolic: 2, Elliptic: 4, HermitianEven: 1, HermitianOdd: 3}

// Form is a form on F^M. For a quadratic form, Q(x) is the sum of c[i][j] x_i x_j over i <= j. For an alternating
// form, B(x, y) is the sum of c[i][j] x_i y_j. A Hermitian form is the sum of Sigma(x_i) y_i.
type Form struct {
	F    Field
	M    int
	Kind Kind
	c    [][]int
}

// New makes the form of rank n of the family kind over the field with q elements.
func New(kind Kind, n, q int) Form {
	f := NewField(q)
	m := map[Kind]int{Alternating: 2 * n, Hyperbolic: 2 * n, Parabolic: 2*n + 1, Elliptic: 2*n + 2,
		HermitianEven: 2 * n, HermitianOdd: 2*n + 1}[kind]
	g := Form{F: f, M: m, Kind: kind, c: grid(m, m)}
	switch kind {
	case Alternating:
		for i := range n {
			g.c[2*i][2*i+1], g.c[2*i+1][2*i] = 1, f.Neg(1)
		}
	case Hyperbolic, Parabolic, Elliptic:
		for i := range n {
			g.c[2*i][2*i+1] = 1
		}
		if kind == Parabolic {
			g.c[2*n][2*n] = 1
		}
		if kind == Elliptic {
			// x^2 + b x y + d y^2 with t^2 + b t + d irreducible
			b, d := irreducible(f)
			g.c[2*n][2*n], g.c[2*n][2*n+1], g.c[2*n+1][2*n+1] = 1, b, d
		}
	default:
		if isqrt(q)*isqrt(q) != q {
			panic("polar: a Hermitian form needs a square number of elements")
		}
	}
	return g
}

// Quadratic makes the quadratic form with the coefficients c[i][j], i <= j.
func Quadratic(f Field, c [][]int) Form {
	return Form{F: f, M: len(c), Kind: Hyperbolic, c: c}
}

// irreducible returns b and d such that t^2 + b t + d has no root in f.
func irreducible(f Field) (int, int) {
	for b := range f.Q {
		for d := 1; d < f.Q; d++ {
			root := false
			for t := range f.Q {
				if f.Add(f.Add(f.Mul(t, t), f.Mul(b, t)), d) == 0 {
					root = true
				}
			}
			if !root {
				return b, d
			}
		}
	}
	panic("polar: no irreducible quadratic")
}

// region singular
// Q is the quadratic form; it is defined for the quadratic families only.
func (g Form) Q(x []int) int {
	s := 0
	for i := range g.M {
		for j := i; j < g.M; j++ {
			s = g.F.Add(s, g.F.Mul(g.c[i][j], g.F.Mul(x[i], x[j])))
		}
	}
	return s
}

// B is the form in two variables: the form itself, or B(x, y) = Q(x+y) - Q(x) - Q(y) for a quadratic form.
func (g Form) B(x, y []int) int {
	f, s := g.F, 0
	switch g.Kind {
	case Alternating:
		for i := range g.M {
			for j := range g.M {
				s = f.Add(s, f.Mul(g.c[i][j], f.Mul(x[i], y[j])))
			}
		}
	case HermitianEven, HermitianOdd:
		for i := range g.M {
			s = f.Add(s, f.Mul(f.Sigma(x[i]), y[i]))
		}
	default:
		for i := range g.M {
			for j := i; j < g.M; j++ {
				s = f.Add(s, f.Mul(g.c[i][j], f.Add(f.Mul(x[i], y[j]), f.Mul(x[j], y[i]))))
			}
		}
	}
	return s
}

// Singular says that the vector x spans a singular point: Q(x) = 0 for a quadratic form, B(x, x) = 0 otherwise.
func (g Form) Singular(x []int) bool {
	switch g.Kind {
	case Alternating, HermitianEven, HermitianOdd:
		return g.B(x, x) == 0
	}
	return g.Q(x) == 0
}

// endregion

// Geometry is a set of points 0, ..., Points-1 with lines; each line is the sorted list of its points.
type Geometry struct {
	Points int
	Lines  [][]int
}

// region oneorall
// Axioms returns nil if g is a polar space in the sense of the chapter: each line has at least three points, two
// points lie on at most one line, a point p off a line L is collinear with one point or with all points of L, and
// no point is collinear with all points.
func Axioms(g Geometry) error {
	col := make([][]bool, g.Points)
	for p := range col {
		col[p] = make([]bool, g.Points)
		col[p][p] = true
	}
	for _, l := range g.Lines {
		if len(l) < 3 {
			return fmt.Errorf("a line with %d points", len(l))
		}
		for _, a := range l {
			for _, b := range l {
				if a != b && col[a][b] {
					return fmt.Errorf("the points %d and %d lie on two lines", a, b)
				}
			}
		}
		for _, a := range l {
			for _, b := range l {
				col[a][b] = true
			}
		}
	}
	for i, l := range g.Lines {
		for p := range g.Points {
			if slices.Contains(l, p) {
				continue
			}
			k := 0
			for _, a := range l {
				if col[p][a] {
					k++
				}
			}
			if k != 1 && k != len(l) {
				return fmt.Errorf("the point %d is collinear with %d points of line %d", p, k, i)
			}
		}
	}
	for p := range g.Points {
		if !slices.Contains(col[p], false) {
			return fmt.Errorf("the point %d is collinear with all points", p)
		}
	}
	return nil
}

// endregion

// Space is the polar space of a form: its singular points, with the totally singular subspaces found so far.
type Space struct {
	Form   Form
	Points [][]int // the singular points, as vectors whose first nonzero coordinate is 1
	code   map[int]int
	piv    []int     // the place of the first nonzero coordinate of each point
	perp   [][]bool  // perp[a][b] says that B(a, b) = 0
	nbr    [][]int   // the points b != a with perp[a][b]
	levels [][][]int // levels[k] lists the totally singular subspaces of dimension k
}

// Make finds the singular points of g and the relation B(a, b) = 0 between them.
func Make(g Form) *Space {
	s := &Space{Form: g, code: map[int]int{}}
	x := make([]int, g.M)
	for {
		i := len(x) - 1
		for i >= 0 && x[i] == g.F.Q-1 {
			x[i] = 0
			i--
		}
		if i < 0 {
			break
		}
		x[i]++
		if lead(x) == 1 && g.Singular(x) {
			s.code[s.Code(x)] = len(s.Points)
			s.Points = append(s.Points, slices.Clone(x))
		}
	}
	n := len(s.Points)
	s.perp, s.nbr, s.piv = make([][]bool, n), make([][]int, n), make([]int, n)
	for a := range n {
		s.perp[a] = make([]bool, n)
		s.piv[a] = slices.IndexFunc(s.Points[a], func(v int) bool { return v != 0 })
	}
	left, right := g.gram(s.Points)
	for a := range n {
		for b := a; b < n; b++ {
			d := 0
			for i := range g.M {
				d = g.F.Add(d, g.F.Mul(left[a][i], right[b][i]))
			}
			if d == 0 {
				s.perp[a][b], s.perp[b][a] = true, true
				if a != b {
					s.nbr[a] = append(s.nbr[a], b)
					s.nbr[b] = append(s.nbr[b], a)
				}
			}
		}
	}
	return s
}

// gram returns vectors with B(x, y) = sum of left(x)_i right(y)_i for the given vectors; it gives the same values
// as B, with fewer steps.
func (g Form) gram(vecs [][]int) (left, right [][]int) {
	f := g.F
	for _, x := range vecs {
		l, r := slices.Clone(x), make([]int, g.M)
		switch g.Kind {
		case HermitianEven, HermitianOdd:
			for i := range l {
				l[i] = f.Sigma(x[i])
			}
			copy(r, x)
		case Alternating:
			for i := range g.M {
				for j := range g.M {
					r[i] = f.Add(r[i], f.Mul(g.c[i][j], x[j]))
				}
			}
		default:
			for i := range g.M {
				for j := range g.M {
					r[i] = f.Add(r[i], f.Mul(f.Add(g.c[i][j], g.c[j][i]), x[j]))
				}
			}
		}
		left, right = append(left, l), append(right, r)
	}
	return left, right
}

// lead is the first nonzero coordinate of x, or 0.
func lead(x []int) int {
	for _, v := range x {
		if v != 0 {
			return v
		}
	}
	return 0
}

// Code is the number of the vector x in base Q.
func (s *Space) Code(x []int) int {
	c := 0
	for i := len(x) - 1; i >= 0; i-- {
		c = c*s.Form.F.Q + x[i]
	}
	return c
}

// Index returns the number of the point spanned by the nonzero vector x, or -1 if the point is not singular.
func (s *Space) Index(x []int) int {
	f := s.Form.F
	k := f.Inv(lead(x))
	y := make([]int, len(x))
	for i := range x {
		y[i] = f.Mul(k, x[i])
	}
	if a, ok := s.code[s.Code(y)]; ok {
		return a
	}
	return -1
}

// Perp says that the points a and b satisfy B(a, b) = 0. For two singular points this means that they are
// collinear.
func (s *Space) Perp(a, b int) bool { return s.perp[a][b] }

// Subspaces lists the totally singular subspaces of vector dimension k >= 1. Each subspace is given by the rows of
// its reduced echelon basis; each row is a singular point, so the subspace is a list of k point numbers. The rows of
// a subspace of dimension k+1 are the rows of a subspace of dimension k and one more row, so each subspace is made
// exactly once.
func (s *Space) Subspaces(k int) [][]int {
	if s.levels == nil {
		one := make([][]int, len(s.Points))
		for a := range one {
			one[a] = []int{a}
		}
		s.levels = [][][]int{nil, one}
	}
	for len(s.levels) <= k {
		var next [][]int
		for _, u := range s.levels[len(s.levels)-1] {
			for _, x := range s.nbr[u[0]] {
				if s.extends(u, x) {
					next = append(next, append(slices.Clone(u), x))
				}
			}
		}
		s.levels = append(s.levels, next)
	}
	return s.levels[k]
}

// extends says that the rows u with the row x form a reduced echelon basis of a totally singular subspace.
func (s *Space) extends(u []int, x int) bool {
	if s.piv[x] <= s.piv[u[len(u)-1]] {
		return false
	}
	for _, r := range u {
		if s.Points[x][s.piv[r]] != 0 || s.Points[r][s.piv[x]] != 0 || !s.perp[r][x] {
			return false
		}
	}
	return true
}

// Rank is the largest vector dimension of a totally singular subspace.
func (s *Space) Rank() int {
	k := 0
	for len(s.Subspaces(k+1)) > 0 {
		k++
	}
	return k
}

// Span lists the points of the subspace spanned by the rows, in increasing order.
func (s *Space) Span(rows []int) []int {
	f, k := s.Form.F, len(rows)
	var pts []int
	a := make([]int, k)
	for {
		i := k - 1
		for i >= 0 && a[i] == f.Q-1 {
			a[i] = 0
			i--
		}
		if i < 0 {
			break
		}
		a[i]++
		if lead(a) != 1 {
			continue
		}
		x := make([]int, s.Form.M)
		for j, r := range rows {
			for t := range x {
				x[t] = f.Add(x[t], f.Mul(a[j], s.Points[r][t]))
			}
		}
		pts = append(pts, s.Index(x))
	}
	slices.Sort(pts)
	return pts
}

// Geometry returns the singular points and the totally singular lines.
func (s *Space) Geometry() Geometry {
	var lines [][]int
	for _, u := range s.Subspaces(2) {
		lines = append(lines, s.Span(u))
	}
	return Geometry{Points: len(s.Points), Lines: lines}
}

// Maximal lists the point sets of the totally singular subspaces of the largest dimension.
func (s *Space) Maximal() [][]int {
	var m [][]int
	for _, u := range s.Subspaces(s.Rank()) {
		m = append(m, s.Span(u))
	}
	return m
}

// region residue
// Residue returns the geometry whose points are the lines through the point p and whose lines are the singular
// planes through p; a line is on a plane if it lies in it.
func (s *Space) Residue(p int) Geometry {
	var lines [][]int
	for _, u := range s.Subspaces(2) {
		if l := s.Span(u); slices.Contains(l, p) {
			lines = append(lines, l)
		}
	}
	var res Geometry
	res.Points = len(lines)
	for _, u := range s.Subspaces(3) {
		e := s.Span(u)
		if !slices.Contains(e, p) {
			continue
		}
		var on []int
		for i, l := range lines {
			if sub(l, e) {
				on = append(on, i)
			}
		}
		res.Lines = append(res.Lines, on)
	}
	return res
}

// endregion

// sub says that the sorted list a is a part of the sorted list b.
func sub(a, b []int) bool {
	for _, x := range a {
		if _, ok := slices.BinarySearch(b, x); !ok {
			return false
		}
	}
	return true
}

// common is the number of elements of two sorted lists in common.
func common(a, b []int) int {
	k := 0
	for _, x := range a {
		if _, ok := slices.BinarySearch(b, x); ok {
			k++
		}
	}
	return k
}

// Dim is the vector dimension of a subspace with k points over a field with q elements.
func Dim(k, q int) int {
	d, size := 0, 0
	for size < k {
		size = size*q + 1
		d++
	}
	if size != k {
		panic("polar: not the number of points of a subspace")
	}
	return d
}

// region families
// Families splits the maximal subspaces m of a polar space of rank n over a field with q elements: class[i] is the
// parity of n - dim(m[0] ∩ m[i]). It returns an error if "n - dim(M ∩ M') is even" is not the relation "same class".
func Families(m [][]int, n, q int) ([]int, error) {
	class := make([]int, len(m))
	for i := range m {
		class[i] = (n - Dim(common(m[0], m[i]), q)) % 2
	}
	for i := range m {
		for j := range m {
			if ((n-Dim(common(m[i], m[j]), q))%2 == 0) != (class[i] == class[j]) {
				return nil, fmt.Errorf("the subspaces %d and %d break the rule", i, j)
			}
		}
	}
	return class, nil
}

// endregion

// Points is the number of points of the polar space of rank n of the family kind over F_q,
// (q^n - 1)(q^(n+e-1) + 1)/(q - 1).
func Points(kind Kind, n, q int) int {
	return (power(q, 2*n) - 1) * (power(q, 2*n+twiceE[kind]-2) + 1) / (q - 1)
}

// MaximalCount is the number of maximal singular subspaces, the product of q^(i+e) + 1 over i = 0, ..., n-1.
func MaximalCount(kind Kind, n, q int) int {
	h := 1
	for i := range n {
		h *= power(q, 2*i+twiceE[kind]) + 1
	}
	return h
}

// power returns q^(h/2); if h is odd, q must be a square.
func power(q, h int) int {
	r := q
	if h%2 == 1 {
		r = isqrt(q)
		if r*r != q {
			panic("polar: q is not a square")
		}
	} else {
		h /= 2
	}
	x := 1
	for range h {
		x *= r
	}
	return x
}

// region klein
// Lines returns the lines of P^3(F_q), each as the two rows of its reduced echelon basis.
func Lines(f Field) [][2][]int {
	var lines [][2][]int
	for _, piv := range [][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}} {
		// the free places: after the pivot of the row, and not the pivot of the other row
		var free [][2]int
		for r := range 2 {
			for c := piv[r] + 1; c < 4; c++ {
				if c != piv[0] && c != piv[1] {
					free = append(free, [2]int{r, c})
				}
			}
		}
		vals := make([]int, len(free))
		for {
			u, v := make([]int, 4), make([]int, 4)
			u[piv[0]], v[piv[1]] = 1, 1
			for i, fc := range free {
				if fc[0] == 0 {
					u[fc[1]] = vals[i]
				} else {
					v[fc[1]] = vals[i]
				}
			}
			lines = append(lines, [2][]int{u, v})
			i := len(vals) - 1
			for i >= 0 && vals[i] == f.Q-1 {
				vals[i] = 0
				i--
			}
			if i < 0 {
				break
			}
			vals[i]++
		}
	}
	return lines
}

// Plucker returns (p12, p13, p14, p23, p24, p34) with pij = u_i v_j - u_j v_i.
func Plucker(f Field, u, v []int) []int {
	var p []int
	for i := range 4 {
		for j := i + 1; j < 4; j++ {
			p = append(p, f.Add(f.Mul(u[i], v[j]), f.Neg(f.Mul(u[j], v[i]))))
		}
	}
	return p
}

// Klein is the quadratic form x12 x34 - x13 x24 + x14 x23 on F^6.
func Klein(f Field) Form {
	c := grid(6, 6)
	c[0][5], c[1][4], c[2][3] = 1, f.Neg(1), 1
	return Quadratic(f, c)
}

// endregion

// Meet says that the lines spanned by u, v and by w, z meet: the four vectors are dependent.
func Meet(f Field, u, v, w, z []int) bool { return Rank(f, u, v, w, z) < 4 }

// On says that the point spanned by p lies on the line spanned by u and v.
func On(f Field, p, u, v []int) bool { return Rank(f, u, v, p) < 3 }

// Rank is the dimension of the span of the vectors.
func Rank(f Field, vecs ...[]int) int {
	rows := make([][]int, len(vecs))
	for i, v := range vecs {
		rows[i] = slices.Clone(v)
	}
	rank := 0
	for c := 0; c < len(rows[0]) && rank < len(rows); c++ {
		r := rank
		for r < len(rows) && rows[r][c] == 0 {
			r++
		}
		if r == len(rows) {
			continue
		}
		rows[rank], rows[r] = rows[r], rows[rank]
		k := f.Inv(rows[rank][c])
		for i := range rows[rank] {
			rows[rank][i] = f.Mul(k, rows[rank][i])
		}
		for s := range rows {
			if s != rank && rows[s][c] != 0 {
				m := rows[s][c]
				for i := range rows[s] {
					rows[s][i] = f.Add(rows[s][i], f.Neg(f.Mul(m, rows[rank][i])))
				}
			}
		}
		rank++
	}
	return rank
}
