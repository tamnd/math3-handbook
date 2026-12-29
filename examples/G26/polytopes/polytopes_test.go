package polytopes

import (
	"fmt"
	"math/big"
	"testing"
)

func ineq(b int64, a ...int64) Ineq { return Ineq{V(a...), big.NewRat(b, 1)} }

func same(t *testing.T, name string, got, want interface{}) {
	t.Helper()
	g, w := fmt.Sprint(got), fmt.Sprint(want)
	if g != w {
		t.Errorf("%s: got %s, want %s", name, g, w)
	}
	t.Logf("%-40s %s", name, g)
}

// The cube [-1, 1]^3 in the coordinates y1 = x1 - x3, y2 = x2 - x3, x3.
// Elimination of x3 gives 9 rows, 3 of them trivial, and the 6 others cut
// out the hexagon of Section 3.1.
func TestHexagon(t *testing.T) {
	cube := []Ineq{
		ineq(1, 1, 0, 1), ineq(1, -1, 0, -1),
		ineq(1, 0, 1, 1), ineq(1, 0, -1, -1),
		ineq(1, 0, 0, 1), ineq(1, 0, 0, -1),
	}
	out := Eliminate(cube, 2)
	same(t, "rows after elimination", len(out), 9)
	hex := NonTrivial(out)
	same(t, "rows that are not trivial", len(hex), 6)
	vs := Vertices(hex, 2)
	same(t, "vertices of the hexagon", len(vs), 6)
	t.Logf("%v", hex)
	t.Logf("%v", vs)
	h := NewHull(vs)
	same(t, "edges of the hexagon", len(h.Facets), 6)
}

// The cube and the cross-polytope in dimensions 2, 3 and 4.
func TestCubeCross(t *testing.T) {
	want := map[int][2]string{
		2: {"[4 4]", "[4 4]"},
		3: {"[8 12 6]", "[6 12 8]"},
		4: {"[16 32 24 8]", "[8 24 32 16]"},
	}
	for n := 2; n <= 4; n++ {
		var cube, cross []Vec
		for m := 0; m < 1<<n; m++ {
			v := make(Vec, n)
			for i := range v {
				v[i] = big.NewRat(int64(2*((m>>i)&1)-1), 1)
			}
			cube = append(cube, v)
		}
		for i := 0; i < n; i++ {
			for _, s := range []int64{1, -1} {
				v := V(make([]int64, n)...)
				v[i] = big.NewRat(s, 1)
				cross = append(cross, v)
			}
		}
		C, X := NewHull(cube), NewHull(cross)
		same(t, fmt.Sprintf("f-vector of the %d-cube", n), C.FVector(), want[n][0])
		same(t, fmt.Sprintf("f-vector of the %d-cross-polytope", n), X.FVector(), want[n][1])
		same(t, fmt.Sprintf("polar of the %d-cube", n), NewHull(C.Polar()).FVector(), want[n][1])
		same(t, fmt.Sprintf("the %d-cube is simple", n), C.Simple(), true)
		same(t, fmt.Sprintf("the %d-cross-polytope is simple", n), X.Simple(), n == 2)
	}
}

// The polyhedron x1, x2 >= 0, x1 + x2 >= 1 and its homogenization.
func TestHomogenization(t *testing.T) {
	cone := []Ineq{ineq(0, -1, 0, 0), ineq(0, 0, -1, 0), ineq(0, -1, -1, 1), ineq(0, 0, 0, -1)}
	var rays []string
	subsets(len(cone), 2, func(s []int) {
		M := []Vec{cone[s[0]].A, cone[s[1]].A}
		if rank(M) < 2 {
			return
		}
		r := kernel(M)
		for _, sign := range []int64{1, -1} {
			x := scale(big.NewRat(sign, 1), r)
			ok := true
			for _, q := range cone {
				if dot(q.A, x).Sign() > 0 {
					ok = false
				}
			}
			if ok {
				rays = append(rays, x.String())
			}
		}
	})
	same(t, "rays of the homogenized cone", rays, "[(0, 1, 1) (0, 1, 0) (1, 0, 1) (1, 0, 0)]")
}

