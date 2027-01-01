// Package collineations has the programs of G25 Chapter 4. It computes in the finite fields with at most nine elements,
// makes the projective line and the projective plane over such a field, counts the permutations that matrices and
// semilinear maps give, searches for all collineations of small planes, and counts frames, elations, maps that keep
// harmonic quadruples, polarities and the collineations of small affine spaces.
package collineations

import (
	"fmt"
	"slices"
)

// Field is a finite field with Q = P^E elements. An element is a number from 0 to Q-1; its digits in base P are the
// coefficients of a polynomial in a root x of a fixed irreducible polynomial, the lowest coefficient first.
type Field struct {
	Q, P, E  int
	add, mul [][]int
	neg, inv []int
}

// moduli holds a monic irreducible polynomial for each field that is not a prime field, the lowest coefficient first.
var moduli = map[int][]int{
	4: {1, 1, 1},    // x^2 + x + 1 over F_2
	8: {1, 1, 0, 1}, // x^3 + x + 1 over F_2
	9: {1, 0, 1},    // x^2 + 1 over F_3
}

// NewField returns the field with q elements, for q = 2, 3, 4, 5, 7, 8 or 9.
func NewField(q int) (*Field, error) {
	p, e := 0, 0
	switch q {
	case 2, 3, 5, 7:
		p, e = q, 1
	case 4, 8:
		p, e = 2, map[int]int{4: 2, 8: 3}[q]
	case 9:
		p, e = 3, 2
	default:
		return nil, fmt.Errorf("no field with %d elements in this program", q)
	}
	f := &Field{Q: q, P: p, E: e}
	digits := func(a int) []int {
		d := make([]int, e)
		for i := range e {
			d[i] = a % p
			a /= p
		}
		return d
	}
	number := func(d []int) int {
		a := 0
		for i := e - 1; i >= 0; i-- {
			a = a*p + d[i]
		}
		return a
	}
	f.add = make([][]int, q)
	f.mul = make([][]int, q)
	for a := range q {
		f.add[a] = make([]int, q)
		f.mul[a] = make([]int, q)
		da := digits(a)
		for b := range q {
			db := digits(b)
			s := make([]int, e)
			for i := range e {
				s[i] = (da[i] + db[i]) % p
			}
			f.add[a][b] = number(s)
			prod := make([]int, 2*e)
			for i := range e {
				for j := range e {
					prod[i+j] = (prod[i+j] + da[i]*db[j]) % p
				}
			}
			if e > 1 {
				m := moduli[q]
				for k := 2*e - 1; k >= e; k-- {
					c := prod[k]
					if c == 0 {
						continue
					}
					for i := 0; i <= e; i++ {
						prod[k-e+i] = ((prod[k-e+i]-c*m[i])%p + p) % p
					}
				}
			}
			f.mul[a][b] = number(prod[:e])
		}
	}
	f.neg = make([]int, q)
	f.inv = make([]int, q)
	for a := range q {
		for b := range q {
			if f.add[a][b] == 0 {
				f.neg[a] = b
			}
			if f.mul[a][b] == 1 {
				f.inv[a] = b
			}
		}
	}
	// Each nonzero element must have an inverse; this tests that the modulus is irreducible.
	for a := 1; a < q; a++ {
		if f.mul[a][f.inv[a]] != 1 {
			return nil, fmt.Errorf("the table of F_%d is not a field", q)
		}
	}
	return f, nil
}

// Add returns a + b.
func (f *Field) Add(a, b int) int { return f.add[a][b] }

// Sub returns a - b.
func (f *Field) Sub(a, b int) int { return f.add[a][f.neg[b]] }

// Mul returns a b.
func (f *Field) Mul(a, b int) int { return f.mul[a][b] }

// Inv returns the inverse of a nonzero a.
func (f *Field) Inv(a int) int { return f.inv[a] }

// Neg returns -a.
func (f *Field) Neg(a int) int { return f.neg[a] }

// Pow returns a^k for k >= 0.
func (f *Field) Pow(a, k int) int {
	r := 1
	for range k {
		r = f.Mul(r, a)
	}
	return r
}

// Frob returns the image of a under the k-th power of the Frobenius automorphism, the element a^(p^k).
func (f *Field) Frob(a, k int) int {
	for range k {
		a = f.Pow(a, f.P)
	}
	return a
}

