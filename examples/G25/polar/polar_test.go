package polar

import (
	"maps"
	"slices"
	"testing"
)

var names = map[Kind]string{Alternating: "alternating", Hyperbolic: "hyperbolic", Parabolic: "parabolic",
	Elliptic: "elliptic", HermitianEven: "Hermitian 2n", HermitianOdd: "Hermitian 2n+1"}

// TestField checks the field laws for each field of the package.
func TestField(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 9} {
		f := NewField(q)
		for x := range q {
			if f.Add(x, f.Neg(x)) != 0 || (x != 0 && f.Mul(x, f.Inv(x)) != 1) {
				t.Errorf("q=%d: no inverse of %d", q, x)
			}
			if r := isqrt(q); r*r == q && (f.Sigma(f.Sigma(x)) != x || (x > 1 && x < r && f.Sigma(x) != x)) {
				t.Errorf("q=%d: sigma is wrong at %d", q, x)
			}
			for y := range q {
				for z := range q {
					if f.Mul(x, f.Add(y, z)) != f.Add(f.Mul(x, y), f.Mul(x, z)) ||
						f.Mul(x, f.Mul(y, z)) != f.Mul(f.Mul(x, y), z) || f.Add(x, f.Add(y, z)) != f.Add(f.Add(x, y), z) {
						t.Errorf("q=%d: a law fails at %d %d %d", q, x, y, z)
					}
				}
			}
		}
	}
}

// TestCounts checks thm:shlt-counts for the six families over F_q, q <= 4, in ranks 2 and 3: the rank, the number of
// points and the number of maximal singular subspaces. It also gives the table of exr:shlt-compute-counts.
func TestCounts(t *testing.T) {
	for _, n := range []int{2, 3} {
		for _, kind := range []Kind{Alternating, Hyperbolic, Parabolic, Elliptic, HermitianEven, HermitianOdd} {
			for _, q := range []int{2, 3, 4} {
				if kind >= HermitianEven && q != 4 {
					continue
				}
				s := Make(New(kind, n, q))
				r, pts, max := s.Rank(), len(s.Points), len(s.Subspaces(n))
				if r != n || pts != Points(kind, n, q) || max != MaximalCount(kind, n, q) {
					t.Errorf("%s n=%d q=%d: rank %d, %d points, %d maximal", names[kind], n, q, r, pts, max)
				}
				t.Logf("%-15s n=%d q=%d: %5d points, %6d maximal", names[kind], n, q, pts, max)
			}
		}
	}
}

// TestAxioms checks thm:shlt-forms, with prop:shlt-rank-two in rank 2: the singular points and lines of each family
// form a polar space, and in rank 2 a point off a line is collinear with exactly one of its points.
func TestAxioms(t *testing.T) {
	for _, n := range []int{2, 3} {
		for _, kind := range []Kind{Alternating, Hyperbolic, Parabolic, Elliptic, HermitianEven, HermitianOdd} {
			for _, q := range []int{2, 3, 4} {
				if (kind >= HermitianEven && q != 4) || (n == 3 && q > 2) {
					continue
				}
				g := Make(New(kind, n, q)).Geometry()
				if err := Axioms(g); err != nil {
					t.Errorf("%s n=%d q=%d: %v", names[kind], n, q, err)
				}
				if n == 2 && !exactlyOne(g) {
					t.Errorf("%s q=%d: a point sees all points of a line", names[kind], q)
				}
			}
		}
	}
}

// exactlyOne says that each point off a line is collinear with exactly one point of the line.
func exactlyOne(g Geometry) bool {
	col := make([][]bool, g.Points)
	for p := range col {
		col[p] = make([]bool, g.Points)
	}
	for _, l := range g.Lines {
		for _, a := range l {
			for _, b := range l {
				col[a][b] = true
			}
		}
	}
	for _, l := range g.Lines {
		for p := range g.Points {
			k := 0
			for _, a := range l {
				if col[p][a] {
					k++
				}
			}
			if !slices.Contains(l, p) && k != 1 {
				return false
			}
		}
	}
	return true
}

