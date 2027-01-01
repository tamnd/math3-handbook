// Package finiteplanes has the programs of G25 Chapter 5. It makes the planes over the fields with q elements and the
// cyclic planes of difference sets, computes determinants and ranks of incidence matrices, tests the condition of Bruck
// and Ryser, searches planar difference sets and their multipliers, counts arcs, ovals and conics, and counts the words
// of the code of a plane. It uses only the standard library.
package finiteplanes

import (
	"math/big"
	"slices"
)

// region field

// Field is the field with Q = P^k elements. An element is a number below Q whose digits in base P are the coefficients
// of a polynomial in a root of a primitive polynomial. Exp[i] is the power i of a generator of the group of units.
type Field struct {
	Q, P     int
	Add, Mul [][]int
	Neg, Inv []int
	Exp, Log []int
}

// NewField makes the field with q elements. It panics if q is not a prime power.
func NewField(q int) *Field {
	p := 2
	for q%p != 0 {
		p++
	}
	k, r := 0, 1
	for r < q {
		r *= p
		k++
	}
	if r != q {
		panic("not a prime power")
	}
	f := &Field{Q: q, P: p}
	add := func(a, b int) int {
		s, m := 0, 1
		for a > 0 || b > 0 {
			s += ((a%p + b%p) % p) * m
			a, b, m = a/p, b/p, m*p
		}
		return s
	}
	// Search a monic polynomial x^k - c(x) such that x has order q - 1. Multiplication by x shifts the digits.
	times := func(e, c int) int {
		top := e / (q / p)
		e = (e % (q / p)) * p
		for i := 0; i < top; i++ {
			e = add(e, c)
		}
		return e
	}
	for c := 1; c < q; c++ {
		exp := make([]int, 0, q-1)
		e := 1
		for len(exp) < q-1 {
			exp = append(exp, e)
			e = times(e, c)
			if e == 1 {
				break
			}
		}
		if len(exp) == q-1 && e == 1 {
			f.Exp = exp
			break
		}
	}
	f.Log = make([]int, q)
	for i, e := range f.Exp {
		f.Log[e] = i
	}
	f.Add, f.Mul = make([][]int, q), make([][]int, q)
	f.Neg, f.Inv = make([]int, q), make([]int, q)
	for a := 0; a < q; a++ {
		f.Add[a], f.Mul[a] = make([]int, q), make([]int, q)
		for b := 0; b < q; b++ {
			f.Add[a][b] = add(a, b)
			if a != 0 && b != 0 {
				f.Mul[a][b] = f.Exp[(f.Log[a]+f.Log[b])%(q-1)]
			}
			if f.Add[a][b] == 0 {
				f.Neg[a] = b
			}
		}
		if a != 0 {
			f.Inv[a] = f.Exp[(q-1-f.Log[a])%(q-1)]
		}
	}
	return f
}

// Pow returns a^e for e >= 0.
func (f *Field) Pow(a, e int) int {
	if e == 0 {
		return 1
	}
	if a == 0 {
		return 0
	}
	return f.Exp[(f.Log[a]*e)%(f.Q-1)]
}

// Sub returns a - b.
func (f *Field) Sub(a, b int) int { return f.Add[a][f.Neg[b]] }

// endregion

// region matrix

// Plane is a finite projective plane of order N. Its points are 0, ..., V-1, and each line is a sorted list of points.
type Plane struct {
	N     int
	Lines [][]int
}

// V returns the number n^2 + n + 1 of points.
func (pl Plane) V() int { return pl.N*pl.N + pl.N + 1 }

// Matrix returns the incidence matrix: the rows are the lines and the columns are the points.
func (pl Plane) Matrix() [][]int {
	a := make([][]int, len(pl.Lines))
	for i, l := range pl.Lines {
		a[i] = make([]int, pl.V())
		for _, x := range l {
			a[i][x] = 1
		}
	}
	return a
}