// The triangle conv{(1, 0), (0, 1), (-1, -1)} plus the square [-1, 1]^2.
func TestTriangleSquare(t *testing.T) {
	T := []Vec{V(1, 0), V(0, 1), V(-1, -1)}
	S := []Vec{V(1, 1), V(-1, 1), V(-1, -1), V(1, -1)}
	h := NewHull(Sum(T, S))
	same(t, "edges of triangle plus square", len(h.Facets), 7)
	same(t, "vertices of triangle plus square", len(h.Verts), 7)
	t.Logf("%v", h.Verts)
	t.Logf("%v", h.Ineqs)
}

// The pyramid over a square, and the move of one facet number.
func TestPyramid(t *testing.T) {
	pyr := []Ineq{ineq(0, 0, 0, -1), ineq(1, 1, 0, 1), ineq(1, -1, 0, 1), ineq(1, 0, 1, 1), ineq(1, 0, -1, 1)}
	P := NewHull(Vertices(pyr, 3))
	same(t, "f-vector of the pyramid", P.FVector(), "[5 8 5]")
	same(t, "pyramid simple", P.Simple(), false)
	moved := append([]Ineq{}, pyr...)
	moved[1] = Ineq{V(1, 0, 1), R(3, 5)}
	vs := Vertices(moved, 3)
	Q := NewHull(vs)
	same(t, "f-vector after the move t = -2/5", Q.FVector(), "[6 9 5]")
	same(t, "moved pyramid simple", Q.Simple(), true)
	t.Logf("%v", Q.Verts)
	out := append([]Ineq{}, pyr...)
	out[1] = Ineq{V(1, 0, 1), R(7, 5)}
	O := NewHull(Vertices(out, 3))
	same(t, "f-vector after the move t = 2/5", O.FVector(), "[6 9 5]")
	t.Logf("%v", O.Verts)
}

// The permutahedron for n = 4, as a hull and as a sum of six segments.
func TestPermutahedron(t *testing.T) {
	var pts []Vec
	for _, p := range Perms(4) {
		pts = append(pts, V(int64(p[0]+1), int64(p[1]+1), int64(p[2]+1), int64(p[3]+1)))
	}
	h := NewHull(pts)
	same(t, "dimension of the permutahedron", h.Dim, 3)
	same(t, "f-vector of the permutahedron", h.FVector(), "[24 36 14]")
	same(t, "permutahedron simple", h.Simple(), true)
	sizes := map[int]int{}
	for _, f := range h.Facets {
		sizes[len(f)]++
	}
	same(t, "facets by number of vertices", sizes, "map[4:6 6:8]")
	// The center (5/2)(1, 1, 1, 1) plus the six segments [-d, d] with
	// d = (e_i - e_j)/2.
	z := []Vec{scale(R(5, 2), V(1, 1, 1, 1))}
	for i := 0; i < 4; i++ {
		for j := i + 1; j < 4; j++ {
			d := V(0, 0, 0, 0)
			d[i], d[j] = R(1, 2), R(-1, 2)
			z = Sum(z, []Vec{d, scale(R(-1, 1), d)})
		}
	}
	Z := NewHull(z)
	same(t, "vertices of the sum of six segments", len(Z.Verts), 24)
	set := map[string]bool{}
	for _, v := range h.Verts {
		set[v.String()] = true
	}
	all := true
	for _, v := range Z.Verts {
		all = all && set[v.String()]
	}
	same(t, "the sum is the permutahedron", all, true)
}

// The Birkhoff polytope for 3 x 3 matrices, in R^9.
func TestBirkhoff(t *testing.T) {
	var pts []Vec
	for _, p := range Perms(3) {
		v := V(0, 0, 0, 0, 0, 0, 0, 0, 0)
		for i, j := range p {
			v[3*i+j] = big.NewRat(1, 1)
		}
		pts = append(pts, v)
	}
	h := NewHull(pts)
	same(t, "dimension of B_3", h.Dim, 4)
	same(t, "vertices of B_3", len(h.Verts), 6)
	same(t, "facets of B_3", len(h.Facets), 9)
	same(t, "f-vector of B_3", h.FVector(), "[6 15 18 9]")
	X := [][]*big.Rat{
		{R(1, 2), R(1, 2), R(0, 1)},
		{R(1, 6), R(1, 2), R(1, 3)},
		{R(1, 3), R(0, 1), R(2, 3)},
	}
	var s []string
	for _, tm := range Decompose(X) {
		s = append(s, tm.W.RatString()+" "+fmt.Sprint(tm.Perm))
	}
	same(t, "X as a mixture", s, "[1/2 [0 1 2] 1/6 [1 0 2] 1/3 [1 2 0]]")
}

