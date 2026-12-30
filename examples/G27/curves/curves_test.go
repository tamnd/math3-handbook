package curves

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

func eq(p Point, x, y *big.Rat) bool { return p.X.Cmp(x) == 0 && p.Y.Cmp(y) == 0 }

// The joins of Section 1.2: w_0(H(1)) = w_1(H(0)), w_1(H(1)) = w_2(H(0)), w_2(H(1)) = w_3(H(0)), and the ends.
func TestHilbertJoins(t *testing.T) {
	h0 := Point{rat(0, 1), rat(0, 1)}
	h1 := Point{rat(1, 1), rat(0, 1)}
	for i := 0; i < 3; i++ {
		p, q := Apply(HilbertMap(i), h1), Apply(HilbertMap(i+1), h0)
		if !eq(p, q.X, q.Y) {
			t.Errorf("join %d: %v %v", i, p, q)
		}
	}
	if p := Apply(HilbertMap(0), h0); !eq(p, rat(0, 1), rat(0, 1)) {
		t.Errorf("start %v", p)
	}
	if p := Apply(HilbertMap(3), h1); !eq(p, rat(1, 1), rat(0, 1)) {
		t.Errorf("end %v", p)
	}
}

// The cells Q_w are the grid squares of side 2^{-n}, each once (prop:pean-hilbert-onto), consecutive cells share an
// edge, the cells nest, and HilbertIndex inverts HilbertCell.
func TestHilbertCells(t *testing.T) {
	for n := 1; n <= 6; n++ {
		m := 1 << (2 * n)
		seen := make(map[[2]int]bool)
		pa, pb := -1, -1
		for k := 0; k < m; k++ {
			a, b := HilbertCell(k, n)
			if a < 0 || b < 0 || a >= 1<<n || b >= 1<<n || seen[[2]int{a, b}] {
				t.Fatalf("n=%d k=%d: cell (%d, %d)", n, k, a, b)
			}
			seen[[2]int{a, b}] = true
			if HilbertIndex(n, a, b) != k {
				t.Errorf("index n=%d k=%d", n, k)
			}
			if k > 0 && abs(a-pa)+abs(b-pb) != 1 {
				t.Errorf("n=%d k=%d: cells (%d, %d) and (%d, %d) share no edge", n, k, pa, pb, a, b)
			}
			// nesting: the cell of k at level n lies in the cell of k / 4 at level n - 1
			a1, b1 := HilbertCell(k/4, n-1)
			if a/2 != a1 || b/2 != b1 {
				t.Errorf("nest n=%d k=%d", n, k)
			}
			pa, pb = a, b
		}
	}
	// the corner value H(k/4^n) = S_w(0, 0) lies in the cell of k, and in the cell of k - 1
	for n := 1; n <= 5; n++ {
		s := float64(int(1) << n)
		for k := 1; k < 1<<(2*n); k++ {
			x, y := HilbertValue(k, n)
			for _, j := range []int{k - 1, k} {
				a, b := HilbertCell(j, n)
				if x < float64(a)/s || x > float64(a+1)/s || y < float64(b)/s || y > float64(b+1)/s {
					t.Errorf("corner n=%d k=%d not in cell %d", n, k, j)
				}
			}
		}
	}
}

func abs(a int) int {
	if a < 0 {
		return -a
	}
	return a
}

// The Hölder bound |H(s) - H(t)| <= 2 sqrt 5 |s - t|^{1/2} of prop:pean-hilbert-onto, on all pairs of times
// k / 4^5, in the squared form |H(s) - H(t)|^2 <= 20 |s - t|.
func TestHilbertHolder(t *testing.T) {
	n := 5
	m := 1 << (2 * n)
	xs, ys := make([]float64, m+1), make([]float64, m+1)
	for k := 0; k <= m; k++ {
		xs[k], ys[k] = HilbertValue(k, n)
	}
	worst := 0.0
	for i := 0; i <= m; i++ {
		for j := i + 1; j <= m; j++ {
			d2 := (xs[i]-xs[j])*(xs[i]-xs[j]) + (ys[i]-ys[j])*(ys[i]-ys[j])
			r := d2 / (float64(j-i) / float64(m))
			worst = math.Max(worst, r)
		}
	}
	if worst > 20 {
		t.Errorf("squared Hölder ratio %v > 20", worst)
	}
	t.Logf("largest squared ratio on the times k/4^%d: %v", n, worst)
	// the exponent 1/2 is the best one: the ends of J_w are 4^{-n} apart in time and 2^{-n} apart in the square
	x0, y0 := HilbertValue(0, n)
	x1, y1 := HilbertValue(1, n)
	if d := math.Hypot(x1-x0, y1-y0); d != 1/float64(int(1)<<n) {
		t.Errorf("first step %v", d)
	}
}