// IsPlane tells whether there are V lines with N + 1 points each and any two points are on exactly one line.
func (pl Plane) IsPlane() bool {
	v := pl.V()
	if len(pl.Lines) != v {
		return false
	}
	seen := make([]int, v*v)
	for _, l := range pl.Lines {
		if len(l) != pl.N+1 {
			return false
		}
		for _, x := range l {
			for _, y := range l {
				if x != y {
					seen[x*v+y]++
				}
			}
		}
	}
	for x := 0; x < v; x++ {
		for y := 0; y < v; y++ {
			if x != y && seen[x*v+y] != 1 {
				return false
			}
		}
	}
	return true
}

// Det returns the determinant of an integer matrix by the fraction-free elimination of Bareiss.
func Det(a [][]int) *big.Int {
	n := len(a)
	m := make([][]*big.Int, n)
	for i := range a {
		m[i] = make([]*big.Int, n)
		for j := range a[i] {
			m[i][j] = big.NewInt(int64(a[i][j]))
		}
	}
	sign, prev := 1, big.NewInt(1)
	for k := 0; k < n-1; k++ {
		if m[k][k].Sign() == 0 {
			r := k + 1
			for r < n && m[r][k].Sign() == 0 {
				r++
			}
			if r == n {
				return big.NewInt(0)
			}
			m[k], m[r] = m[r], m[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				t := new(big.Int).Mul(m[i][j], m[k][k])
				t.Sub(t, new(big.Int).Mul(m[i][k], m[k][j]))
				m[i][j] = t.Quo(t, prev)
			}
		}
		prev = m[k][k]
	}
	d := new(big.Int).Set(m[n-1][n-1])
	if sign < 0 {
		d.Neg(d)
	}
	return d
}

// RankMod returns the rank of an integer matrix over the field with p elements, for a prime p.
func RankMod(a [][]int, p int) int {
	m := make([][]int, len(a))
	for i := range a {
		m[i] = make([]int, len(a[i]))
		for j := range a[i] {
			m[i][j] = ((a[i][j] % p) + p) % p
		}
	}
	rank := 0
	for c := 0; c < len(m[0]) && rank < len(m); c++ {
		r := rank
		for r < len(m) && m[r][c] == 0 {
			r++
		}
		if r == len(m) {
			continue
		}
		m[rank], m[r] = m[r], m[rank]
		inv := 1
		for inv*m[rank][c]%p != 1 {
			inv++
		}
		for i := range m {
			if i != rank && m[i][c] != 0 {
				t := m[i][c] * inv % p
				for j := c; j < len(m[i]); j++ {
					m[i][j] = ((m[i][j]-t*m[rank][j])%p + p) % p
				}
			}
		}
		rank++
	}
	return rank
}

// Fixed returns the numbers of points and of lines that a permutation f of the points fixes, when f maps lines to lines.
func (pl Plane) Fixed(f []int) (points, lines int) {
	for x, y := range f {
		if x == y {
			points++
		}
	}
	for _, l := range pl.Lines {
		img := make([]int, len(l))
		for i, x := range l {
			img[i] = f[x]
		}
		slices.Sort(img)
		if slices.Equal(img, l) {
			lines++
		}
	}
	return points, lines
}

// endregion

// region squares

// TwoSquares returns a <= b with a^2 + b^2 = n, if there are such integers.
func TwoSquares(n int) (a, b int, ok bool) {
	for a = 0; 2*a*a <= n; a++ {
		for b = a; a*a+b*b <= n; b++ {
			if a*a+b*b == n {
				return a, b, true
			}
		}
	}
	return 0, 0, false
}

// FourSquares returns a <= b <= c <= d with a^2 + b^2 + c^2 + d^2 = n.
func FourSquares(n int) [4]int {
	for a := 0; 4*a*a <= n; a++ {
		for b := a; a*a+3*b*b <= n; b++ {
			for c := b; a*a+b*b+2*c*c <= n; c++ {
				r := n - a*a - b*b - c*c
				d := c
				for d*d < r {
					d++
				}
				if d*d == r {
					return [4]int{a, b, c, d}
				}
			}
		}
	}
	panic("Lagrange is wrong")
}

// BruckRyserExcluded returns the orders n <= max with n = 1 or 2 modulo 4 that are not sums of two squares.
func BruckRyserExcluded(max int) []int {
	var out []int
	for n := 2; n <= max; n++ {
		if _, _, ok := TwoSquares(n); (n%4 == 1 || n%4 == 2) && !ok {
			out = append(out, n)
		}
	}
	return out
}