// The 24-cell conv{+-e_i +-e_j}: 24 facets, each an octahedron, and
// triangles as 2-faces.
func Test24Cell(t *testing.T) {
	var pts []Vec
	for i := 0; i < 4; i++ {
		for j := i + 1; j < 4; j++ {
			for _, a := range []int64{1, -1} {
				for _, b := range []int64{1, -1} {
					v := V(0, 0, 0, 0)
					v[i], v[j] = big.NewRat(a, 1), big.NewRat(b, 1)
					pts = append(pts, v)
				}
			}
		}
	}
	h := NewHull(pts)
	same(t, "f-vector of the 24-cell", h.FVector(), "[24 96 96 24]")
	six := true
	for _, f := range h.Facets {
		six = six && len(f) == 6
	}
	same(t, "each facet has 6 vertices", six, true)
	tri := true
	for _, f := range h.Faces[2] {
		tri = tri && len(f) == 3
	}
	same(t, "each 2-face is a triangle", tri, true)
}

// The octagon of Section 3.5 and its polar.
func TestOctagon(t *testing.T) {
	oct := []Ineq{
		{V(1, 0), R(1, 1)}, {V(-1, 0), R(1, 1)}, {V(0, 1), R(1, 1)}, {V(0, -1), R(1, 1)},
		{V(1, 1), R(3, 2)}, {V(1, -1), R(3, 2)}, {V(-1, 1), R(3, 2)}, {V(-1, -1), R(3, 2)},
	}
	vs := Vertices(oct, 2)
	same(t, "vertices of the octagon", len(vs), 8)
	h := NewHull(vs)
	pol := NewHull(h.Polar())
	same(t, "vertices of the polar", len(pol.Verts), 8)
	t.Logf("%v", pol.Verts)
	back := NewHull(pol.Polar())
	set := map[string]bool{}
	for _, v := range h.Verts {
		set[v.String()] = true
	}
	ok := len(back.Verts) == 8
	for _, v := range back.Verts {
		ok = ok && set[v.String()]
	}
	same(t, "the polar of the polar", ok, true)
}

// Exercises 1, 2 and 6.
func TestExercises(t *testing.T) {
	h := NewHull([]Vec{V(0, 0), V(2, 0), V(3, 2), V(1, 3), V(1, 1)})
	same(t, "exercise 1: vertices", len(h.Verts), 4)
	t.Logf("%v", h.Ineqs)
	sys := []Ineq{ineq(0, -1, 0), ineq(0, 0, -1), ineq(4, 1, 2), ineq(6, 3, 1)}
	same(t, "exercise 2: vertices", Vertices(sys, 2), "[(0, 0) (0, 2) (2, 0) (8/5, 6/5)]")
	six := []Ineq{
		ineq(0, 0, 0, -1), ineq(2, 1, 0, 1), ineq(2, 0, 1, 1),
		ineq(1, 1, 1, -1), ineq(0, -1, 0, 0), ineq(0, 0, -1, 0),
	}
	out := Eliminate(six, 2)
	same(t, "exercise 6: rows", len(out), 6)
	t.Logf("%v", out)
	same(t, "exercise 6: vertices", Vertices(out, 2), "[(0, 0) (0, 3/2) (3/2, 0) (1, 1)]")
	for _, i := range []int{2, 4} {
		var rest []Ineq
		for j, q := range out {
			if j != i {
				rest = append(rest, q)
			}
		}
		same(t, fmt.Sprintf("exercise 6: without row %d", i), Vertices(rest, 2), "[(0, 0) (0, 3/2) (3/2, 0) (1, 1)]")
	}
}

// The region of the figure in Section 3.2 and its projection.
func TestFigureElimination(t *testing.T) {
	sys := []Ineq{ineq(0, 0, -1), ineq(1, 1, -1), ineq(3, 1, 1), ineq(2, -1, 2)}
	same(t, "corners of the region", Vertices(sys, 2), "[(1, 0) (-2, 0) (2, 1) (4/3, 5/3)]")
	same(t, "rows after elimination of t", Eliminate(sys, 1), "[(1).x <= 3 (2).x <= 4 (-1).x <= 2 (1).x <= 4]")
}