// IsSquare tells if a is the square of an element.
func (f *Field) IsSquare(a int) bool {
	for b := range f.Q {
		if f.Mul(b, b) == a {
			return true
		}
	}
	return false
}

// Space is the projective space P(F^N) of the vector space of dimension N over F. A point is a vector whose first
// coordinate that is not 0 is 1.
type Space struct {
	F      *Field
	N      int
	Points [][]int
	index  map[int]int
}

// key returns the number of a vector in base Q.
func (s *Space) key(v []int) int {
	k := 0
	for _, x := range v {
		k = k*s.F.Q + x
	}
	return k
}

// NewSpace returns P(F^n).
func NewSpace(f *Field, n int) *Space {
	s := &Space{F: f, N: n, index: map[int]int{}}
	v := make([]int, n)
	var walk func(i int, lead bool)
	walk = func(i int, lead bool) {
		if i == n {
			if lead {
				s.index[s.key(v)] = len(s.Points)
				s.Points = append(s.Points, slices.Clone(v))
			}
			return
		}
		if lead {
			for x := range f.Q {
				v[i] = x
				walk(i+1, true)
			}
			return
		}
		v[i] = 0
		walk(i+1, false)
		v[i] = 1
		walk(i+1, true)
		v[i] = 0
	}
	walk(0, false)
	return s
}

// Normal returns a copy of the nonzero vector v, scaled so that its first coordinate that is not 0 is 1.
func (s *Space) Normal(v []int) []int {
	w := slices.Clone(v)
	for _, x := range v {
		if x != 0 {
			c := s.F.Inv(x)
			for i := range w {
				w[i] = s.F.Mul(w[i], c)
			}
			return w
		}
	}
	return w
}

// Index returns the number of the point of a nonzero vector.
func (s *Space) Index(v []int) int { return s.index[s.key(s.Normal(v))] }

// Matrix is a square matrix over a field; the vector x goes to the vector A x, a column.
type Matrix [][]int

// Apply returns A x.
func (f *Field) Apply(a Matrix, x []int) []int {
	y := make([]int, len(a))
	for i := range a {
		for j := range x {
			y[i] = f.Add(y[i], f.Mul(a[i][j], x[j]))
		}
	}
	return y
}

// Rank returns the rank of a list of vectors.
func (f *Field) Rank(rows [][]int) int {
	m := make([][]int, len(rows))
	for i := range rows {
		m[i] = slices.Clone(rows[i])
	}
	rank := 0
	for col := 0; len(m) > 0 && col < len(m[0]); col++ {
		piv := -1
		for i := rank; i < len(m); i++ {
			if m[i][col] != 0 {
				piv = i
				break
			}
		}
		if piv < 0 {
			continue
		}
		m[rank], m[piv] = m[piv], m[rank]
		c := f.Inv(m[rank][col])
		for j := range m[rank] {
			m[rank][j] = f.Mul(m[rank][j], c)
		}
		for i := range m {
			if i != rank && m[i][col] != 0 {
				d := m[i][col]
				for j := range m[i] {
					m[i][j] = f.Sub(m[i][j], f.Mul(d, m[rank][j]))
				}
			}
		}
		rank++
	}
	return rank
}

// Det returns the determinant of a square matrix.
func (f *Field) Det(a Matrix) int {
	n := len(a)
	switch n {
	case 1:
		return a[0][0]
	case 2:
		return f.Sub(f.Mul(a[0][0], a[1][1]), f.Mul(a[0][1], a[1][0]))
	}
	d := 0
	for j := range n {
		minor := make(Matrix, n-1)
		for i := 1; i < n; i++ {
			minor[i-1] = append(slices.Clone(a[i][:j]), a[i][j+1:]...)
		}
		t := f.Mul(a[0][j], f.Det(minor))
		if j%2 == 1 {
			t = f.Neg(t)
		}
		d = f.Add(d, t)
	}
	return d
}

// Matrices calls visit with each n by n matrix over f whose determinant is not 0. It stops if visit returns false.
func (f *Field) Matrices(n int, visit func(Matrix) bool) {
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]int, n)
	}
	var walk func(k int) bool
	walk = func(k int) bool {
		if k == n*n {
			if f.Det(a) != 0 {
				return visit(a)
			}
			return true
		}
		for x := range f.Q {
			a[k/n][k%n] = x
			if !walk(k + 1) {
				return false
			}
		}
		a[k/n][k%n] = 0
		return true
	}
	walk(0)
}