// IsPrimePower tells whether n >= 2 is a power of a prime.
func IsPrimePower(n int) bool {
	if n < 2 {
		return false
	}
	p := 2
	for n%p != 0 {
		p++
	}
	for n%p == 0 {
		n /= p
	}
	return n == 1
}

// endregion

// region singer

// Cyclic returns the plane whose lines are the translates D + i modulo n^2 + n + 1 of a set D with n + 1 residues.
func Cyclic(d []int) Plane {
	n := len(d) - 1
	v := n*n + n + 1
	pl := Plane{N: n}
	for i := 0; i < v; i++ {
		l := make([]int, len(d))
		for j, x := range d {
			l[j] = (x + i) % v
		}
		slices.Sort(l)
		pl.Lines = append(pl.Lines, l)
	}
	return pl
}

// IsDifferenceSet tells whether each nonzero residue modulo v is a difference of two elements of d in exactly one way.
func IsDifferenceSet(d []int, v int) bool {
	count := make([]int, v)
	for _, x := range d {
		for _, y := range d {
			if x != y {
				count[((x-y)%v+v)%v]++
			}
		}
	}
	for r := 1; r < v; r++ {
		if count[r] != 1 {
			return false
		}
	}
	return count[0] == 0
}

// DifferenceSets returns the planar difference sets of order n that contain 0 and 1, as increasing lists. Each planar
// difference set has exactly one translate of this kind, since the difference 1 occurs once.
func DifferenceSets(n int) [][]int {
	v := n*n + n + 1
	var out [][]int
	used := make([]bool, v)
	used[1] = true
	used[v-1] = true
	d := []int{0, 1}
	var grow func()
	grow = func() {
		if len(d) == n+1 {
			out = append(out, slices.Clone(d))
			return
		}
		for x := d[len(d)-1] + 1; x < v; x++ {
			ok := true
			var diffs []int
			for _, y := range d {
				a, b := (x-y)%v, (y-x+v)%v
				if used[a] || used[b] || a == b || slices.Contains(diffs, a) || slices.Contains(diffs, b) {
					ok = false
					break
				}
				diffs = append(diffs, a, b)
			}
			if !ok {
				continue
			}
			for _, r := range diffs {
				used[r] = true
			}
			d = append(d, x)
			grow()
			d = d[:len(d)-1]
			for _, r := range diffs {
				used[r] = false
			}
		}
	}
	grow()
	return out
}

// Singer returns the set of exponents i modulo q^2 + q + 1 such that the trace from the field with q^3 elements to the
// field with q elements maps a^i to 0, where a generates the group of units. It is a planar difference set of order q.
func Singer(q int) []int {
	f := NewField(q * q * q)
	v := q*q + q + 1
	var d []int
	for i := 0; i < v; i++ {
		x := f.Exp[i]
		t := f.Add[f.Add[x][f.Pow(x, q)]][f.Pow(x, q*q)]
		if t == 0 {
			d = append(d, i)
		}
	}
	return d
}

// Orbits returns the orbits of the map x -> m x on the residues modulo v, for m prime to v.
func Orbits(v, m int) [][]int {
	seen := make([]bool, v)
	var out [][]int
	for x := 0; x < v; x++ {
		if seen[x] {
			continue
		}
		var o []int
		for y := x; !seen[y]; y = y * m % v {
			seen[y] = true
			o = append(o, y)
		}
		slices.Sort(o)
		out = append(out, o)
	}
	return out
}

// Translate returns s with b = a + s modulo v, if there is one.
func Translate(a, b []int, v int) (int, bool) {
	sb := slices.Clone(b)
	slices.Sort(sb)
	for s := 0; s < v; s++ {
		t := make([]int, len(a))
		for i, x := range a {
			t[i] = (x + s) % v
		}
		slices.Sort(t)
		if slices.Equal(t, sb) {
			return s, true
		}
	}
	return 0, false
}

// Scale returns the set m a modulo v.
func Scale(a []int, m, v int) []int {
	t := make([]int, len(a))
	for i, x := range a {
		t[i] = x * m % v
	}
	slices.Sort(t)
	return t
}

