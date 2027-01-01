package collineations

import "testing"

func field(t *testing.T, q int) *Field {
	t.Helper()
	f, err := NewField(q)
	if err != nil {
		t.Fatal(err)
	}
	return f
}

func identity(n int) Matrix {
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]int, n)
		a[i][i] = 1
	}
	return a
}

// The tables of each field: addition and multiplication are associative and distributive, and the Frobenius map is
// an automorphism of order e.
func TestFields(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9} {
		f := field(t, q)
		for a := range q {
			for b := range q {
				if f.Frob(f.Add(a, b), 1) != f.Add(f.Frob(a, 1), f.Frob(b, 1)) || f.Frob(f.Mul(a, b), 1) != f.Mul(f.Frob(a, 1), f.Frob(b, 1)) {
					t.Errorf("F_%d: the Frobenius map is not a homomorphism at %d, %d", q, a, b)
				}
				for c := range q {
					if f.Mul(f.Mul(a, b), c) != f.Mul(a, f.Mul(b, c)) || f.Mul(a, f.Add(b, c)) != f.Add(f.Mul(a, b), f.Mul(a, c)) {
						t.Errorf("F_%d: the laws fail at %d, %d, %d", q, a, b, c)
					}
				}
			}
			if f.Frob(a, f.E) != a {
				t.Errorf("F_%d: the Frobenius map to the power %d moves %d", q, f.E, a)
			}
		}
		if _, err := NewField(6); err == nil {
			t.Errorf("there is no field with 6 elements")
		}
	}
}

// Section 4.1: P^2(F_4) has 120960 collineations, and 60480 of them come from matrices. The squaring map is a
// collineation that fixes the seven points with coordinates in F_2 and does not come from a matrix.
func TestPlaneFour(t *testing.T) {
	f := field(t, 4)
	s, g := Plane(f)
	if len(s.Points) != 21 || len(g.Lines) != 21 {
		t.Fatalf("P^2(F_4) has %d points and %d lines", len(s.Points), len(g.Lines))
	}
	semi := s.SemilinearPerms()
	outside := 0
	n := g.Collineations(func(p Perm) {
		if !Contains(semi, p) {
			outside++
		}
	})
	if n != 120960 || outside != 0 {
		t.Errorf("P^2(F_4) has %d collineations, %d of them not semilinear; want 120960 and 0", n, outside)
	}
	lin := s.LinearPerms()
	if len(lin) != 60480 || len(semi) != 120960 {
		t.Errorf("|PGL_3(4)| = %d and |PGammaL_3(4)| = %d; want 60480 and 120960", len(lin), len(semi))
	}
	sq := s.Semilinear(identity(3), 1)
	if !s.IsCollineation(sq) || Contains(lin, sq) || FixedPoints(sq) != 7 {
		t.Errorf("the squaring map: collineation %v, from a matrix %v, %d fixed points", s.IsCollineation(sq), Contains(lin, sq), FixedPoints(sq))
	}
}

// The numbers of collineations of P^2(F_2) and P^2(F_3) by the search, and from matrices.
func TestSmallPlanes(t *testing.T) {
	for _, c := range []struct{ q, want int }{{2, 168}, {3, 5616}} {
		s, g := Plane(field(t, c.q))
		if n := g.Collineations(nil); n != c.want {
			t.Errorf("P^2(F_%d) has %d collineations; want %d", c.q, n, c.want)
		}
		if n := len(s.LinearPerms()); n != c.want {
			t.Errorf("|PGL_3(%d)| = %d; want %d", c.q, n, c.want)
		}
	}
}

// Corollary fprj-order: the formula for |PGL_n(q)|, and |PGammaL_3(q)| for q = 4, 8, 9.
func TestOrders(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9} {
		for n := 2; n <= 4; n++ {
			if OrderPGL(n, q) != OrderPGL2(n, q) {
				t.Errorf("n = %d, q = %d: %d and %d", n, q, OrderPGL(n, q), OrderPGL2(n, q))
			}
		}
	}
	for _, c := range []struct{ q, want int }{{2, 168}, {3, 5616}, {4, 120960}, {5, 372000}, {7, 5630688}, {8, 49448448}, {9, 84913920}} {
		if n, err := OrderPGammaL(3, c.q); err != nil || n != c.want {
			t.Errorf("|PGammaL_3(%d)| = %d; want %d", c.q, n, c.want)
		}
	}
	for _, q := range []int{2, 3, 4} {
		if n := len(NewSpace(field(t, q), 3).LinearPerms()); n != OrderPGL(3, q) {
			t.Errorf("the matrices over F_%d give %d maps; want %d", q, n, OrderPGL(3, q))
		}
	}
}