// Perm is a permutation of the points of a space: point i goes to point Perm[i].
type Perm []int

// Semilinear returns the permutation of the points that the map x -> A x^(Frobenius^k) gives, where the Frobenius
// automorphism acts on each coordinate. For k = 0 the map is linear.
func (s *Space) Semilinear(a Matrix, k int) Perm {
	p := make(Perm, len(s.Points))
	x := make([]int, s.N)
	for i, v := range s.Points {
		for j := range v {
			x[j] = s.F.Frob(v[j], k)
		}
		p[i] = s.Index(s.F.Apply(a, x))
	}
	return p
}

func permKey(p Perm) string {
	b := make([]byte, len(p))
	for i, x := range p {
		b[i] = byte(x)
	}
	return string(b)
}

// LinearPerms returns the set of the permutations of the points that invertible matrices give: the group PGL.
func (s *Space) LinearPerms() map[string]Perm {
	out := map[string]Perm{}
	s.F.Matrices(s.N, func(a Matrix) bool {
		p := s.Semilinear(a, 0)
		out[permKey(p)] = p
		return true
	})
	return out
}

// SemilinearPerms returns the set of the permutations that invertible semilinear maps give: the group PGammaL.
func (s *Space) SemilinearPerms() map[string]Perm {
	out := map[string]Perm{}
	s.F.Matrices(s.N, func(a Matrix) bool {
		for k := range s.F.E {
			p := s.Semilinear(a, k)
			out[permKey(p)] = p
		}
		return true
	})
	return out
}

// SpecialPerms returns the set of the permutations that the matrices of determinant 1 give: the image of SL.
func (s *Space) SpecialPerms() map[string]Perm {
	out := map[string]Perm{}
	s.F.Matrices(s.N, func(a Matrix) bool {
		if s.F.Det(a) == 1 {
			p := s.Semilinear(a, 0)
			out[permKey(p)] = p
		}
		return true
	})
	return out
}

// Contains tells if a set of permutations contains p.
func Contains(set map[string]Perm, p Perm) bool {
	_, ok := set[permKey(p)]
	return ok
}

// Geometry is a set of points, numbered from 0 to fewer than 64, with lines. Two points lie on at most one line.
type Geometry struct {
	Points  int
	Lines   []uint64 // the set of the points of each line, as bits
	through [][]int  // the lines through each point
	join    [][]int  // the line through two points, or -1
}

// NewGeometry makes a geometry from the lists of the points of its lines. It needs fewer than 64 points.
func NewGeometry(points int, lines [][]int) Geometry {
	if points >= 64 {
		panic("a geometry of this program has fewer than 64 points")
	}
	g := Geometry{Points: points, through: make([][]int, points), join: make([][]int, points)}
	for a := range points {
		g.join[a] = slices.Repeat([]int{-1}, points)
	}
	for i, l := range lines {
		var m uint64
		for _, a := range l {
			m |= 1 << a
			g.through[a] = append(g.through[a], i)
			for _, b := range l {
				if a != b {
					g.join[a][b] = i
				}
			}
		}
		g.Lines = append(g.Lines, m)
	}
	return g
}

// Plane returns the projective plane P(F^3) as a geometry, with the points of NewSpace(f, 3).
func Plane(f *Field) (*Space, Geometry) {
	s := NewSpace(f, 3)
	var lines [][]int
	for _, u := range s.Points { // u is the row vector of the line u x = 0
		var l []int
		for i, x := range s.Points {
			if dot(f, u, x) == 0 {
				l = append(l, i)
			}
		}
		lines = append(lines, l)
	}
	return s, NewGeometry(len(s.Points), lines)
}

// IsCollineation tells if the permutation p of the points of the plane P(F^3) maps each line onto a line. It works for
// each field of the program, also for planes with 64 points or more.
func (s *Space) IsCollineation(p Perm) bool {
	for _, u := range s.Points {
		var img [][]int
		for i, x := range s.Points {
			if dot(s.F, u, x) == 0 {
				img = append(img, s.Points[p[i]])
			}
		}
		if s.F.Rank(img) != 2 {
			return false
		}
	}
	return true
}

func dot(f *Field, u, x []int) int {
	d := 0
	for i := range u {
		d = f.Add(d, f.Mul(u[i], x[i]))
	}
	return d
}

