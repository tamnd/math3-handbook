// Package polytopes computes with polytopes exactly, over the rational
// numbers, as in G26 Chapter 3.
//
// A system of linear inequalities is a slice of Ineq. Eliminate removes one
// variable by Fourier-Motzkin elimination, and Vertices lists the vertices of
// a system. NewHull takes a finite set of points, finds the facets of its
// convex hull and all its faces, and so gives the numbers of faces of each
// dimension. Decompose writes a doubly stochastic matrix as a mixture of
// permutation matrices. All arithmetic is exact, with math/big.
package polytopes

import (
	"fmt"
	"math/big"
	"sort"
	"strings"
)

// Vec is a point or a vector with rational coordinates.
type Vec []*big.Rat

// R returns the rational number p/q.
func R(p, q int64) *big.Rat { return big.NewRat(p, q) }

// V returns the vector with the integer coordinates xs.
func V(xs ...int64) Vec {
	v := make(Vec, len(xs))
	for i, x := range xs {
		v[i] = big.NewRat(x, 1)
	}
	return v
}

// String prints a vector as (a, b, c).
func (v Vec) String() string {
	s := make([]string, len(v))
	for i, x := range v {
		s[i] = x.RatString()
	}
	return "(" + strings.Join(s, ", ") + ")"
}

func dot(a, b Vec) *big.Rat {
	s := new(big.Rat)
	for i := range a {
		s.Add(s, new(big.Rat).Mul(a[i], b[i]))
	}
	return s
}

func add(a, b Vec) Vec {
	c := make(Vec, len(a))
	for i := range a {
		c[i] = new(big.Rat).Add(a[i], b[i])
	}
	return c
}

func sub(a, b Vec) Vec {
	c := make(Vec, len(a))
	for i := range a {
		c[i] = new(big.Rat).Sub(a[i], b[i])
	}
	return c
}

func scale(t *big.Rat, a Vec) Vec {
	c := make(Vec, len(a))
	for i := range a {
		c[i] = new(big.Rat).Mul(t, a[i])
	}
	return c
}

// Ineq is the inequality <A, x> <= B.
type Ineq struct {
	A Vec
	B *big.Rat
}

// String prints an inequality as a.x <= b.
func (q Ineq) String() string { return q.A.String() + ".x <= " + q.B.RatString() }

// Trivial reports whether the inequality has A = 0 and B >= 0, so that every
// point satisfies it.
func (q Ineq) Trivial() bool {
	for _, a := range q.A {
		if a.Sign() != 0 {
			return false
		}
	}
	return q.B.Sign() >= 0
}

// region eliminate
// Eliminate removes the variable k from a system by Fourier-Motzkin
// elimination. A row with a positive coefficient of x_k gives an upper bound
// for x_k, a row with a negative one a lower bound, and a row with 0 is kept.
// Each pair of an upper and a lower bound gives one new row, a nonnegative
// combination of the two in which x_k cancels. With p upper and q lower bounds
// and r other rows the result has p*q + r rows.
func Eliminate(sys []Ineq, k int) []Ineq {
	var up, lo, out []Ineq
	for _, q := range sys {
		switch q.A[k].Sign() {
		case 1:
			up = append(up, q)
		case -1:
			lo = append(lo, q)
		default:
			out = append(out, drop(q, k))
		}
	}
	for _, u := range up {
		for _, l := range lo {
			cu, cl := u.A[k], new(big.Rat).Neg(l.A[k])
			a := add(scale(cl, u.A), scale(cu, l.A))
			b := new(big.Rat).Add(new(big.Rat).Mul(cl, u.B), new(big.Rat).Mul(cu, l.B))
			out = append(out, drop(Ineq{a, b}, k))
		}
	}
	return out
}

// endregion

func drop(q Ineq, k int) Ineq {
	a := append(append(Vec{}, q.A[:k]...), q.A[k+1:]...)
	return Ineq{a, q.B}
}

// NonTrivial returns the rows of sys that are not trivial.
func NonTrivial(sys []Ineq) []Ineq {
	var out []Ineq
	for _, q := range sys {
		if !q.Trivial() {
			out = append(out, q)
		}
	}
	return out
}