// TestSymmetricCharTwo checks exr:shlt-symmetric-char-two: for B(x, y) = x1 y1 + x2 y2 over F_2 the vectors with
// B(x, x) = 0 are 0 and (1, 1), and they form a subspace.
func TestSymmetricCharTwo(t *testing.T) {
	var zero [][2]int
	for x1 := range 2 {
		for x2 := range 2 {
			if (x1*x1+x2*x2)%2 == 0 {
				zero = append(zero, [2]int{x1, x2})
			}
		}
	}
	if !slices.Equal(zero, [][2]int{{0, 0}, {1, 1}}) {
		t.Errorf("vectors with B(x, x) = 0: %v", zero)
	}
	// x^2 + xy + y^2 over F_2 has no nonzero zero (exr:shlt-anisotropic).
	f := NewField(2)
	g := Quadratic(f, [][]int{{1, 1}, {0, 1}})
	if s := Make(g); len(s.Points) != 0 {
		t.Errorf("x^2 + xy + y^2 has %d singular points", len(s.Points))
	}
}

// TestExamples checks the numbers of the worked examples: the grid over F_3, the alternating form on F_2^4, the
// Hermitian surface over F_4, the quadric in P^5(F_2) and the residue of one of its points, and the quadric of
// exr:shlt-count-p5.
func TestExamples(t *testing.T) {
	for _, c := range []struct {
		name              string
		g                 Form
		points, lines, rk int
	}{
		{"grid over F_3", New(Hyperbolic, 2, 3), 16, 8, 2},
		{"alternating on F_2^4", New(Alternating, 2, 2), 15, 15, 2},
		{"Hermitian surface over F_4", New(HermitianEven, 2, 4), 45, 27, 2},
		{"quadric in P^5(F_2)", New(Hyperbolic, 3, 2), 35, 105, 3},
		{"hyperbolic quadric in P^5(F_3)", New(Hyperbolic, 3, 3), 130, 520, 3},
	} {
		s := Make(c.g)
		if len(s.Points) != c.points || len(s.Subspaces(2)) != c.lines || s.Rank() != c.rk {
			t.Errorf("%s: %d points, %d lines, rank %d", c.name, len(s.Points), len(s.Subspaces(2)), s.Rank())
		}
	}
	// The alternating form on F_2^4: each point is on 3 lines, each line has 3 points.
	g := Make(New(Alternating, 2, 2)).Geometry()
	for p := range g.Points {
		if on(g, p) != 3 {
			t.Errorf("doily: point %d is on %d lines", p, on(g, p))
		}
	}
	// The quadric in P^5(F_2) has 30 planes; the residue of a point is a 3 by 3 grid.
	s := Make(New(Hyperbolic, 3, 2))
	if len(s.Maximal()) != 30 {
		t.Errorf("%d planes", len(s.Maximal()))
	}
	for p := range s.Points {
		r := s.Residue(p)
		if r.Points != 9 || len(r.Lines) != 6 || !exactlyOne(r) {
			t.Errorf("residue of %d: %d points, %d lines", p, r.Points, len(r.Lines))
		}
		for x := range r.Points {
			if on(r, x) != 2 {
				t.Errorf("residue of %d: a point on %d lines", p, on(r, x))
			}
		}
	}
	// prop:shlt-residue in one case: the residue of a point of the parabolic quadric in P^6(F_2) is a polar space of
	// rank 2 with 15 points and 15 lines.
	s = Make(New(Parabolic, 3, 2))
	r := s.Residue(0)
	if err := Axioms(r); err != nil || r.Points != 15 || len(r.Lines) != 15 {
		t.Errorf("residue in the parabolic quadric: %v, %d points, %d lines", err, r.Points, len(r.Lines))
	}
}

func on(g Geometry, p int) int {
	k := 0
	for _, l := range g.Lines {
		if slices.Contains(l, p) {
			k++
		}
	}
	return k
}

