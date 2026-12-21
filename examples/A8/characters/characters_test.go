package characters

import (
	"math/big"
	"slices"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A8/fingroup"
	"github.com/tamnd/math3-handbook/examples/A8/groups"
)

// cycleType is the cycle type of p restricted to the points 0, ..., n-1, which p must map to themselves.
func cycleType(p groups.Perm, n int) string {
	seen := make([]bool, n)
	var t []int
	for i := range n {
		l := 0
		for j := i; !seen[j]; j = p[j] {
			seen[j], l = true, l+1
		}
		if l > 0 {
			t = append(t, l)
		}
	}
	sort.Sort(sort.Reverse(sort.IntSlice(t)))
	s := ""
	for _, x := range t {
		s += string(rune('0' + x))
	}
	return s
}

// The classes of S4 in the order of the book: 1, (12), (12)(34), (123), (1234).
var types = []string{"1111", "211", "22", "31", "4"}

// The irreducible characters of S4 in the order 1, sgn, chi2, chi3, chi3', with their values on these classes.
var s4Table = [][]int64{
	{1, 1, 1, 1, 1},
	{1, -1, 1, 1, -1},
	{2, 0, 2, -1, 0},
	{3, 1, -1, 0, -1},
	{3, -1, -1, 0, 1},
}

// s4Irr is the table of S4 as class functions of a group whose element g gives a permutation of 4 things by f.
func s4Irr(cl Classes, f func(groups.Perm) groups.Perm) [][]Cyc {
	var irr [][]Cyc
	for _, row := range s4Table {
		irr = append(irr, FromPerm(cl, 1, func(g groups.Perm) Cyc {
			return Int(1, row[slices.Index(types, cycleType(f(g), 4))])
		}))
	}
	return irr
}

func checkOrthonormal(t *testing.T, name string, cl Classes, irr [][]Cyc) {
	for i := range irr {
		for j := range irr {
			want := int64(0)
			if i == j {
				want = 1
			}
			if !Equal(Inner(cl, irr[i], irr[j]), Int(irr[i][0].M, want)) {
				t.Errorf("%s: <chi_%d, chi_%d> is not %d", name, i, j, want)
			}
		}
	}
}

func checkDecompose(t *testing.T, name string, cl Classes, chi []Cyc, irr [][]Cyc, want []int64) {
	got, ok := Decompose(cl, chi, irr)
	if !ok || !slices.Equal(got, want) {
		t.Errorf("%s: multiplicities %v (%v), want %v", name, got, ok, want)
	}
}

func TestCyc(t *testing.T) {
	s := Int(3, 1).Add(Zeta(3, 1)).Add(Zeta(3, 2))
	if !Equal(s, Int(3, 0)) {
		t.Error("1 + w + w^2 is not 0")
	}
	if !Equal(Zeta(4, 1).Mul(Zeta(4, 1)), Int(4, -1)) {
		t.Error("i^2 is not -1")
	}
	if !Equal(Zeta(6, 1).Add(Zeta(6, 5)), Int(6, 1)) {
		t.Error("z + conj(z) is not 1 for z = exp(2 pi i / 6)")
	}
	if r, ok := Zeta(5, 2).Mul(Zeta(5, 2).Conj()).Rational(); !ok || r.Cmp(big.NewRat(1, 1)) != 0 {
		t.Error("|z^2|^2 is not 1 in Q(z_5)")
	}
}

