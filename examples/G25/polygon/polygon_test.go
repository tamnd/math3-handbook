package polygon

import (
	"fmt"
	"slices"
	"testing"
)

func power(q, k int) int {
	r := 1
	for range k {
		r *= q
	}
	return r
}

// TestField checks the field laws for each field of the package.
func TestField(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 9} {
		f := NewField(q)
		for x := range q {
			if f.Add(x, f.Neg(x)) != 0 || (x != 0 && f.Mul(x, f.Inv(x)) != 1) {
				t.Errorf("q=%d: no inverse of %d", q, x)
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

// TestPairs checks Section 8.1 and ex:gpol-pairs-layers: 15 points and 15 lines, three points on each line and three
// lines on each point, diameter 4 and girth 8, and the layers 1, 3, 6, 12, 8 from a point. It also checks
// prop:gpol-doily on this example: the quadrangle is W(3,2).
func TestPairs(t *testing.T) {
	g, _ := Pairs()
	s, u, ok := g.Order()
	a := g.Graph()
	if g.Points != 15 || len(g.Lines) != 15 || !ok || s != 2 || u != 2 || a.Diameter() != 4 || a.Girth() != 8 {
		t.Errorf("pairs: %d points, %d lines, order (%d,%d) %v, diameter %d, girth %d", g.Points, len(g.Lines), s, u,
			ok, a.Diameter(), a.Girth())
	}
	for v := range a {
		if l := a.Layers(v); !slices.Equal(l, []int{1, 3, 6, 12, 8}) {
			t.Errorf("pairs: layers %v from %d", l, v)
		}
	}
	if !g.Thick(4) {
		t.Errorf("pairs: not a generalized quadrangle")
	}
	w := Classical(W, 2)
	if w.Points != 15 || len(w.Lines) != 15 || !w.Thick(4) || fmt.Sprint(w.Traces(4)) != fmt.Sprint(g.Traces(4)) {
		t.Errorf("W(3,2) and the pairs do not agree")
	}
}

// TestSmall checks def:gpol-polygon and prop:gpol-thick on the small cases: the ordinary n-gons are weak and not
// thick, a grid with s >= 2 is a weak quadrangle of order (s,1) that is not thick, and so is its dual of order
// (1,s); the complete bipartite graphs are weak 2-gons. It also checks that the thin and the grid cases have no cycle
// of length 2n+2 where the text says so: the girth alone cannot see this, so it counts the cycles of length 10 in the
// grid of order (2,1).
func TestSmall(t *testing.T) {
	for n := 2; n <= 8; n++ {
		g := Ordinary(n)
		if !g.Weak(n) || g.Thick(n) {
			t.Errorf("the ordinary %d-gon", n)
		}
	}
	for s := 1; s <= 4; s++ {
		g := Grid(s)
		a, b, ok := g.Order()
		d := g.Dual()
		c, e, ok2 := d.Order()
		if !g.Weak(4) || g.Thick(4) || !d.Weak(4) || d.Thick(4) || !ok || !ok2 || a != s || b != 1 || c != 1 || e != s {
			t.Errorf("the grid of order (%d,1)", s)
		}
	}
	for m := 2; m <= 4; m++ {
		// all m points on all m lines: the complete bipartite graph K(m,m)
		g := Geometry{Points: m}
		for range m {
			l := []int{}
			for p := range m {
				l = append(l, p)
			}
			g.Lines = append(g.Lines, l)
		}
		if !g.Weak(2) || g.Thick(2) != (m >= 3) {
			t.Errorf("the complete bipartite graph with m = %d", m)
		}
	}
	if c := cycles(Grid(2).Graph(), 10); c != 0 {
		t.Errorf("the grid of order (2,1) has %d cycles of length 10", c)
	}
	if c := cycles(Classical(W, 2).Graph(), 10); c == 0 {
		t.Errorf("W(3,2) has no cycle of length 10")
	}
}

// cycles counts the cycles of length k in the graph, each once.
func cycles(a Graph, k int) int {
	count := 0
	var walk func(path []int, used []bool)
	walk = func(path []int, used []bool) {
		u := path[len(path)-1]
		for _, w := range a[u] {
			if len(path) == k && w == path[0] {
				count++
			}
			if len(path) < k && !used[w] && w > path[0] {
				used[w] = true
				walk(append(path, w), used)
				used[w] = false
			}
		}
	}
	for v := range a {
		used := make([]bool, len(a))
		used[v] = true
		walk([]int{v}, used)
	}
	return count / 2
}

// TestPlanes checks prop:gpol-three on P^2(F_q): a projective plane is a generalized 3-gon of order (q,q).
func TestPlanes(t *testing.T) {
	for _, q := range []int{2, 3, 4} {
		f := NewField(q)
		g, _, _ := Polar(f, 3, func([]int) bool { return true }, func(x, y []int) bool { return true })
		s, u, ok := g.Order()
		if !g.Thick(3) || !ok || s != q || u != q || g.Points != q*q+q+1 {
			t.Errorf("P^2(F_%d): order (%d,%d), %d points", q, s, u, g.Points)
		}
	}
}

// TestClassical checks prop:gpol-classical and prop:gpol-counts: the classical quadrangles have diameter 4, girth 8
// and the orders (q,1), (q,q), (q,q), (q,q^2), (q^2,q), (q^2,q^3), with the numbers of points and lines of
// prop:gpol-counts. The case (q,1) is weak and not thick.
func TestClassical(t *testing.T) {
	type c struct {
		kind  Kind
		q     int // the size of the field
		s, u  int
		thick bool
	}
	cases := []c{{QPlus, 2, 2, 1, false}, {QPlus, 3, 3, 1, false}, {W, 2, 2, 2, true}, {W, 3, 3, 3, true},
		{W, 4, 4, 4, true}, {Q4, 2, 2, 2, true}, {Q4, 3, 3, 3, true}, {Q4, 4, 4, 4, true},
		{QMinus, 2, 2, 4, true}, {QMinus, 3, 3, 9, true}, {Herm3, 4, 4, 2, true}, {Herm3, 9, 9, 3, true},
		{Herm4, 4, 4, 8, true}}
	names := map[Kind]string{W: "W(3,q)", Q4: "Q(4,q)", QPlus: "Q+(3,q)", QMinus: "Q-(5,q)", Herm3: "H(3,q^2)",
		Herm4: "H(4,q^2)"}
	for _, x := range cases {
		g := Classical(x.kind, x.q)
		s, u, ok := g.Order()
		pts, lines := (1+x.s)*(1+x.s*x.u), (1+x.u)*(1+x.s*x.u)
		if !ok || s != x.s || u != x.u || !g.Weak(4) || g.Thick(4) != x.thick || g.Points != pts ||
			len(g.Lines) != lines {
			t.Errorf("%s over F_%d: order (%d,%d) %v, %d points, %d lines", names[x.kind], x.q, s, u, ok, g.Points,
				len(g.Lines))
		}
		t.Logf("%-9s F_%d: order (%d,%d), %4d points, %4d lines", names[x.kind], x.q, s, u, g.Points, len(g.Lines))
	}
}

// TestDual checks thm:gpol-dual for q = 2, 3, 4, 5, 7, 9: the map of KleinMap is a duality from W(3,q) to Q(4,q),
// in odd and in even characteristic.
func TestDual(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 9} {
		if err := Dualize(q); err != nil {
			t.Error(err)
		}
	}
}

// TestSelfDual checks two facts of the notes: W(3,q) and Q(4,q) are isomorphic for q = 2 and q = 4 (the trace
// invariant is the same, and for q = 2 the pairs give the same quadrangle), and they are not isomorphic for q = 3,
// where the trace invariant differs.
func TestSelfDual(t *testing.T) {
	for _, q := range []int{2, 3, 4} {
		a, b := Classical(W, q).Traces(4), Classical(Q4, q).Traces(4)
		same := fmt.Sprint(a) == fmt.Sprint(b)
		if same != (q%2 == 0) {
			t.Errorf("q=%d: the traces of W are %v and the traces of Q(4,q) are %v", q, a, b)
		}
		t.Logf("q=%d: W %v, Q(4,q) %v", q, a, b)
	}
}

// TestQuadrangle24 checks ex:gpol-two-four: the quadrangle Q-(5,2) of order (2,4) has 27 points and 45 lines,
// layers 1, 5, 10, 40, 16 from a point, and each point is collinear with 10 others.
func TestQuadrangle24(t *testing.T) {
	g := Classical(QMinus, 2)
	a := g.Graph()
	for p := range g.Points {
		if l := a.Layers(p); !slices.Equal(l, []int{1, 5, 10, 40, 16}) {
			t.Errorf("Q-(5,2): layers %v", l)
		}
	}
	for j := range g.Lines {
		if l := a.Layers(g.Points + j); !slices.Equal(l, []int{1, 3, 12, 24, 32}) {
			t.Errorf("Q-(5,2): layers %v from a line", l)
		}
	}
}

// TestHigman checks thm:gpol-higman on the examples of the chapter: t <= s^2 and s <= t^2, with equality t = s^2 for
// Q-(5,q). It also checks the triads of exr:gpol-triads: in Q-(5,2), three pairwise noncollinear points have
// exactly s+1 = 3 common neighbours, and the numbers of exr:gpol-far-points: s^2 t points not collinear with a
// point.
func TestHigman(t *testing.T) {
	for _, kind := range []Kind{W, Q4, QMinus, Herm3} {
		for _, q := range []int{2, 3, 4} {
			if (kind == Herm3) != (q == 4) {
				continue
			}
			g := Classical(kind, q)
			s, u, _ := g.Order()
			if u > s*s || s > u*u {
				t.Errorf("Higman fails for (%d,%d)", s, u)
			}
		}
	}
	g := Classical(QMinus, 2)
	col := collinear(g)
	hist := map[int]int{}
	for x := range g.Points {
		far := 0
		for y := range g.Points {
			if y != x && !col[x][y] {
				far++
			}
		}
		if far != 2*2*4 {
			t.Errorf("Q-(5,2): %d points not collinear with %d", far, x)
		}
		for y := x + 1; y < g.Points; y++ {
			for z := y + 1; z < g.Points; z++ {
				if col[x][y] || col[x][z] || col[y][z] {
					continue
				}
				k := 0
				for w := range g.Points {
					if col[w][x] && col[w][y] && col[w][z] {
						k++
					}
				}
				hist[k]++
			}
		}
	}
	if len(hist) != 1 || hist[3] == 0 {
		t.Errorf("Q-(5,2): triads %v", hist)
	}
	t.Logf("Q-(5,2): triads by common neighbours %v", hist)
	w := Classical(W, 3)
	col = collinear(w)
	hist = map[int]int{}
	for x := range w.Points {
		for y := x + 1; y < w.Points; y++ {
			for z := y + 1; z < w.Points; z++ {
				if col[x][y] || col[x][z] || col[y][z] {
					continue
				}
				k := 0
				for v := range w.Points {
					if col[v][x] && col[v][y] && col[v][z] {
						k++
					}
				}
				hist[k]++
			}
		}
	}
	t.Logf("W(3,3): triads by common neighbours %v", hist)
}

// collinear returns the relation "equal or on a common line".
func collinear(g Geometry) [][]bool {
	col := make([][]bool, g.Points)
	for p := range col {
		col[p] = make([]bool, g.Points)
		col[p][p] = true
	}
	for _, l := range g.Lines {
		for _, a := range l {
			for _, b := range l {
				col[a][b] = true
			}
		}
	}
	return col
}

// TestHyperoval checks prop:gpol-hyperoval: for q = 2 and q = 4 the conic with its nucleus is a hyperoval, and the
// geometry is a weak quadrangle of order (q-1,q+1) with q^3 points and q^2(q+2) lines. For q = 2 it is the dual grid
// of order (1,3), and for q = 4 it is thick with 64 points and 96 lines; the layers are those of ex:gpol-three-five.
func TestHyperoval(t *testing.T) {
	for _, q := range []int{2, 4} {
		f := NewField(q)
		o := Conic(q)
		for i := range o {
			for j := i + 1; j < len(o); j++ {
				for k := j + 1; k < len(o); k++ {
					if Det3(f, o[i], o[j], o[k]) == 0 {
						t.Errorf("q=%d: three collinear points in the hyperoval", q)
					}
				}
			}
		}
		g := Hyperoval(q, o)
		s, u, ok := g.Order()
		if !ok || s != q-1 || u != q+1 || g.Points != q*q*q || len(g.Lines) != q*q*(q+2) || !g.Weak(4) ||
			g.Thick(4) != (q >= 4) {
			t.Errorf("q=%d: order (%d,%d), %d points, %d lines", q, s, u, g.Points, len(g.Lines))
		}
		if q == 4 {
			a := g.Graph()
			if l := a.Layers(0); !slices.Equal(l, []int{1, 6, 18, 90, 45}) {
				t.Errorf("q=4: layers %v from a point", l)
			}
			if l := a.Layers(g.Points); !slices.Equal(l, []int{1, 4, 20, 60, 75}) {
				t.Errorf("q=4: layers %v from a line", l)
			}
		}
	}
}

// TestFree checks thm:gpol-free and ex:gpol-free-pentagon on the first stages for n = 3, 4, 5. Each stage is
// bipartite, stage 0 has girth 2n+2, and the later stages have girth 2n. A pair of old vertices at distance d > n in
// a stage is at distance at most d-2 in the next stage, and no vertex loses a neighbour.
func TestFree(t *testing.T) {
	for _, n := range []int{3, 4, 5} {
		stages := Free(n, 3)
		for i, g := range stages {
			want := 2 * n
			if i == 0 {
				want = 2*n + 2
			}
			if !g.Bipartite() || g.Girth() != want {
				t.Errorf("n=%d stage %d: girth %d", n, i, g.Girth())
			}
			lo, hi := g.Degrees()
			t.Logf("n=%d stage %d: %d vertices, %d edges, degrees %d to %d", n, i, len(g), g.Edges(), lo, hi)
			if i == 0 {
				continue
			}
			old := stages[i-1]
			for x := range old {
				d, e := old.Dist(x), g.Dist(x)
				for y := range old {
					if d[y] > n && e[y] > d[y]-2 {
						t.Errorf("n=%d stage %d: the distance %d of %d and %d stays %d", n, i, d[y], x, y, e[y])
					}
					if e[y] > d[y] {
						t.Errorf("n=%d stage %d: a distance grows", n, i)
					}
				}
				if len(g[x]) < len(old[x]) {
					t.Errorf("n=%d stage %d: a vertex loses a neighbour", n, i)
				}
			}
		}
	}
	// the numbers of ex:gpol-free-pentagon
	s := Free(5, 2)
	if len(s[0]) != 12 || len(s[1]) != 30 || s[1].Edges() != 36 {
		t.Errorf("free pentagon: %d, %d vertices, %d edges", len(s[0]), len(s[1]), s[1].Edges())
	}
	pairs := 0
	for x := range s[1] {
		for _, d := range s[1].Dist(x)[x+1:] {
			if d == 6 {
				pairs++
			}
		}
	}
	if len(s[2]) != 30+3*pairs || s[2].Edges() != 36+4*pairs {
		t.Errorf("free pentagon: stage 2 has %d vertices", len(s[2]))
	}
	hist := map[int]int{}
	for x := range s[1] {
		for _, d := range s[1].Dist(x) {
			hist[d]++
		}
	}
	t.Logf("free pentagon: %d pairs at distance 6 in stage 1; ordered pairs by distance %v", pairs, hist)
	// the names of ex:gpol-free-pentagon: the path of {c_i, c_{i+6}} is c_i, u_i, m_i, u_{i+6}, c_{i+6}, and Free
	// numbers its new vertices 12+3i, 13+3i, 14+3i; the pairs at distance 6 are {m_i, m_{i+2}}, {u_j, m_{j+3}} and
	// {u_j, u_{j+4}}, and the pairs at distance 7 are {m_i, m_{i+3}}
	u := func(j int) int {
		j = (j%12 + 12) % 12
		if j < 6 {
			return 12 + 3*j
		}
		return 14 + 3*(j-6)
	}
	m := func(i int) int { return 13 + 3*((i%6+6)%6) }
	want := map[[2]int]int{}
	add := func(a, b, d int) { want[[2]int{min(a, b), max(a, b)}] = d }
	for i := range 6 {
		add(m(i), m(i+2), 6)
		add(m(i), m(i+3), 7)
	}
	for j := range 12 {
		add(u(j), m(j+3), 6)
		add(u(j), u(j+4), 6)
	}
	for x := range s[1] {
		d := s[1].Dist(x)
		for y := x + 1; y < len(s[1]); y++ {
			if d[y] > 5 && want[[2]int{x, y}] != d[y] || d[y] <= 5 && want[[2]int{x, y}] != 0 {
				t.Errorf("free pentagon: the pair %d, %d has distance %d", x, y, d[y])
			}
		}
	}
}

// TestOctonions checks thm:ndpl-doubling for the split octonions over F_2 (all pairs) and F_3 (a part of the pairs):
// N(xy) = N(x)N(y), x(xy) = x^2 y, (yx)x = y x^2, the conjugate of xy is conj(y) conj(x), and x conj(x) = N(x). It
// also checks that the polar form of N is nondegenerate, and that x^2 = -N(x) for x of trace 0.
func TestOctonions(t *testing.T) {
	for _, q := range []int{2, 3} {
		o := Oct{NewField(q)}
		all := o.Elements()
		step := 1
		if q == 3 {
			step = 37
		}
		one := [8]int{1, 0, 0, 1}
		scalar := func(c int) [8]int { return [8]int{c, 0, 0, c} }
		for i := 0; i < len(all); i += step {
			x := all[i]
			if o.Mul(x, o.Conj(x)) != scalar(o.Norm(x)) || o.Mul(x, one) != x {
				t.Errorf("q=%d: x conj(x) is not N(x)", q)
			}
			if o.Trace(x) == 0 && o.Mul(x, x) != scalar(o.F.Neg(o.Norm(x))) {
				t.Errorf("q=%d: x^2 is not -N(x) for trace 0", q)
			}
			for j := 0; j < len(all); j += step {
				y := all[j]
				xy := o.Mul(x, y)
				if o.Norm(xy) != o.F.Mul(o.Norm(x), o.Norm(y)) || o.Mul(x, xy) != o.Mul(o.Mul(x, x), y) ||
					o.Mul(o.Mul(y, x), x) != o.Mul(y, o.Mul(x, x)) || o.Conj(xy) != o.Mul(o.Conj(y), o.Conj(x)) {
					t.Errorf("q=%d: a law fails at %v %v", q, x, y)
				}
			}
		}
		// nondegenerate: for each basis vector e_i some basis vector e_j has N(e_i, e_j) != 0
		for i := range 8 {
			var e [8]int
			e[i] = 1
			ok := false
			for j := range 8 {
				var f [8]int
				f[j] = 1
				if o.Polar(e, f) != 0 {
					ok = true
				}
			}
			if !ok {
				t.Errorf("q=%d: the polar form is degenerate", q)
			}
		}
	}
}

// TestKernels checks lem:gpol-kernel, lem:gpol-no-plane and lem:gpol-kernel-products over F_2 and F_3: for each point x the
// space K_x has q^3 elements and contains x, the products yz of elements of K_x lie in <x>, and for two points the
// distance is 2, 4 or 6 as xy = 0, or xy != 0 and N(x,y) = 0, or N(x,y) != 0.
func TestKernels(t *testing.T) {
	for _, q := range []int{2, 3} {
		o := Oct{NewField(q)}
		g, pts := Hexagon(q)
		var v [][8]int
		for _, x := range o.Elements() {
			if o.Trace(x) == 0 {
				v = append(v, x)
			}
		}
		if len(v) != power(q, 7) {
			t.Errorf("q=%d: V has %d elements", q, len(v))
		}
		zero := [8]int{}
		for _, x := range pts {
			var k [][8]int
			for _, y := range v {
				if o.Mul(x, y) == zero {
					k = append(k, y)
				}
			}
			if len(k) != q*q*q || !slices.Contains(k, x) {
				t.Errorf("q=%d: K_x has %d elements", q, len(k))
			}
			for _, y := range k {
				for _, z := range k {
					p := o.Mul(y, z)
					in := false
					for c := range q {
						var cx [8]int
						for i := range cx {
							cx[i] = o.F.Mul(c, x[i])
						}
						in = in || p == cx
					}
					if !in {
						t.Errorf("q=%d: yz is not in <x>", q)
					}
				}
			}
		}
		a := g.Graph()
		for i, x := range pts {
			d := a.Dist(i)
			for j, y := range pts {
				want := 6
				if i == j {
					want = 0
				} else if o.Mul(x, y) == zero {
					want = 2
				} else if o.Polar(x, y) == 0 {
					want = 4
				}
				if d[j] != want {
					t.Errorf("q=%d: the distance of two points is %d, not %d", q, d[j], want)
				}
			}
		}
	}
}

// TestHexagon checks thm:gpol-hexagon for q = 2, 3, 4: the geometry is a generalized hexagon of order (q,q) with
// (q^6-1)/(q-1) points and as many lines, and the layers of ex:gpol-hexagon-layers from a point are 1, q+1,
// q(q+1), ..., q^5(q+1) and q^6... for q = 2 and q = 3: 1,3,6,12,24,48,32 and 1,4,12,36,108,324,243. It also checks
// that the number of trace 0 elements with x^2 = 0, x != 0, is 63 over F_2 (exr:gpol-63).
func TestHexagon(t *testing.T) {
	want := map[int][]int{2: {1, 3, 6, 12, 24, 48, 32}, 3: {1, 4, 12, 36, 108, 324, 243}}
	for _, q := range []int{2, 3, 4} {
		g, _ := Hexagon(q)
		s, u, ok := g.Order()
		n := (power(q, 6) - 1) / (q - 1)
		if !ok || s != q || u != q || g.Points != n || len(g.Lines) != n || !g.Thick(6) {
			t.Errorf("q=%d: order (%d,%d), %d points, %d lines", q, s, u, g.Points, len(g.Lines))
		}
		a := g.Graph()
		for _, v := range []int{0, g.Points} {
			l := a.Layers(v)
			if w, ok := want[q]; ok && !slices.Equal(l, w) {
				t.Errorf("q=%d: layers %v", q, l)
			}
			t.Logf("q=%d: layers from vertex %d: %v", q, v, l)
		}
	}
	o := Oct{NewField(2)}
	k := 0
	for _, x := range o.Elements() {
		if x != ([8]int{}) && o.Trace(x) == 0 && o.Mul(x, x) == ([8]int{}) {
			k++
		}
	}
	if k != 63 {
		t.Errorf("F_2: %d elements", k)
	}
}

// TestHexagonDual checks exr:gpol-compute-dual: the trace invariant of H(2) differs from that of its dual, so the
// two hexagons are not isomorphic.
func TestHexagonDual(t *testing.T) {
	g, _ := Hexagon(2)
	a, b := g.Traces(6), g.Dual().Traces(6)
	if fmt.Sprint(a) == fmt.Sprint(b) {
		t.Errorf("q=2: H %v, dual %v", a, b)
	}
	t.Logf("q=2: H %v; dual %v", a, b)
}

// TestCounts checks prop:gpol-counts and the flag count of exr:gpol-lean-flags on all finite examples: the number of
// flags is (s+1) times the number of lines and (t+1) times the number of points.
func TestCounts(t *testing.T) {
	gs := []Geometry{Classical(W, 3), Classical(QMinus, 2), Hyperoval(4, Conic(4))}
	h, _ := Hexagon(2)
	gs = append(gs, h)
	for _, g := range gs {
		s, u, _ := g.Order()
		flags := 0
		for _, l := range g.Lines {
			flags += len(l)
		}
		if flags != (s+1)*len(g.Lines) || flags != (u+1)*g.Points {
			t.Errorf("flags %d", flags)
		}
	}
	// prop:gpol-counts for n = 6 and s = t = q: (1+q)(1+q^2+q^4) points
	for _, q := range []int{2, 3, 4} {
		if (1+q)*(1+q*q+q*q*q*q) != (power(q, 6)-1)/(q-1) {
			t.Errorf("q=%d: the counts disagree", q)
		}
	}
}

// TestLCF checks the drawings of fig:gpol-graph: the graph with the LCF code [5,-5]^7 is the incidence graph of the
// Fano plane, and the graph with the code [-13,-9,7,-7,9,13]^5 is the incidence graph of the quadrangle of the pairs.
func TestLCF(t *testing.T) {
	heawood := LCF([]int{5, -5}, 7)
	plane, _, _ := Polar(NewField(2), 3, func([]int) bool { return true }, func(x, y []int) bool { return true })
	if heawood.Diameter() != 3 || heawood.Girth() != 6 || !Isomorphic(heawood, plane.Graph()) {
		t.Errorf("Heawood: diameter %d, girth %d", heawood.Diameter(), heawood.Girth())
	}
	tutte := LCF([]int{-13, -9, 7, -7, 9, 13}, 5)
	g, _ := Pairs()
	lo, hi := tutte.Degrees()
	if lo != 3 || hi != 3 || !tutte.Bipartite() || tutte.Diameter() != 4 || tutte.Girth() != 8 ||
		!Isomorphic(tutte, g.Graph()) {
		t.Errorf("Tutte: degrees %d..%d, diameter %d, girth %d", lo, hi, tutte.Diameter(), tutte.Girth())
	}
	if Isomorphic(tutte, Grid(2).Graph()) || Isomorphic(heawood, Ordinary(7).Graph()) {
		t.Errorf("isomorphism test accepts graphs of different sizes")
	}
}

// TestThreeFive is the computation of exr:gpol-compute-35. In the quadrangle of order (3,5) from the hyperoval over
// F_4 it checks the numbers N, S_1 and S_2 of the proof of thm:gpol-higman for each pair of points that are not
// collinear, and it counts the values n(z) and the sets of three points that are not collinear in pairs by their
// numbers of common neighbours.
func TestThreeFive(t *testing.T) {
	g := Hyperoval(4, Conic(4))
	a := g.Graph()
	if a.Diameter() != 4 || a.Girth() != 8 {
		t.Fatalf("diameter %d, girth %d", a.Diameter(), a.Girth())
	}
	col := collinear(g)
	nz := map[int]int{}
	pairs := 0
	for p1 := range g.Points {
		for p2 := p1 + 1; p2 < g.Points; p2++ {
			if col[p1][p2] {
				continue
			}
			pairs++
			n, s1, s2 := 0, 0, 0
			for z := range g.Points {
				if col[z][p1] || col[z][p2] {
					continue
				}
				k := 0
				for u := range g.Points {
					if u != p1 && u != p2 && u != z && col[u][p1] && col[u][p2] && col[u][z] {
						k++
					}
				}
				n++
				s1 += k
				s2 += k * (k - 1)
				nz[k]++
			}
			if n != 32 || s1 != 72 || s2 != 120 {
				t.Errorf("pair %d %d: N %d, S1 %d, S2 %d", p1, p2, n, s1, s2)
			}
		}
	}
	triads := map[int]int{}
	for x := range g.Points {
		for y := x + 1; y < g.Points; y++ {
			for z := y + 1; z < g.Points; z++ {
				if col[x][y] || col[x][z] || col[y][z] {
					continue
				}
				k := 0
				for w := range g.Points {
					if col[w][x] && col[w][y] && col[w][z] {
						k++
					}
				}
				triads[k]++
			}
		}
	}
	t.Logf("(3,5): %d pairs not collinear; values n(z) over all ordered choices %v; triads %v", pairs, nz, triads)
}