// TestTower checks the example of sec:shlt-opening: for q odd the quadric x^2 + y^2 = z^2 + w^2 in P^3(F_q) has
// (q+1)^2 points and 2(q+1) lines; q(q+1) of the points have w != 0, and each point is on two lines.
func TestTower(t *testing.T) {
	for _, q := range []int{3, 5, 7, 9} {
		f := NewField(q)
		m := f.Neg(1)
		s := Make(Quadratic(f, [][]int{{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, m, 0}, {0, 0, 0, m}}))
		g := s.Geometry()
		affine := 0
		for _, x := range s.Points {
			if x[3] != 0 {
				affine++
			}
		}
		if len(s.Points) != (q+1)*(q+1) || len(g.Lines) != 2*(q+1) || affine != q*(q+1) || !exactlyOne(g) {
			t.Errorf("q=%d: %d points, %d lines, %d with w != 0", q, len(s.Points), len(g.Lines), affine)
		}
		for p := range g.Points {
			if on(g, p) != 2 {
				t.Errorf("q=%d: point %d on %d lines", q, p, on(g, p))
			}
		}
	}
}

// TestTwoFamilies checks thm:shlt-two-families for x1 y1 + ... + xn yn: the relation is an equivalence with two
// classes of the same size, and each totally singular subspace of dimension n-1 lies in exactly two maximal ones,
// one in each class. It also checks part 4, the rule on two disjoint maximal subspaces.
func TestTwoFamilies(t *testing.T) {
	for _, c := range [][2]int{{2, 2}, {2, 3}, {3, 2}, {3, 3}, {4, 2}} {
		n, q := c[0], c[1]
		s := Make(New(Hyperbolic, n, q))
		m := s.Maximal()
		class, err := Families(m, n, q)
		if err != nil {
			t.Fatalf("n=%d q=%d: %v", n, q, err)
		}
		k := 0
		for _, x := range class {
			k += x
		}
		if 2*k != len(m) {
			t.Errorf("n=%d q=%d: classes of sizes %d and %d", n, q, len(m)-k, k)
		}
		for _, u := range s.Subspaces(n - 1) {
			e := s.Span(u)
			var in []int
			for i, w := range m {
				if sub(e, w) {
					in = append(in, class[i])
				}
			}
			if len(in) != 2 || in[0] == in[1] {
				t.Errorf("n=%d q=%d: a subspace of dimension n-1 in maximal ones of classes %v", n, q, in)
			}
		}
		// Two disjoint maximal subspaces are in the same class when n is even, in different classes when n is odd.
		for i := range m {
			for j := range m {
				if common(m[i], m[j]) == 0 && (class[i] == class[j]) != (n%2 == 0) {
					t.Errorf("n=%d q=%d: disjoint maximal subspaces %d, %d", n, q, i, j)
				}
			}
		}
	}
}

// TestKlein checks thm:shlt-klein over F_2, F_3 and F_4: the Plucker map is a bijection from the lines of P^3(F_q) to
// the points of the Klein quadric, two lines meet exactly when their images are collinear, the lines through a point
// and the lines in a plane go to maximal subspaces, and these two kinds are the two families.
func TestKlein(t *testing.T) {
	for _, q := range []int{2, 3, 4} {
		f := NewField(q)
		s := Make(Klein(f))
		lines := Lines(f)
		if len(lines) != (q*q+1)*(q*q+q+1) || len(s.Points) != len(lines) {
			t.Fatalf("q=%d: %d lines, %d points of the quadric", q, len(lines), len(s.Points))
		}
		img := make([]int, len(lines))
		seen := map[int]bool{}
		for i, l := range lines {
			img[i] = s.Index(Plucker(f, l[0], l[1]))
			if img[i] < 0 || seen[img[i]] {
				t.Fatalf("q=%d: line %d goes to %d", q, i, img[i])
			}
			seen[img[i]] = true
		}
		for i, l := range lines {
			for j, k := range lines {
				if Meet(f, l[0], l[1], k[0], k[1]) != s.Perp(img[i], img[j]) {
					t.Errorf("q=%d: lines %d and %d", q, i, j)
				}
			}
		}
		m := s.Maximal()
		class, err := Families(m, 3, q)
		if err != nil {
			t.Fatal(err)
		}
		// the points of P^3 are the nonzero vectors with first nonzero coordinate 1; a plane is the kernel of such a
		// vector h, so a line lies in the plane when h.u = h.v = 0
		pts := Make(Form{F: f, M: 4, Kind: Alternating, c: grid(4, 4)}).Points
		dot := func(h, u []int) int {
			d := 0
			for i := range 4 {
				d = f.Add(d, f.Mul(h[i], u[i]))
			}
			return d
		}
		kinds := map[string]map[int]bool{"point": {}, "plane": {}}
		for _, p := range pts {
			var star, flat []int
			for i, l := range lines {
				if On(f, p, l[0], l[1]) {
					star = append(star, img[i])
				}
				if dot(p, l[0]) == 0 && dot(p, l[1]) == 0 {
					flat = append(flat, img[i])
				}
			}
			slices.Sort(star)
			slices.Sort(flat)
			for name, set := range map[string][]int{"point": star, "plane": flat} {
				i := slices.IndexFunc(m, func(w []int) bool { return slices.Equal(w, set) })
				if i < 0 {
					t.Fatalf("q=%d: the lines of a %s are not a maximal subspace", q, name)
				}
				kinds[name][class[i]] = true
			}
		}
		if len(kinds["point"]) != 1 || len(kinds["plane"]) != 1 || kinds["point"][0] == kinds["plane"][0] {
			t.Errorf("q=%d: the classes are %v", q, kinds)
		}
	}
}