// FixedByMultiplier returns the planar difference sets of order n that are unions of orbits of x -> p x modulo
// n^2 + n + 1. By Hall's theorem and the choice of a translate, a cyclic plane of order n gives such a set when p is a
// prime divisor of n and p - 1 is prime to n^2 + n + 1. The second result counts the unions of the right size.
func FixedByMultiplier(n, p int) (sets [][]int, unions int) {
	v := n*n + n + 1
	orbits := Orbits(v, p)
	var pick func(i, room int, cur []int)
	pick = func(i, room int, cur []int) {
		if room == 0 {
			unions++
			d := slices.Clone(cur)
			slices.Sort(d)
			if IsDifferenceSet(d, v) {
				sets = append(sets, d)
			}
			return
		}
		if i == len(orbits) {
			return
		}
		if len(orbits[i]) <= room {
			pick(i+1, room-len(orbits[i]), append(cur, orbits[i]...))
		}
		pick(i+1, room, cur)
	}
	pick(0, n+1, nil)
	return sets, unions
}

// endregion

// region ovals

// PG is the plane over the field F. Pts[i] is the point with first nonzero coordinate 1, and line i of the plane is the
// set of points x with Pts[i] . x = 0.
type PG struct {
	F   *Field
	Pts [][3]int
	idx map[[3]int]int
	Plane
	line   [][]int // line[a][b] is the index of the line through the points a != b
	conics map[string]bool
}

// NewPG makes the plane over the field with q elements.
func NewPG(q int) *PG {
	f := NewField(q)
	g := &PG{F: f, idx: map[[3]int]int{}}
	g.N = q
	for x := 0; x < q; x++ {
		for y := 0; y < q; y++ {
			for z := 0; z < q; z++ {
				p := [3]int{x, y, z}
				if p != [3]int{} && g.Normal(p) == p {
					g.idx[p] = len(g.Pts)
					g.Pts = append(g.Pts, p)
				}
			}
		}
	}
	v := len(g.Pts)
	g.line = make([][]int, v)
	for a := range g.line {
		g.line[a] = make([]int, v)
	}
	for i, u := range g.Pts {
		var l []int
		for j, x := range g.Pts {
			if g.Dot(u, x) == 0 {
				l = append(l, j)
			}
		}
		g.Lines = append(g.Lines, l)
		for _, a := range l {
			for _, b := range l {
				g.line[a][b] = i
			}
		}
	}
	return g
}

// Normal scales a nonzero vector so that its first nonzero coordinate is 1.
func (g *PG) Normal(x [3]int) [3]int {
	for _, c := range x {
		if c != 0 {
			inv := g.F.Inv[c]
			return [3]int{g.F.Mul[x[0]][inv], g.F.Mul[x[1]][inv], g.F.Mul[x[2]][inv]}
		}
	}
	return x
}

// Index returns the index of the point of a nonzero vector.
func (g *PG) Index(x [3]int) int { return g.idx[g.Normal(x)] }

// Dot returns u . x.
func (g *PG) Dot(u, x [3]int) int {
	f := g.F
	return f.Add[f.Add[f.Mul[u[0]][x[0]]][f.Mul[u[1]][x[1]]]][f.Mul[u[2]][x[2]]]
}

// Line returns the index of the line through two different points.
func (g *PG) Line(a, b int) int { return g.line[a][b] }

// Arcs returns the k-arcs, as increasing lists of points. A k-arc is a set of k points with no three on a line.
func (g *PG) Arcs(k int) [][]int {
	var out [][]int
	onLine := make([]int, len(g.Lines))
	var cur []int
	var grow func(from int)
	grow = func(from int) {
		if len(cur) == k {
			out = append(out, slices.Clone(cur))
			return
		}
		for x := from; x < len(g.Pts); x++ {
			ok := true
			for _, y := range cur {
				if onLine[g.line[x][y]] > 0 {
					ok = false
					break
				}
			}
			if !ok {
				continue
			}
			for _, y := range cur {
				onLine[g.line[x][y]]++
			}
			cur = append(cur, x)
			grow(x + 1)
			cur = cur[:len(cur)-1]
			for _, y := range cur {
				onLine[g.line[x][y]]--
			}
		}
	}
	grow(0)
	return out
}