// S4 acts on the points 0..3, on the six pairs (points 4..9) and on the three ways to split 0..3 into two pairs
// (points 10..12).
func s4() (Classes, [][]Cyc) {
	pairs := [][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}}
	splits := [][2]int{{0, 5}, {1, 4}, {2, 3}} // a split is a pair of complementary pairs
	lift := func(p groups.Perm) groups.Perm {
		q := append(groups.Perm(nil), p...)
		img := func(e [2]int) int {
			a, b := min(p[e[0]], p[e[1]]), max(p[e[0]], p[e[1]])
			return slices.Index(pairs, [2]int{a, b})
		}
		for _, e := range pairs {
			q = append(q, 4+img(e))
		}
		for _, s := range splits {
			a := img(pairs[s[0]])
			for k, u := range splits {
				if u[0] == a || u[1] == a {
					q = append(q, 10+k)
				}
			}
		}
		return q
	}
	G := fingroup.Closure(lift(groups.Cycles(4, []int{0, 1})), lift(groups.Cycles(4, []int{0, 1, 2, 3})))
	cl := ClassesOf(G)
	return cl, s4Irr(cl, func(g groups.Perm) groups.Perm { return g[:4] })
}

func TestS4(t *testing.T) {
	cl, irr := s4()
	if len(cl.G.Elems) != 24 || len(cl.Rep) != 5 {
		t.Fatalf("S4 has %d elements and %d classes", len(cl.G.Elems), len(cl.Rep))
	}
	checkOrthonormal(t, "S4", cl, irr)
	sum := int64(0)
	for _, chi := range irr {
		r, _ := chi[0].Rational()
		sum += r.Num().Int64() * r.Num().Int64()
	}
	if sum != 24 {
		t.Errorf("1 + 1 + 4 + 9 + 9 = %d", sum)
	}
	checkDecompose(t, "points", cl, PermChar(cl, 1, []int{0, 1, 2, 3}), irr, []int64{1, 0, 0, 1, 0})
	checkDecompose(t, "edges of the tetrahedron", cl, PermChar(cl, 1, []int{4, 5, 6, 7, 8, 9}), irr,
		[]int64{1, 0, 1, 1, 0})
	checkDecompose(t, "splittings", cl, PermChar(cl, 1, []int{10, 11, 12}), irr, []int64{1, 0, 1, 0, 0})
	reg := make([]Cyc, len(cl.Rep))
	for c := range reg {
		reg[c] = Int(1, 0)
	}
	reg[cl.Of[0]] = Int(1, 24)
	checkDecompose(t, "regular", cl, reg, irr, []int64{1, 1, 2, 3, 3})
	sym, alt := SymAlt(cl, irr[3])
	checkDecompose(t, "Sym2 of the standard", cl, sym, irr, []int64{1, 0, 1, 1, 0})
	checkDecompose(t, "Alt2 of the standard", cl, alt, irr, []int64{0, 0, 0, 0, 1})
	if _, ok := Decompose(cl, alt, irr[:4]); ok {
		t.Error("Decompose did not see that chi3' is missing from the table")
	}
}

// The rotations of the cube permute the 26 vectors of {-1, 0, 1}^3 other than 0: the 6 face centers, the 12 edge
// midpoints and the 8 vertices. The pairs of opposite vertices are the 4 diagonals.
func TestCube(t *testing.T) {
	var pts [][3]int
	for x := -1; x <= 1; x++ {
		for y := -1; y <= 1; y++ {
			for z := -1; z <= 1; z++ {
				if x != 0 || y != 0 || z != 0 {
					pts = append(pts, [3]int{x, y, z})
				}
			}
		}
	}
	perm := func(f func(v [3]int) [3]int) groups.Perm {
		p := make(groups.Perm, len(pts))
		for i, v := range pts {
			p[i] = slices.Index(pts, f(v))
		}
		return p
	}
	quarter := perm(func(v [3]int) [3]int { return [3]int{-v[1], v[0], v[2]} })
	third := perm(func(v [3]int) [3]int { return [3]int{v[2], v[0], v[1]} })
	G := fingroup.Closure(quarter, third)
	cl := ClassesOf(G)
	var faces, edges, verts, diag []int
	for i, v := range pts {
		switch countZero(v) {
		case 2:
			faces = append(faces, i)
		case 1:
			edges = append(edges, i)
		case 0:
			verts = append(verts, i)
			if v[0] == 1 {
				diag = append(diag, i)
			}
		}
	}
	if len(G.Elems) != 24 || len(faces) != 6 || len(edges) != 12 || len(verts) != 8 || len(diag) != 4 {
		t.Fatalf("%d rotations, %d faces, %d edges, %d vertices", len(G.Elems), len(faces), len(edges), len(verts))
	}
	onDiagonals := func(g groups.Perm) groups.Perm {
		q := make(groups.Perm, 4)
		for k, d := range diag {
			w := pts[g[d]]
			if w[0] == -1 {
				w = [3]int{-w[0], -w[1], -w[2]}
			}
			q[k] = slices.Index(diag, slices.Index(pts, w))
		}
		return q
	}
	irr := s4Irr(cl, onDiagonals)
	checkOrthonormal(t, "cube", cl, irr)
	checkDecompose(t, "faces", cl, PermChar(cl, 1, faces), irr, []int64{1, 0, 1, 0, 1})
	checkDecompose(t, "edges", cl, PermChar(cl, 1, edges), irr, []int64{1, 0, 1, 2, 1})
	checkDecompose(t, "vertices", cl, PermChar(cl, 1, verts), irr, []int64{1, 1, 0, 1, 1})
}