// TestFormulas checks the formulas against the examples of sec:shlt-counts.
func TestFormulas(t *testing.T) {
	for _, c := range []struct {
		kind             Kind
		n, q, pts, count int
	}{
		{HermitianEven, 2, 4, 45, 27}, {Hyperbolic, 3, 2, 35, 30}, {Alternating, 2, 2, 15, 15}, {Hyperbolic, 2, 3, 16, 8},
		{Elliptic, 2, 2, 27, 45}, {Parabolic, 2, 2, 15, 15}, {Hyperbolic, 2, 2, 9, 6},
	} {
		if Points(c.kind, c.n, c.q) != c.pts || MaximalCount(c.kind, c.n, c.q) != c.count {
			t.Errorf("%s n=%d q=%d: %d, %d", names[c.kind], c.n, c.q, Points(c.kind, c.n, c.q),
				MaximalCount(c.kind, c.n, c.q))
		}
	}
}

// TestPlanesMeet checks ex:shlt-planes-meet: in the hyperbolic quadric of rank 3 over F_2, a plane meets the 14 other
// planes of its class in a point, 7 planes of the other class in a line, and the last 8 not at all.
func TestPlanesMeet(t *testing.T) {
	s := Make(New(Hyperbolic, 3, 2))
	m := s.Maximal()
	class, err := Families(m, 3, 2)
	if err != nil {
		t.Fatal(err)
	}
	for i := range m {
		count := map[[2]int]int{}
		for j := range m {
			if j != i {
				same := 0
				if class[i] == class[j] {
					same = 1
				}
				count[[2]int{same, Dim(common(m[i], m[j]), 2)}]++
			}
		}
		want := map[[2]int]int{{1, 1}: 14, {0, 2}: 7, {0, 0}: 8}
		if len(m) != 30 || !maps.Equal(count, want) {
			t.Fatalf("plane %d of %d: %v", i, len(m), count)
		}
	}
}

// TestRegulus checks ex:shlt-regulus: the lines of P^3(F_q) that meet <e1, e2>, <e3, e4> and <e1 + e3, e2 + e4> are the
// q + 1 lines <s e1 + t e2, s e3 + t e4>.
func TestRegulus(t *testing.T) {
	for _, q := range []int{2, 3, 4} {
		f := NewField(q)
		given := [][2][]int{{{1, 0, 0, 0}, {0, 1, 0, 0}}, {{0, 0, 1, 0}, {0, 0, 0, 1}}, {{1, 0, 1, 0}, {0, 1, 0, 1}}}
		var found [][]int
		for _, l := range Lines(f) {
			ok := true
			for _, g := range given {
				ok = ok && Meet(f, l[0], l[1], g[0], g[1])
			}
			if ok {
				found = append(found, Plucker(f, l[0], l[1]))
			}
		}
		if len(found) != q+1 {
			t.Fatalf("q=%d: %d transversals", q, len(found))
		}
		for x := range q + 1 {
			s, u := 1, x
			if x == q {
				s, u = 0, 1
			}
			p := Plucker(f, []int{s, u, 0, 0}, []int{0, 0, s, u})
			if !slices.ContainsFunc(found, func(x []int) bool { return Rank(f, x, p) == 1 }) {
				t.Errorf("q=%d: the line for (%d:%d) is not a transversal", q, s, u)
			}
		}
	}
}