// Form is a quadratic form a x^2 + b y^2 + c z^2 + d xy + e xz + f yz, stored as (a, b, c, d, e, f).
type Form [6]int

func monomials(f *Field, x [3]int) [6]int {
	return [6]int{f.Mul[x[0]][x[0]], f.Mul[x[1]][x[1]], f.Mul[x[2]][x[2]], f.Mul[x[0]][x[1]], f.Mul[x[0]][x[2]], f.Mul[x[1]][x[2]]}
}

// Eval returns the value of the form at a point.
func (g *PG) Eval(q Form, x int) int {
	m := monomials(g.F, g.Pts[x])
	s := 0
	for i := range q {
		s = g.F.Add[s][g.F.Mul[q[i]][m[i]]]
	}
	return s
}

// Zeros returns the points where the form is 0.
func (g *PG) Zeros(q Form) []int {
	var z []int
	for x := range g.Pts {
		if g.Eval(q, x) == 0 {
			z = append(z, x)
		}
	}
	return z
}

// FormThrough returns a nonzero form that is 0 at five points, by elimination. For five points with no three on a line
// the form is unique up to a factor.
func (g *PG) FormThrough(pts []int) Form {
	f := g.F
	rows := make([][6]int, len(pts))
	for i, x := range pts {
		rows[i] = monomials(f, g.Pts[x])
	}
	pivots := []int{}
	r := 0
	for c := 0; c < 6 && r < len(rows); c++ {
		k := r
		for k < len(rows) && rows[k][c] == 0 {
			k++
		}
		if k == len(rows) {
			continue
		}
		rows[r], rows[k] = rows[k], rows[r]
		inv := f.Inv[rows[r][c]]
		for j := range rows[r] {
			rows[r][j] = f.Mul[rows[r][j]][inv]
		}
		for i := range rows {
			if i != r && rows[i][c] != 0 {
				t := rows[i][c]
				for j := range rows[i] {
					rows[i][j] = f.Sub(rows[i][j], f.Mul[t][rows[r][j]])
				}
			}
		}
		pivots = append(pivots, c)
		r++
	}
	free := 0
	for slices.Contains(pivots, free) {
		free++
	}
	var q Form
	q[free] = 1
	for i, c := range pivots {
		q[c] = f.Neg[rows[i][free]]
	}
	return q
}

// IsConic tells whether a set of points, as an increasing list, is a conic.
func (g *PG) IsConic(o []int) bool {
	if g.conics == nil {
		g.conics = map[string]bool{}
		for _, c := range g.Conics() {
			g.conics[string(runes(c))] = true
		}
	}
	return g.conics[string(runes(o))]
}

// Conics returns the sets of zeros of quadratic forms that are (q+1)-arcs. These are the conics.
func (g *PG) Conics() [][]int {
	q := g.F.Q
	seen := map[string]bool{}
	var out [][]int
	var form Form
	var run func(i int, lead bool)
	run = func(i int, lead bool) {
		if i == 6 {
			if !lead {
				return
			}
			z := g.Zeros(form)
			if len(z) != q+1 || !g.isArc(z) {
				return
			}
			key := string(runes(z))
			if !seen[key] {
				seen[key] = true
				out = append(out, z)
			}
			return
		}
		for c := 0; c < q; c++ {
			if !lead && c > 1 {
				break
			}
			form[i] = c
			run(i+1, lead || c == 1)
		}
	}
	run(0, false)
	return out
}

func runes(x []int) []rune {
	r := make([]rune, len(x))
	for i, v := range x {
		r[i] = rune(v + 1)
	}
	return r
}

func (g *PG) isArc(s []int) bool {
	for i := range s {
		for j := i + 1; j < len(s); j++ {
			for k := j + 1; k < len(s); k++ {
				if g.line[s[i]][s[j]] == g.line[s[i]][s[k]] {
					return false
				}
			}
		}
	}
	return true
}

// Tangents returns, for each point of an arc, the lines through it that meet the arc only there.
func (g *PG) Tangents(o []int) map[int][]int {
	in := make([]bool, len(g.Pts))
	for _, x := range o {
		in[x] = true
	}
	t := map[int][]int{}
	for i, l := range g.Lines {
		var hit []int
		for _, x := range l {
			if in[x] {
				hit = append(hit, x)
			}
		}
		if len(hit) == 1 {
			t[hit[0]] = append(t[hit[0]], i)
		}
	}
	return t
}