func fixed(g groups.Perm) int {
	n := 0
	for i, x := range g {
		if i == x {
			n++
		}
	}
	return n
}

func countZero(v [3]int) int {
	n := 0
	for _, x := range v {
		if x == 0 {
			n++
		}
	}
	return n
}

// A4 has three linear characters through A4 / V4 = C3, with values in Q(w) for w = exp(2 pi i / 3).
func TestA4(t *testing.T) {
	G := fingroup.Closure(groups.Cycles(4, []int{0, 1, 2}), groups.Cycles(4, []int{0, 1}, []int{2, 3}))
	cl := ClassesOf(G)
	if len(G.Elems) != 12 || len(cl.Rep) != 4 {
		t.Fatalf("A4 has %d elements and %d classes", len(G.Elems), len(cl.Rep))
	}
	tt := groups.Cycles(4, []int{0, 1, 2})
	inV := func(g groups.Perm) bool { return groups.Order(g) <= 2 }
	k := func(g groups.Perm) int {
		for j, x := 0, groups.Identity(4); j < 3; j, x = j+1, groups.Mul(tt, x) {
			if inV(groups.Mul(g, groups.Inv(x))) {
				return j
			}
		}
		panic("not in A4")
	}
	var irr [][]Cyc
	for j := range 3 {
		irr = append(irr, FromPerm(cl, 3, func(g groups.Perm) Cyc { return Zeta(3, j*k(g)) }))
	}
	irr = append(irr, FromPerm(cl, 3, func(g groups.Perm) Cyc { return Int(3, int64(fixed(g)-1)) }))
	checkOrthonormal(t, "A4", cl, irr)
}

// C4 = <g> has the four characters g^k -> i^{jk}.
func TestC4(t *testing.T) {
	g := groups.Cycles(4, []int{0, 1, 2, 3})
	G := fingroup.Closure(g)
	cl := ClassesOf(G)
	exp := func(x groups.Perm) int {
		for k, y := 0, groups.Identity(4); ; k, y = k+1, groups.Mul(g, y) {
			if slices.Equal(x, y) {
				return k
			}
		}
	}
	var irr [][]Cyc
	for j := range 4 {
		irr = append(irr, FromPerm(cl, 4, func(x groups.Perm) Cyc { return Zeta(4, j*exp(x)) }))
	}
	checkOrthonormal(t, "C4", cl, irr)
}

// S3 on three points: <pi, pi> = 2, and pi = 1 + the standard character.
func TestS3(t *testing.T) {
	G := fingroup.Closure(groups.Cycles(3, []int{0, 1}), groups.Cycles(3, []int{0, 1, 2}))
	cl := ClassesOf(G)
	pi := PermChar(cl, 1, []int{0, 1, 2})
	if !Equal(Inner(cl, pi, pi), Int(1, 2)) {
		t.Error("<pi, pi> is not 2 for S3")
	}
}