// AffineSpace returns the affine space F^n as a geometry: the points are the vectors, numbered in base Q, and the lines
// are the sets {a + t v} for v != 0.
func AffineSpace(f *Field, n int) Geometry {
	size := 1
	for range n {
		size *= f.Q
	}
	vec := func(k int) []int {
		v := make([]int, n)
		for i := n - 1; i >= 0; i-- {
			v[i] = k % f.Q
			k /= f.Q
		}
		return v
	}
	num := func(v []int) int {
		k := 0
		for _, x := range v {
			k = k*f.Q + x
		}
		return k
	}
	seen := map[uint64]bool{}
	var lines [][]int
	for a := range size {
		for b := range size {
			if a == b {
				continue
			}
			va, vb := vec(a), vec(b)
			var l []int
			var m uint64
			for t := range f.Q {
				w := make([]int, n)
				for i := range n {
					w[i] = f.Add(va[i], f.Mul(t, f.Sub(vb[i], va[i])))
				}
				k := num(w)
				l = append(l, k)
				m |= 1 << k
			}
			if !seen[m] {
				seen[m] = true
				slices.Sort(l)
				lines = append(lines, l)
			}
		}
	}
	return NewGeometry(size, lines)
}

// Collineations calls visit with each bijection of the points that maps the lines onto lines, and returns their number.
// The search gives the images of the points one by one. A new point P may go to Q only if, for each line l that
// already has two points with images, P lies on l exactly when Q lies on the image of l.
func (g Geometry) Collineations(visit func(Perm)) int {
	img := make(Perm, g.Points)
	lineImg := slices.Repeat([]int{-1}, len(g.Lines))
	var used uint64
	count := 0
	var walk func(p int)
	walk = func(p int) {
		if p == g.Points {
			count++
			if visit != nil {
				visit(slices.Clone(img))
			}
			return
		}
		mask := ^used
		if g.Points < 64 {
			mask &= 1<<g.Points - 1
		}
		for l, m := range lineImg {
			if m < 0 {
				continue
			}
			if g.Lines[l]>>p&1 == 1 {
				mask &= g.Lines[m]
			} else {
				mask &^= g.Lines[m]
			}
		}
		for q := 0; q < g.Points; q++ {
			if mask>>q&1 == 0 {
				continue
			}
			img[p] = q
			var set []int
			for _, l := range g.through[p] {
				if lineImg[l] >= 0 {
					continue
				}
				for a := 0; a < p; a++ { // an earlier point of l
					if g.Lines[l]>>a&1 == 1 {
						lineImg[l] = g.join[img[a]][q]
						set = append(set, l)
						break
					}
				}
			}
			used |= 1 << q
			walk(p + 1)
			used &^= 1 << q
			for _, l := range set {
				lineImg[l] = -1
			}
		}
	}
	walk(0)
	return count
}

// OrderGL returns the number of invertible n by n matrices over F_q.
func OrderGL(n, q int) int {
	r, qn := 1, 1
	for range n {
		qn *= q
	}
	qi := 1
	for range n {
		r *= qn - qi
		qi *= q
	}
	return r
}

// OrderPGL returns |PGL_n(q)| = |GL_n(q)| / (q - 1).
func OrderPGL(n, q int) int { return OrderGL(n, q) / (q - 1) }

// OrderPGL2 returns |PGL_n(q)| by the formula q^(n(n-1)/2) (q^2 - 1) (q^3 - 1) ... (q^n - 1) of the chapter.
func OrderPGL2(n, q int) int {
	r := 1
	for range n * (n - 1) / 2 {
		r *= q
	}
	qi := q
	for i := 2; i <= n; i++ {
		qi *= q
		r *= qi - 1
	}
	return r
}

// OrderPGammaL returns |PGammaL_n(q)| = e |PGL_n(q)| for q = p^e.
func OrderPGammaL(n, q int) (int, error) {
	f, err := NewField(q)
	if err != nil {
		return 0, err
	}
	return f.E * OrderPGL(n, q), nil
}

// OrderedFrames returns the number of ordered lists of N + 1 points of P(F^N) such that each N of them are
// independent.
func (s *Space) OrderedFrames() int {
	count := 0
	list := make([]int, 0, s.N+1)
	var walk func()
	walk = func() {
		if len(list) == s.N+1 {
			count++
			return
		}
		for i := range s.Points {
			if slices.Contains(list, i) {
				continue
			}
			list = append(list, i)
			if s.general(list) {
				walk()
			}
			list = list[:len(list)-1]
		}
	}
	walk()
	return count
}