// Exercise: the map x -> x^3 on the coordinates is a collineation of P^2(F_9), since it is the Frobenius map.
func TestCubesNine(t *testing.T) {
	f := field(t, 9)
	s := NewSpace(f, 3)
	if len(s.Points) != 91 {
		t.Fatalf("P^2(F_9) has %d points", len(s.Points))
	}
	cube := make(Perm, len(s.Points))
	for i, v := range s.Points {
		cube[i] = s.Index([]int{f.Pow(v[0], 3), f.Pow(v[1], 3), f.Pow(v[2], 3)})
	}
	if !s.IsCollineation(cube) || FixedPoints(cube) != 13 {
		t.Errorf("the cubes on P^2(F_9): collineation %v, %d fixed points", s.IsCollineation(cube), FixedPoints(cube))
	}
	sq := make(Perm, len(s.Points)) // x -> x^2 is not a bijection of F_9, so check that the map on points is not one
	seen := map[int]bool{}
	for i, v := range s.Points {
		sq[i] = s.Index([]int{f.Pow(v[0], 2), f.Pow(v[1], 2), f.Pow(v[2], 2)})
		seen[sq[i]] = true
	}
	if len(seen) == len(s.Points) {
		t.Errorf("the squares give a bijection of P^2(F_9)")
	}
	if n := FixedPoints(sq); n != 7 {
		t.Errorf("the squares on P^2(F_9): %d fixed points", n)
	}
}

// Section 4.4: PGL is simply transitive on ordered frames over a field.
func TestFrames(t *testing.T) {
	for _, c := range []struct{ q, n, want int }{{2, 2, 6}, {3, 2, 24}, {5, 2, 120}, {2, 3, 168}, {3, 3, 5616}, {4, 3, 60480}} {
		s := NewSpace(field(t, c.q), c.n)
		if got := s.OrderedFrames(); got != c.want || got != OrderPGL(c.n, c.q) {
			t.Errorf("P(F_%d^%d) has %d ordered frames; want %d", c.q, c.n, got, c.want)
		}
	}
}

// Exercise: the matrix that maps the standard frame of P^2(F_5) to [1:1:0], [0:1:1], [1:0:1], [1:2:2], and the
// number of matrices that do this.
func TestFrameFive(t *testing.T) {
	f := field(t, 5)
	s := NewSpace(f, 3)
	from := [][]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {1, 1, 1}}
	to := [][]int{{1, 1, 0}, {0, 1, 1}, {1, 0, 1}, {1, 2, 2}}
	maps := func(a Matrix) bool {
		for i := range from {
			if s.Index(f.Apply(a, from[i])) != s.Index(to[i]) {
				return false
			}
		}
		return true
	}
	if a := (Matrix{{3, 0, 3}, {3, 4, 0}, {0, 4, 3}}); f.Det(a) == 0 || !maps(a) {
		t.Errorf("the matrix of the solution does not map the frame")
	}
	count := 0
	f.Matrices(3, func(a Matrix) bool {
		if maps(a) {
			count++
		}
		return true
	})
	if count != 4 {
		t.Errorf("%d matrices map the frame; want 4", count)
	}
}

// Section 4.5: the elations of P^1(F_3) are eight maps with one fixed point each, and they generate A_4. Over small
// fields the elations generate the image of SL.
func TestElations(t *testing.T) {
	s := NewSpace(field(t, 3), 2)
	el := s.Elations()
	if len(el) != 8 {
		t.Errorf("P^1(F_3) has %d elations other than the identity; want 8", len(el))
	}
	for _, p := range el {
		if FixedPoints(p) != 1 || !IsEven(p) {
			t.Errorf("the elation %v has %d fixed points, even %v", p, FixedPoints(p), IsEven(p))
		}
	}
	if g := Generate(el); len(g) != 12 {
		t.Errorf("the elations of P^1(F_3) generate %d maps; want 12", len(g))
	}
	for _, c := range []struct{ q, n, elations, group int }{
		{2, 2, 3, 6}, {3, 2, 8, 12}, {4, 2, 15, 60}, {5, 2, 24, 60}, {7, 2, 48, 168},
		{2, 3, 21, 168}, {3, 3, 104, 5616},
	} {
		s := NewSpace(field(t, c.q), c.n)
		el := s.Elations()
		g := Generate(el)
		sl := s.SpecialPerms()
		same := len(g) == len(sl)
		for k := range g {
			if _, ok := sl[k]; !ok {
				same = false
			}
		}
		if len(el) != c.elations || len(g) != c.group || !same {
			t.Errorf("P(F_%d^%d): %d elations, group %d, image of SL %d; want %d and %d", c.q, c.n, len(el), len(g), len(sl), c.elations, c.group)
		}
	}
}

// Exercise: x -> x + a and x -> x + b are conjugate in PSL_2(5) exactly when b/a is a square.
func TestTranslationsFive(t *testing.T) {
	f := field(t, 5)
	s := NewSpace(f, 2)
	psl, pgl := s.SpecialPerms(), s.LinearPerms()
	tr := func(a int) Perm { return s.Semilinear(Matrix{{1, a}, {0, 1}}, 0) }
	for b := 1; b < 5; b++ {
		if Conjugate(psl, tr(1), tr(b)) != f.IsSquare(b) || !Conjugate(pgl, tr(1), tr(b)) {
			t.Errorf("b = %d: conjugate in PSL %v, in PGL %v", b, Conjugate(psl, tr(1), tr(b)), Conjugate(pgl, tr(1), tr(b)))
		}
	}
}