// TangentProduct takes an oval and three of its points a1, a2, a3 as the triangle of reference. The tangents at the
// points are y = k1 z, z = k2 x and x = k3 y in the new coordinates. It returns k1 k2 k3.
func (g *PG) TangentProduct(o []int, a1, a2, a3 int) int {
	f := g.F
	t := g.Tangents(o)
	cols := [3][3]int{g.Pts[a1], g.Pts[a2], g.Pts[a3]}
	// The new coordinates of a line u are the numbers u . a_i.
	coord := func(a int) [3]int {
		u := g.Pts[t[a][0]]
		return [3]int{g.Dot(u, cols[0]), g.Dot(u, cols[1]), g.Dot(u, cols[2])}
	}
	u1, u2, u3 := coord(a1), coord(a2), coord(a3)
	k1 := f.Neg[f.Mul[u1[2]][f.Inv[u1[1]]]]
	k2 := f.Neg[f.Mul[u2[0]][f.Inv[u2[2]]]]
	k3 := f.Neg[f.Mul[u3[1]][f.Inv[u3[0]]]]
	return f.Mul[f.Mul[k1][k2]][k3]
}

// Nucleus returns the common point of the tangents of an oval, or -1 if they do not meet in one point.
func (g *PG) Nucleus(o []int) int {
	count := make([]int, len(g.Pts))
	t := g.Tangents(o)
	for _, ls := range t {
		for _, l := range ls {
			for _, x := range g.Lines[l] {
				count[x]++
			}
		}
	}
	for x, c := range count {
		if c == len(o) {
			return x
		}
	}
	return -1
}

// Absolute returns the number of absolute points of the polarity x -> the line with coordinates x^s, where s = 1 or s
// is the square root of q, together with the incidence matrix with the line of point i as row i.
func (g *PG) Absolute(s int) (int, [][]int) {
	f := g.F
	v := len(g.Pts)
	a := make([][]int, v)
	count := 0
	for i, x := range g.Pts {
		u := [3]int{f.Pow(x[0], s), f.Pow(x[1], s), f.Pow(x[2], s)}
		a[i] = make([]int, v)
		for j, y := range g.Pts {
			if g.Dot(u, y) == 0 {
				a[i][j] = 1
			}
		}
		count += a[i][i]
	}
	return count, a
}

// endregion

// region code

// Words returns the words of the code over the field with 2 elements that the lines span, as bit sets of points.
func (pl Plane) Words() []uint64 {
	var basis []uint64
	for _, l := range pl.Lines {
		var w uint64
		for _, x := range l {
			w |= 1 << uint(x)
		}
		for _, b := range basis {
			if w^b < w {
				w ^= b
			}
		}
		if w != 0 {
			basis = append(basis, w)
			slices.Sort(basis)
			slices.Reverse(basis)
		}
	}
	words := []uint64{0}
	for _, b := range basis {
		for _, w := range words {
			words = append(words, w^b)
		}
	}
	return words
}

// Weights returns the numbers of words of each weight.
func Weights(words []uint64, length int) []int {
	out := make([]int, length+1)
	for _, w := range words {
		c := 0
		for ; w != 0; w &= w - 1 {
			c++
		}
		out[c]++
	}
	return out
}

// EvenSets returns the number of k-sets of points that meet each line in an even number of points.
func (pl Plane) EvenSets(k int) int {
	lines := make([]uint64, len(pl.Lines))
	for i, l := range pl.Lines {
		for _, x := range l {
			lines[i] |= 1 << uint(x)
		}
	}
	count := 0
	var grow func(from, left int, s uint64)
	grow = func(from, left int, s uint64) {
		if left == 0 {
			for _, l := range lines {
				c := 0
				for w := l & s; w != 0; w &= w - 1 {
					c++
				}
				if c%2 == 1 {
					return
				}
			}
			count++
			return
		}
		for x := from; x <= pl.V()-left; x++ {
			grow(x+1, left-1, s|1<<uint(x))
		}
	}
	grow(0, k, 0)
	return count
}

// endregion