// The n-th polygon of centres stays within sqrt 2 2^{-n} of H (exr:pean-centre-polygon). H is sampled at the times
// k / 4^7, where its values are exact.
func TestPolygon(t *testing.T) {
	fine := 7
	mf := 1 << (2 * fine)
	for n := 1; n <= 5; n++ {
		worst := 0.0
		for k := 0; k <= mf; k++ {
			hx, hy := HilbertValue(k, fine)
			px, py := PolygonAt(n, float64(k)/float64(mf))
			worst = math.Max(worst, math.Hypot(hx-px, hy-py))
		}
		if worst > math.Sqrt2/float64(int(1)<<n)+1e-12 {
			t.Errorf("polygon %d: distance %v", n, worst)
		}
	}
}

// The exact values of Section 1.2 and of exr:pean-hilbert-symmetry and exr:pean-four-values.
func TestHilbertValues(t *testing.T) {
	half, quarter := rat(1, 2), rat(1, 4)
	cases := []struct {
		u, v []int
		t    *big.Rat
		x, y *big.Rat
	}{
		{nil, []int{1}, rat(1, 3), rat(0, 1), rat(1, 1)},
		{nil, []int{2}, rat(2, 3), rat(1, 1), rat(1, 1)},
		{[]int{0}, []int{2}, rat(1, 6), half, half},
		{[]int{2}, nil, rat(1, 2), half, half},
		{[]int{3}, []int{1}, rat(5, 6), half, half},
		{[]int{0, 1}, []int{2}, rat(5, 48), half, quarter},
		{[]int{0, 2}, []int{1}, rat(7, 48), half, quarter},
		{[]int{3, 1}, []int{2}, rat(41, 48), half, quarter},
		{[]int{3, 2}, []int{1}, rat(43, 48), half, quarter},
		{[]int{1}, nil, rat(1, 4), rat(0, 1), half},
		{[]int{3}, nil, rat(3, 4), rat(1, 1), half},
	}
	for _, c := range cases {
		if tt := Base4(c.u, c.v); tt.Cmp(c.t) != 0 {
			t.Errorf("time %v %v: %v, want %v", c.u, c.v, tt, c.t)
		}
		if p := HilbertAt(c.u, c.v); !eq(p, c.x, c.y) {
			t.Errorf("H(%v) = (%v, %v), want (%v, %v)", c.t, p.X, p.Y, c.x, c.y)
		}
	}
	// The worked example of Section 1.2: the corners H(k/16) for k = 0, ..., 4, from H(k/16) = S_w(0, 0).
	want := [][2]float64{{0, 0}, {0.25, 0}, {0.25, 0.25}, {0.25, 0.5}, {0, 0.5}}
	for k, w := range want {
		x, y := HilbertValue(k, 2)
		if x != w[0] || y != w[1] {
			t.Errorf("H(%d/16) = (%v, %v), want %v", k, x, y, w)
		}
	}
}

// Peano's curve: the cells of level n are the grid squares of side 3^{-n}, each once, consecutive cells share an
// edge, and |P(s) - P(t)|^2 <= 45 |s - t| on the times k / 9^3 (exr:pean-peano-holder).
func TestPeano(t *testing.T) {
	for n := 1; n <= 4; n++ {
		m := 1
		for j := 0; j < 2*n; j++ {
			m *= 3
		}
		seen := make(map[[2]int]bool)
		pa, pb := 0, 0
		for k := 0; k < m; k++ {
			a, b := PeanoCell(k, n)
			if seen[[2]int{a, b}] {
				t.Fatalf("n=%d: cell (%d, %d) twice", n, a, b)
			}
			seen[[2]int{a, b}] = true
			if k > 0 && abs(a-pa)+abs(b-pb) != 1 {
				t.Errorf("n=%d k=%d: no common edge", n, k)
			}
			pa, pb = a, b
		}
		if len(seen) != m {
			t.Errorf("n=%d: %d cells", n, len(seen))
		}
	}
	n, m := 3, 729
	xs, ys := make([]float64, m+1), make([]float64, m+1)
	for k := 0; k <= m; k++ {
		xs[k], ys[k] = PeanoValue(k, n)
	}
	// the value at a time k / 9^n is a corner of the cells of k - 1 and of k
	s := 27.0
	for k := 1; k < m; k++ {
		for _, j := range []int{k - 1, k} {
			a, b := PeanoCell(j, n)
			if xs[k] < float64(a)/s-1e-12 || xs[k] > float64(a+1)/s+1e-12 ||
				ys[k] < float64(b)/s-1e-12 || ys[k] > float64(b+1)/s+1e-12 {
				t.Errorf("Peano corner k=%d not in cell %d", k, j)
			}
		}
	}
	worst := 0.0
	for i := 0; i <= m; i++ {
		for j := i + 1; j <= m; j++ {
			d2 := (xs[i]-xs[j])*(xs[i]-xs[j]) + (ys[i]-ys[j])*(ys[i]-ys[j])
			worst = math.Max(worst, d2/(float64(j-i)/float64(m)))
		}
	}
	if worst > 45+1e-9 {
		t.Errorf("Peano squared ratio %v > 45", worst)
	}
	t.Logf("Peano: largest squared ratio on the times k/9^%d: %v", n, worst)
}