// Section 4.6: every bijection of P^1(F_q) for q <= 4 comes from a semilinear map, but not for q = 5; harmonic
// quadruples over F_3, F_5 and F_7; no harmonic quadruple in characteristic 2.
func TestLines(t *testing.T) {
	for _, c := range []struct{ q, want int }{{2, 6}, {3, 24}, {4, 120}, {5, 120}, {7, 336}, {8, 1512}, {9, 1440}} {
		if n := len(NewSpace(field(t, c.q), 2).SemilinearPerms()); n != c.want {
			t.Errorf("|PGammaL_2(%d)| = %d; want %d", c.q, n, c.want)
		}
	}
	if h := NewSpace(field(t, 3), 2).Harmonic(); len(h) != 24 {
		t.Errorf("P^1(F_3) has %d ordered harmonic quadruples; want all 24", len(h))
	}
	for _, c := range []struct{ q, want int }{{3, 24}, {5, 120}, {7, 336}} {
		if n := NewSpace(field(t, c.q), 2).HarmonicPerms(); n != c.want {
			t.Errorf("%d bijections of P^1(F_%d) keep harmonic quadruples; want %d", n, c.q, c.want)
		}
	}
	for _, q := range []int{2, 4, 8} {
		if h := NewSpace(field(t, q), 2).Harmonic(); len(h) != 0 {
			t.Errorf("P^1(F_%d) has %d harmonic quadruples; want 0", q, len(h))
		}
	}
	// the quadruple x, -x; 1, x^2 is harmonic when x != 0 and x^2 != 1
	for _, q := range []int{3, 5, 7, 9} {
		f := field(t, q)
		s := NewSpace(f, 2)
		pt := func(x int) int { return s.Index([]int{x, 1}) }
		for x := 1; x < q; x++ {
			if f.Mul(x, x) == 1 {
				continue
			}
			if s.CrossRatio(pt(x), pt(f.Neg(x)), pt(1), pt(f.Mul(x, x))) != f.Neg(1) {
				t.Errorf("F_%d: x = %d gives no harmonic quadruple", q, x)
			}
		}
	}
}

// Section 4.7: the polarities of P^2(F_2), and forms with their absolute points.
func TestPolarities(t *testing.T) {
	f := field(t, 2)
	_, g := Plane(f)
	bad := 0
	n := g.Polarities(func(alpha Perm) {
		var abs []int
		for p, l := range alpha {
			if g.Lines[l]>>p&1 == 1 {
				abs = append(abs, p)
			}
		}
		if len(abs) != 3 || g.join[abs[0]][abs[1]] != g.join[abs[0]][abs[2]] {
			bad++
		}
	})
	if n != 28 || n != f.SymmetricInvertible(3) || bad != 0 {
		t.Errorf("P^2(F_2) has %d polarities, %d symmetric matrices, %d without three collinear absolute points", n, f.SymmetricInvertible(3), bad)
	}
	for _, c := range []struct {
		name     string
		q, n     int
		b        Form
		reflex   bool
		absolute int
	}{
		{"symmetric, F_3", 3, 3, Form{A: identity(3)}, true, 4},
		{"Hermitian, F_4", 4, 3, Form{A: identity(3), K: 1}, true, 9},
		{"alternating, F_2^4", 2, 4, Form{A: Matrix{{0, 1, 0, 0}, {1, 0, 0, 0}, {0, 0, 0, 1}, {0, 0, 1, 0}}}, true, 15},
		{"alternating, F_3^4", 3, 4, Form{A: Matrix{{0, 1, 0, 0}, {2, 0, 0, 0}, {0, 0, 0, 1}, {0, 0, 2, 0}}}, true, 40},
		{"exercise, F_7", 7, 3, Form{A: Matrix{{1, 1, 0}, {0, 1, 0}, {0, 0, 1}}}, false, 8},
	} {
		s := NewSpace(field(t, c.q), c.n)
		if s.Reflexive(c.b) != c.reflex || s.Absolute(c.b) != c.absolute {
			t.Errorf("%s: reflexive %v, %d absolute points", c.name, s.Reflexive(c.b), s.Absolute(c.b))
		}
	}
}

// Section 4.8: the bijections of small affine spaces that map lines onto lines.
func TestAffine(t *testing.T) {
	for _, c := range []struct{ q, n, want int }{{2, 2, 24}, {2, 3, 40320}, {3, 2, 432}, {4, 2, 5760}} {
		f := field(t, c.q)
		g := AffineSpace(f, c.n)
		size := len(g.through)
		agl := size * OrderGL(c.n, c.q) * f.E
		if got := g.Collineations(nil); got != c.want {
			t.Errorf("F_%d^%d: %d bijections keep lines; want %d (the affine semilinear maps are %d)", c.q, c.n, got, c.want, agl)
		}
	}
}