// general tells if each min(N, len) of the points in list are independent.
func (s *Space) general(list []int) bool {
	k := min(s.N, len(list))
	ok := true
	var sub []int
	var choose func(start int)
	choose = func(start int) {
		if !ok {
			return
		}
		if len(sub) == k {
			rows := make([][]int, k)
			for i, j := range sub {
				rows[i] = s.Points[list[j]]
			}
			if s.F.Rank(rows) < k {
				ok = false
			}
			return
		}
		for j := start; j < len(list); j++ {
			sub = append(sub, j)
			choose(j + 1)
			sub = sub[:len(sub)-1]
		}
	}
	choose(0)
	return ok
}

// Elations returns the permutations of the points that the matrices I + u phi give, for a nonzero column u and a
// nonzero row phi with phi u = 0. The identity is not in the list.
func (s *Space) Elations() []Perm {
	seen := map[string]bool{}
	var out []Perm
	n := s.N
	for _, u := range s.Points {
		for _, phi := range s.Points {
			if dot(s.F, phi, u) != 0 {
				continue
			}
			for c := 1; c < s.F.Q; c++ { // the matrix I + c u phi; the points give u and phi up to a factor
				a := make(Matrix, n)
				for i := range n {
					a[i] = make([]int, n)
					for j := range n {
						a[i][j] = s.F.Mul(c, s.F.Mul(u[i], phi[j]))
						if i == j {
							a[i][j] = s.F.Add(a[i][j], 1)
						}
					}
				}
				p := s.Semilinear(a, 0)
				if k := permKey(p); !seen[k] {
					seen[k] = true
					out = append(out, p)
				}
			}
		}
	}
	return out
}

// Generate returns the group of permutations that the given permutations generate.
func Generate(gens []Perm) map[string]Perm {
	if len(gens) == 0 {
		return nil
	}
	id := make(Perm, len(gens[0]))
	for i := range id {
		id[i] = i
	}
	out := map[string]Perm{permKey(id): id}
	queue := []Perm{id}
	for len(queue) > 0 {
		p := queue[0]
		queue = queue[1:]
		for _, g := range gens {
			r := make(Perm, len(p))
			for i := range p {
				r[i] = g[p[i]]
			}
			if k := permKey(r); out[k] == nil {
				out[k] = r
				queue = append(queue, r)
			}
		}
	}
	return out
}

// FixedPoints returns the number of points that p fixes.
func FixedPoints(p Perm) int {
	n := 0
	for i, x := range p {
		if i == x {
			n++
		}
	}
	return n
}

// IsEven tells if the permutation p is even.
func IsEven(p Perm) bool {
	seen := make([]bool, len(p))
	even := true
	for i := range p {
		if seen[i] {
			continue
		}
		length := 0
		for j := i; !seen[j]; j = p[j] {
			seen[j] = true
			length++
		}
		if length%2 == 0 {
			even = !even
		}
	}
	return even
}

// CrossRatio returns the cross ratio (A, B; C, D) = |c a| |d b| / (|c b| |d a|) of four distinct points of the line
// P(F^2), where |x y| = x_1 y_2 - x_2 y_1.
func (s *Space) CrossRatio(a, b, c, d int) int {
	f := s.F
	br := func(x, y int) int {
		u, v := s.Points[x], s.Points[y]
		return f.Sub(f.Mul(u[0], v[1]), f.Mul(u[1], v[0]))
	}
	return f.Mul(f.Mul(br(c, a), br(d, b)), f.Inv(f.Mul(br(c, b), br(d, a))))
}

// Harmonic returns the ordered harmonic quadruples (A, B; C, D) of the line P(F^2): four distinct points with cross
// ratio -1.
func (s *Space) Harmonic() [][4]int {
	var out [][4]int
	n := len(s.Points)
	for a := range n {
		for b := range n {
			for c := range n {
				for d := range n {
					if a == b || a == c || a == d || b == c || b == d || c == d {
						continue
					}
					if s.CrossRatio(a, b, c, d) == s.F.Neg(1) {
						out = append(out, [4]int{a, b, c, d})
					}
				}
			}
		}
	}
	return out
}