// solve solves the square system M x = b; ok is false if M is singular.
func solve(M []Vec, b Vec) (Vec, bool) {
	n := len(M)
	A := make([]Vec, n)
	for i := range M {
		A[i] = append(append(Vec{}, M[i]...), b[i])
	}
	for c := 0; c < n; c++ {
		p := -1
		for r := c; r < n; r++ {
			if A[r][c].Sign() != 0 {
				p = r
				break
			}
		}
		if p < 0 {
			return nil, false
		}
		A[c], A[p] = A[p], A[c]
		for r := 0; r < n; r++ {
			if r != c && A[r][c].Sign() != 0 {
				f := new(big.Rat).Quo(A[r][c], A[c][c])
				A[r] = sub(A[r], scale(f, A[c]))
			}
		}
	}
	x := make(Vec, n)
	for i := range x {
		x[i] = new(big.Rat).Quo(A[i][n], A[i][i])
	}
	return x, true
}

// rank returns the rank of the rows of M.
func rank(M []Vec) int {
	if len(M) == 0 {
		return 0
	}
	A := make([]Vec, len(M))
	copy(A, M)
	r := 0
	for c := 0; c < len(A[0]) && r < len(A); c++ {
		p := -1
		for i := r; i < len(A); i++ {
			if A[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		A[r], A[p] = A[p], A[r]
		for i := r + 1; i < len(A); i++ {
			if A[i][c].Sign() != 0 {
				A[i] = sub(A[i], scale(new(big.Rat).Quo(A[i][c], A[r][c]), A[r]))
			}
		}
		r++
	}
	return r
}

// kernel returns a nonzero vector x with <m, x> = 0 for each row m of M,
// where M has n-1 rows of length n and rank n-1.
func kernel(M []Vec) Vec {
	n := len(M[0])
	for j := 0; j < n; j++ {
		// Try x_j = 1 and solve for the other coordinates.
		sq := make([]Vec, len(M))
		rhs := make(Vec, len(M))
		for i, m := range M {
			row := Vec{}
			for c := 0; c < n; c++ {
				if c != j {
					row = append(row, m[c])
				}
			}
			sq[i], rhs[i] = row, new(big.Rat).Neg(m[j])
		}
		if y, ok := solve(sq, rhs); ok {
			x := make(Vec, 0, n)
			x = append(x, y[:j]...)
			x = append(x, big.NewRat(1, 1))
			x = append(x, y[j:]...)
			return x
		}
	}
	return nil
}

// subsets calls f on each k-subset of {0, ..., m-1}.
func subsets(m, k int, f func([]int)) {
	s := make([]int, k)
	var rec func(i, start int)
	rec = func(i, start int) {
		if i == k {
			f(s)
			return
		}
		for j := start; j < m; j++ {
			s[i] = j
			rec(i+1, j+1)
		}
	}
	rec(0, 0)
}

// region vertices
// Vertices returns the vertices of the solution set of sys in R^n: the
// solutions x at which the active rows span R^n. For each n rows with
// independent normals it solves the equations and keeps the solution if it
// satisfies all rows.
func Vertices(sys []Ineq, n int) []Vec {
	seen := map[string]bool{}
	var out []Vec
	subsets(len(sys), n, func(s []int) {
		M, b := make([]Vec, n), make(Vec, n)
		for i, j := range s {
			M[i], b[i] = sys[j].A, sys[j].B
		}
		x, ok := solve(M, b)
		if !ok {
			return
		}
		for _, q := range sys {
			if dot(q.A, x).Cmp(q.B) > 0 {
				return
			}
		}
		if k := x.String(); !seen[k] {
			seen[k] = true
			out = append(out, x)
		}
	})
	return out
}

// endregion

// Active returns the indices of the rows of sys that hold with equality at x.
func Active(sys []Ineq, x Vec) []int {
	var out []int
	for i, q := range sys {
		if dot(q.A, x).Cmp(q.B) == 0 {
			out = append(out, i)
		}
	}
	return out
}

// Hull is the convex hull of a finite set of points, with its faces.
type Hull struct {
	Verts  []Vec     // the vertices
	Dim    int       // the dimension of the hull
	coords []int     // coordinates that map the affine hull onto R^Dim
	Facets [][]int   // the vertices of each facet, as indices into Verts
	Ineqs  []Ineq    // for full-dimensional hulls, the facet inequalities
	Faces  [][][]int // Faces[j] lists the faces of dimension j
}

func key(s []int) string { return fmt.Sprint(s) }

// affineRank returns the dimension of the affine hull of the points.
func affineRank(pts []Vec) int {
	if len(pts) == 0 {
		return -1
	}
	var D []Vec
	for _, p := range pts[1:] {
		D = append(D, sub(p, pts[0]))
	}
	return rank(D)
}

// region hull
// NewHull finds the vertices, the facets and all faces of conv pts. It
// chooses Dim coordinates that map the affine hull one to one onto R^Dim.
// A Dim-subset of points with independent differences spans a hyperplane of
// R^Dim; if all points lie on one side, the points on it form a facet. The
// other faces are the intersections of facets, as Section 3.4 proves.
// The set pts must not be empty.
func NewHull(pts []Vec) *Hull {
	if len(pts) == 0 {
		panic("NewHull: no points")
	}
	pts = dedupe(pts)
	h := &Hull{Dim: affineRank(pts)}
	var D []Vec
	for _, p := range pts[1:] {
		D = append(D, sub(p, pts[0]))
	}
	for c := 0; c < len(pts[0]) && len(h.coords) < h.Dim; c++ {
		try := append(append([]int{}, h.coords...), c)
		if rank(project(D, try)) == len(try) {
			h.coords = try
		}
	}
	q := project(pts, h.coords)
	ineqs, sets := facets(q, h.Dim)
	// The vertices are the points that are the intersection of the facets
	// through them.
	var keep []int
	for i := range q {
		inter := allIdx(len(q))
		for _, s := range sets {
			if contains(s, i) {
				inter = meet(inter, s)
			}
		}
		if len(inter) == 1 || h.Dim == 0 {
			keep = append(keep, i)
		}
	}
	if len(keep) < len(q) {
		var vs []Vec
		for _, i := range keep {
			vs = append(vs, pts[i])
		}
		return NewHull(vs)
	}
	h.Verts, h.Facets = pts, sets
	if h.Dim == len(pts[0]) {
		h.Ineqs = ineqs
	}
	h.Faces = make([][][]int, h.Dim+1)
	all := map[string][]int{}
	frontier := sets
	for _, s := range sets {
		all[key(s)] = s
	}
	for len(frontier) > 0 {
		var next [][]int
		for _, s := range frontier {
			for _, f := range sets {
				m := meet(s, f)
				if len(m) > 0 && all[key(m)] == nil {
					all[key(m)] = m
					next = append(next, m)
				}
			}
		}
		frontier = next
	}
	for _, s := range all {
		var ps []Vec
		for _, i := range s {
			ps = append(ps, pts[i])
		}
		d := affineRank(ps)
		h.Faces[d] = append(h.Faces[d], s)
	}
	h.Faces[h.Dim] = [][]int{allIdx(len(pts))}
	for _, fs := range h.Faces {
		sort.Slice(fs, func(i, j int) bool { return key(fs[i]) < key(fs[j]) })
	}
	return h
}

// endregion

// facets returns the facet inequalities and the facet point sets of the
// hull of q in R^d, where the hull has dimension d.
func facets(q []Vec, d int) ([]Ineq, [][]int) {
	if d == 0 {
		return nil, nil
	}
	seen := map[string]bool{}
	var ineqs []Ineq
	var sets [][]int
	subsets(len(q), d, func(s []int) {
		M := make([]Vec, d)
		for i, j := range s {
			M[i] = append(append(Vec{}, q[j]...), big.NewRat(1, 1))
		}
		if rank(M) < d {
			return
		}
		x := kernel(M)
		a, b := x[:d], new(big.Rat).Neg(x[d])
		pos, neg := false, false
		var on []int
		for i, p := range q {
			switch dot(a, p).Cmp(b) {
			case 1:
				pos = true
			case -1:
				neg = true
			default:
				on = append(on, i)
			}
		}
		if pos && neg {
			return
		}
		if pos {
			a, b = scale(big.NewRat(-1, 1), a), new(big.Rat).Neg(b)
		}
		if k := key(on); !seen[k] {
			seen[k] = true
			sets = append(sets, on)
			ineqs = append(ineqs, Ineq{a, b})
		}
	})
	return ineqs, sets
}

func project(pts []Vec, coords []int) []Vec {
	out := make([]Vec, len(pts))
	for i, p := range pts {
		v := make(Vec, len(coords))
		for j, c := range coords {
			v[j] = p[c]
		}
		out[i] = v
	}
	return out
}

func dedupe(pts []Vec) []Vec {
	seen := map[string]bool{}
	var out []Vec
	for _, p := range pts {
		if k := p.String(); !seen[k] {
			seen[k] = true
			out = append(out, p)
		}
	}
	return out
}

func allIdx(n int) []int {
	s := make([]int, n)
	for i := range s {
		s[i] = i
	}
	return s
}

func contains(s []int, x int) bool {
	for _, y := range s {
		if y == x {
			return true
		}
	}
	return false
}

func meet(a, b []int) []int {
	var out []int
	for _, x := range a {
		if contains(b, x) {
			out = append(out, x)
		}
	}
	return out
}

// FVector returns the numbers of faces of dimensions 0, ..., Dim-1.
func (h *Hull) FVector() []int {
	f := make([]int, h.Dim)
	for j := 0; j < h.Dim; j++ {
		f[j] = len(h.Faces[j])
	}
	return f
}

// Simple reports whether each vertex lies in exactly Dim facets.
func (h *Hull) Simple() bool {
	for i := range h.Verts {
		c := 0
		for _, s := range h.Facets {
			if contains(s, i) {
				c++
			}
		}
		if c != h.Dim {
			return false
		}
	}
	return true
}

// Sum returns the points p + q for p in P and q in Q, whose hull is P + Q.
func Sum(P, Q []Vec) []Vec {
	var out []Vec
	for _, p := range P {
		for _, q := range Q {
			out = append(out, add(p, q))
		}
	}
	return out
}

// Perms returns all permutations of {0, ..., n-1}, in lexicographic order.
func Perms(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range Perms(n - 1) {
		for pos := 0; pos <= len(p); pos++ {
			q := append(append(append([]int{}, p[:pos]...), n-1), p[pos:]...)
			out = append(out, q)
		}
	}
	sort.Slice(out, func(i, j int) bool { return fmt.Sprint(out[i]) < fmt.Sprint(out[j]) })
	return out
}

// Term is one permutation matrix with its weight in a mixture.
type Term struct {
	W    *big.Rat
	Perm []int // row i has its 1 in column Perm[i]
}

// region decompose
// Decompose writes a doubly stochastic matrix M as a mixture of permutation
// matrices. At each step it takes the first permutation, in lexicographic
// order, whose entries in the rest are all positive, gives it the least of
// those entries as its weight, and subtracts. Such a permutation exists
// while the rest is not zero: by part 1 of the Birkhoff theorem of Section
// 3.8, the rest divided by its row sum is a mixture of permutation matrices.
func Decompose(M [][]*big.Rat) []Term {
	n := len(M)
	rest := make([][]*big.Rat, n)
	for i := range M {
		rest[i] = make([]*big.Rat, n)
		for j := range M[i] {
			rest[i][j] = new(big.Rat).Set(M[i][j])
		}
	}
	var out []Term
	for {
		found := false
		for _, p := range Perms(n) {
			w := (*big.Rat)(nil)
			for i := 0; i < n; i++ {
				e := rest[i][p[i]]
				if e.Sign() <= 0 {
					w = nil
					break
				}
				if w == nil || e.Cmp(w) < 0 {
					w = e
				}
			}
			if w == nil {
				continue
			}
			w = new(big.Rat).Set(w)
			for i := 0; i < n; i++ {
				rest[i][p[i]].Sub(rest[i][p[i]], w)
			}
			out = append(out, Term{w, p})
			found = true
			break
		}
		if !found {
			return out
		}
	}
}

// endregion

// Polar returns the vertices of the polar of a full-dimensional hull with
// the origin in its interior: the facet normals a/b of the inequalities
// <a, x> <= b.
func (h *Hull) Polar() []Vec {
	var out []Vec
	for _, q := range h.Ineqs {
		out = append(out, scale(new(big.Rat).Inv(q.B), q.A))
	}
	return out
}