// Sperner's lemma (thm:pean-sperner) on the triangle of side N: on random allowed labellings the number of fully
// labelled small triangles is odd, and so is the number of doors on the edge from vertex 0 to vertex 1.
func TestSperner(t *testing.T) {
	r := rand.New(rand.NewPCG(27, 1))
	for trial := 0; trial < 1000; trial++ {
		N := 1 + r.IntN(12)
		lab := make(map[[2]int]int)
		for i := 0; i <= N; i++ {
			for j := 0; i+j <= N; j++ {
				a := Allowed(N, i, j)
				lab[[2]int{i, j}] = a[r.IntN(len(a))]
			}
		}
		label := func(v [2]int) int { return lab[v] }
		tris := Triangles(N)
		if len(tris) != N*N {
			t.Fatalf("N=%d: %d triangles", N, len(tris))
		}
		if FullyLabelled(tris, label)%2 != 1 {
			t.Errorf("N=%d: even count", N)
		}
		// vertex c of the big triangle has coordinate c equal to N: vertex 0 is (N, 0), vertex 1 is (0, N), and
		// the edge from vertex 0 to vertex 1 is the line i + j = N
		doors := 0
		for i := 0; i < N; i++ {
			a, b := label([2]int{i, N - i}), label([2]int{i + 1, N - i - 1})
			if a+b == 1 && a*b == 0 {
				doors++
			}
		}
		if doors%2 != 1 {
			t.Errorf("N=%d: even number of doors on the edge", N)
		}
		// counting doors twice: the sum over small triangles is twice the inner doors plus the boundary doors
		sum := 0
		for _, tr := range tris {
			sum += Doors(tr, label)
		}
		if (sum-doors)%2 != 0 {
			t.Errorf("N=%d: door count", N)
		}
	}
}

// The worked example of Section 1.6: the barycentric subdivision of a triangle, with the labels 0, 1, 2 at the
// vertices v0, v1, v2, the labels 0, 2, 0 at the midpoints m01, m12, m02, and the label 1 at the centre c. Exactly
// one small triangle is fully labelled, and the walk through the doors from the boundary door m01 v1 passes four
// small triangles.
func TestSpernerExample(t *testing.T) {
	label := map[string]int{"v0": 0, "v1": 1, "v2": 2, "m01": 0, "m12": 2, "m02": 0, "c": 1}
	tris := [][3]string{{"v0", "m01", "c"}, {"v1", "m01", "c"}, {"v1", "m12", "c"}, {"v2", "m12", "c"},
		{"v2", "m02", "c"}, {"v0", "m02", "c"}}
	full := 0
	doors := make([]int, len(tris))
	for k, tr := range tris {
		var seen [3]bool
		for e := 0; e < 3; e++ {
			seen[label[tr[e]]] = true
			a, b := label[tr[e]], label[tr[(e+1)%3]]
			if a != b && a+b == 1 {
				doors[k]++
			}
		}
		if seen[0] && seen[1] && seen[2] {
			full++
		}
	}
	if full != 1 {
		t.Errorf("fully labelled: %d", full)
	}
	if want := []int{2, 2, 0, 0, 1, 2}; !equalInts(doors, want) {
		t.Errorf("doors %v, want %v", doors, want)
	}
}

func equalInts(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}