// HarmonicPerms returns the number of permutations of the points of the line P(F^2) that map each harmonic quadruple to
// a harmonic quadruple. It tries all permutations, so it suits lines with at most nine points.
func (s *Space) HarmonicPerms() int {
	h := s.Harmonic()
	n := len(s.Points)
	isH := map[[4]int]bool{}
	for _, x := range h {
		isH[x] = true
	}
	p := make(Perm, n)
	for i := range p {
		p[i] = i
	}
	count := 0
	for {
		ok := true
		for _, x := range h {
			if !isH[[4]int{p[x[0]], p[x[1]], p[x[2]], p[x[3]]}] {
				ok = false
				break
			}
		}
		if ok {
			count++
		}
		if !nextPerm(p) {
			return count
		}
	}
}

// nextPerm makes p the next permutation in the order of the dictionary; it returns false after the last one.
func nextPerm(p []int) bool {
	i := len(p) - 2
	for i >= 0 && p[i] >= p[i+1] {
		i--
	}
	if i < 0 {
		return false
	}
	j := len(p) - 1
	for p[j] <= p[i] {
		j--
	}
	p[i], p[j] = p[j], p[i]
	slices.Reverse(p[i+1:])
	return true
}

// Form is the sesquilinear form B(x, y) = sum of sigma(x_i) A_ij y_j, where sigma is the k-th power of the Frobenius
// automorphism.
type Form struct {
	A Matrix
	K int
}

// Value returns B(x, y).
func (s *Space) Value(b Form, x, y []int) int {
	f := s.F
	v := 0
	for i := range x {
		for j := range y {
			v = f.Add(v, f.Mul(f.Mul(f.Frob(x[i], b.K), b.A[i][j]), y[j]))
		}
	}
	return v
}

// Reflexive tells if B(x, y) = 0 exactly when B(y, x) = 0, for all points x and y.
func (s *Space) Reflexive(b Form) bool {
	for _, x := range s.Points {
		for _, y := range s.Points {
			if (s.Value(b, x, y) == 0) != (s.Value(b, y, x) == 0) {
				return false
			}
		}
	}
	return true
}

// Absolute returns the number of points x with B(x, x) = 0, the points on their own polar hyperplane.
func (s *Space) Absolute(b Form) int {
	n := 0
	for _, x := range s.Points {
		if s.Value(b, x, x) == 0 {
			n++
		}
	}
	return n
}

// Polarities returns the number of polarities of a projective plane: bijections alpha from the points to the lines
// such that P lies on alpha(Q) exactly when Q lies on alpha(P). Such a map is a correlation of order 2.
func (g Geometry) Polarities(visit func(Perm)) int {
	n := g.Points
	alpha := make(Perm, n)
	used := make([]bool, len(g.Lines))
	count := 0
	var walk func(p int)
	walk = func(p int) {
		if p == n {
			count++
			if visit != nil {
				visit(slices.Clone(alpha))
			}
			return
		}
		for l := range g.Lines {
			if used[l] {
				continue
			}
			ok := true
			// the pair (p, p) is fine; for an earlier q, p on alpha(q) exactly when q on l
			for q := 0; q < p && ok; q++ {
				if (g.Lines[alpha[q]]>>p&1 == 1) != (g.Lines[l]>>q&1 == 1) {
					ok = false
				}
			}
			if !ok {
				continue
			}
			alpha[p] = l
			used[l] = true
			walk(p + 1)
			used[l] = false
		}
	}
	walk(0)
	return count
}

// SymmetricInvertible returns the number of symmetric n by n matrices over f with a determinant that is not 0.
func (f *Field) SymmetricInvertible(n int) int {
	count := 0
	f.Matrices(n, func(a Matrix) bool {
		for i := range n {
			for j := range i {
				if a[i][j] != a[j][i] {
					return true
				}
			}
		}
		count++
		return true
	})
	return count
}

// Conjugate tells if some h in the group maps the permutation x to y by conjugation: h x h^(-1) = y.
func Conjugate(group map[string]Perm, x, y Perm) bool {
	for _, h := range group {
		ok := true
		for i := range x { // h x h^(-1) sends h(i) to h(x(i))
			if y[h[i]] != h[x[i]] {
				ok = false
				break
			}
		}
		if ok {
			return true
		}
	}
	return false
}
