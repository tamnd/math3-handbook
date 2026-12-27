package toric

import (
	"fmt"
	"math"
	"math/cmplx"
	"math/rand/v2"
	"slices"
	"testing"
)

var triangle = []Vec{{0, 0}, {3, 0}, {0, 3}}

func TestDelzant(t *testing.T) {
	for _, c := range []struct {
		p    []Vec
		want bool
	}{
		{triangle, true},
		{[]Vec{{0, 0}, {1, 0}, {0, 1}}, true},
		{[]Vec{{0, 0}, {2, 0}, {0, 1}}, false},
		{[]Vec{{0, 0}, {1, 0}, {1, 1}}, true},
		{[]Vec{{0, 0}, {3, 0}, {0, 2}}, false},
		{[]Vec{{0, 0}, {2, 1}, {1, 2}}, false},
		{Trapezoid(1, 1, 3), true},
	} {
		if got := IsDelzant(c.p); got != c.want {
			t.Errorf("IsDelzant(%v) = %v", c.p, got)
		}
	}
}

func hexagon() []Vec {
	p := CutCorner(triangle, 2, 1)
	p = CutCorner(p, 1, 1)
	return CutCorner(p, 0, 1)
}

func TestHexagon(t *testing.T) {
	p := hexagon()
	want := []Vec{{0, 1}, {1, 0}, {2, 0}, {2, 1}, {1, 2}, {0, 2}}
	if !slices.Equal(p, want) || !IsDelzant(p) || DoubleArea(p) != 6 {
		t.Errorf("hexagon %v, twice the area %d", p, DoubleArea(p))
	}
	for i, e := range SelfIntersections(p) {
		if e != -1 || Lengths(p)[i] != 1 {
			t.Errorf("side %d: e = %d, length %d", i, e, Lengths(p)[i])
		}
	}
	if e := SelfIntersections(triangle); !slices.Equal(e, []int{1, 1, 1}) {
		t.Errorf("triangle: %v", e)
	}
}

func TestTrapezoids(t *testing.T) {
	for k := 0; k <= 5; k++ {
		for a := 1; a <= 3; a++ {
			for b := 1; b <= 3; b++ {
				p := Trapezoid(a, b, k)
				e, l := SelfIntersections(p), Lengths(p)
				if !slices.Equal(e, []int{0, -k, 0, k}) || !slices.Equal(l, []int{b, a, b, a + k*b}) {
					t.Errorf("a=%d b=%d k=%d: e=%v l=%v", a, b, k, e, l)
				}
				if DoubleArea(p) != 2*a*b+k*b*b || !IsDelzant(p) {
					t.Errorf("a=%d b=%d k=%d: area", a, b, k)
				}
			}
		}
	}
}

// randomPolygon cuts corners of a large triangle or trapezoid at random.
func randomPolygon(r *rand.Rand) []Vec {
	p := []Vec{{0, 0}, {1 << 20, 0}, {0, 1 << 20}}
	if r.IntN(2) == 0 {
		p = Trapezoid(1<<20, 1<<20, r.IntN(4))
	}
	for n := r.IntN(9); n > 0; n-- {
		i, l := r.IntN(len(p)), Lengths(p)
		m := min(l[i], l[(i+len(p)-1)%len(p)])
		if m < 2 {
			continue
		}
		p = CutCorner(p, i, 1+r.IntN(m-1))
	}
	return p
}

func TestTwelve(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 16))
	most := 0
	for range 100 {
		p := randomPolygon(r)
		s, least := 0, 0
		nu, e := Normals(p), SelfIntersections(p)
		d := len(p)
		for i, x := range e {
			s += x
			if x == -1 {
				least = -1
			}
			a, b, c := nu[(i+d-1)%d], nu[i], nu[(i+1)%d]
			if a[0]+c[0] != -x*b[0] || a[1]+c[1] != -x*b[1] {
				t.Fatalf("e[%d] = %d for %v", i, x, nu)
			}
		}
		if !IsDelzant(p) || s != 12-3*d {
			t.Errorf("d = %d, sum %d", d, s)
		}
		if d >= 5 && least != -1 {
			t.Errorf("no side with e = -1: %v", e)
		}
		most = max(most, d)
	}
	t.Logf("largest number of sides: %d", most)
}

// in reports whether x lies in the hull of the permutations of l: the k
// largest entries have at most the sum of the k largest entries of l.
func in(x, l []float64, tol float64) bool {
	x, l = slices.Clone(x), slices.Clone(l)
	slices.Sort(x)
	slices.Sort(l)
	s := 0.0
	for i := len(x) - 1; i >= 0; i-- {
		s += x[i] - l[i]
		if s > tol {
			return false
		}
	}
	return math.Abs(s) < tol
}

func TestDiagonals(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	l := []float64{3, 1, 0}
	seen := map[[2]int]bool{}
	for range 200000 {
		a := Diagonal(l, r)
		if !in(a, l, 1e-9) {
			t.Fatalf("diagonal %v outside", a)
		}
		seen[[2]int{int(4 * a[0]), int(4 * a[1])}] = true
	}
	// every small square of side 1/4 whose middle is well inside the hexagon is hit
	n, miss := 0, 0
	for i := range 12 {
		for j := range 12 {
			x, y := (float64(i)+0.5)/4, (float64(j)+0.5)/4
			if x+y > 1.3 && x+y < 3.7 && x > 0.2 && y > 0.2 && x < 2.8 && y < 2.8 {
				n++
				if !seen[[2]int{i, j}] {
					miss++
				}
			}
		}
	}
	if miss > 0 {
		t.Errorf("%d of %d squares missed", miss, n)
	}
	t.Logf("%d squares", n)
}

// realDiagonal changes diag(l) by rotations in coordinate planes until the
// diagonal is x, by the steps of the solution of the exercise on real
// symmetric matrices. Both vectors must be sorted from large to small.
func realDiagonal(l, x []float64) [][]float64 {
	n := len(l)
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		a[i][i] = l[i]
	}
	const eps = 1e-12
	for range n {
		y := make([]float64, n)
		for i := range y {
			y[i] = a[i][i]
		}
		j, k := -1, -1
		for i := range y {
			if x[i] < y[i]-eps {
				j = i
			}
		}
		if j < 0 {
			break
		}
		for i := n - 1; i > j; i-- {
			if x[i] > y[i]+eps {
				k = i
			}
		}
		want := y[j] - min(y[j]-x[j], x[k]-y[k])
		f := func(s float64) float64 {
			c, d := math.Cos(s), math.Sin(s)
			return c*c*a[j][j] - 2*c*d*a[j][k] + d*d*a[k][k] - want
		}
		lo, hi := 0.0, math.Pi/2
		for range 100 {
			m := (lo + hi) / 2
			if f(m) > 0 {
				lo = m
			} else {
				hi = m
			}
		}
		c, d := math.Cos(lo), math.Sin(lo)
		for i := range n {
			a[i][j], a[i][k] = c*a[i][j]-d*a[i][k], d*a[i][j]+c*a[i][k]
		}
		for i := range n {
			a[j][i], a[k][i] = c*a[j][i]-d*a[k][i], d*a[j][i]+c*a[k][i]
		}
	}
	return a
}

func TestRealSymmetric(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for m := range 2000 {
		n := 2 + r.IntN(5)
		l := make([]float64, n)
		for i := range l {
			l[i] = float64(r.IntN(4)) // equal eigenvalues occur
		}
		x := make([]float64, n)
		w := 0.0
		for range 4 {
			p, c := r.Perm(n), r.Float64()
			if m%5 == 0 {
				c = 1
			}
			w += c
			for i := range x {
				x[i] += c * l[p[i]]
			}
		}
		for i := range x {
			x[i] /= w
		}
		slices.SortFunc(l, func(a, b float64) int { return int(math.Copysign(1, b-a)) * b2i(a != b) })
		slices.SortFunc(x, func(a, b float64) int { return int(math.Copysign(1, b-a)) * b2i(a != b) })
		a := realDiagonal(l, x)
		tr, want := 0.0, 0.0
		for i := range a {
			if math.Abs(a[i][i]-x[i]) > 1e-8 {
				t.Fatalf("l=%v x=%v: entry %d is %v", l, x, i, a[i][i])
			}
			want += l[i] * l[i]
			for j := range a {
				tr += a[i][j] * a[j][i]
			}
		}
		if math.Abs(tr-want) > 1e-8 {
			t.Fatalf("trace of the square: %v, want %v", tr, want)
		}
	}
}

func b2i(b bool) int {
	if b {
		return 1
	}
	return 0
}

// The points of C^4 with pi|z_i|^2 = s_i(a) for the trapezoid with
// a = b = 1 and k = 2 satisfy the two equations of the level Z.
func TestLevel(t *testing.T) {
	r := rand.New(rand.NewPCG(8, 9))
	for range 1000 {
		x := r.Float64()
		y := r.Float64() * (1 + 2*(1-x))
		m := [4]float64{} // m[i] = pi|z_i|^2
		for i, s := range [4]float64{y, 1 - x, 1 + 2*(1-x) - y, x} {
			z := cmplx.Rect(math.Sqrt(s/math.Pi), 2*math.Pi*r.Float64())
			m[i] = math.Pi * real(z*cmplx.Conj(z))
		}
		if math.Abs(m[1]+m[3]-1) > 1e-12 || math.Abs(m[0]+m[2]+2*m[3]-3) > 1e-12 {
			t.Fatalf("not on the level: %v", m)
		}
	}
}

// The volume of the toric manifold of the trapezoid with k = 2 from random
// points in the chart at the corner (0, 0).
func TestVolume(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	a, b, k := 1.0, 1.0, 2.0
	// chart at (0, 0): x = pi|z_1|^2, y = pi|z_2|^2, sampled in a box of C^2
	h1, h2 := math.Sqrt(b/math.Pi), math.Sqrt((a+k*b)/math.Pi)
	n, hit := 1000000, 0
	for range n {
		q1, p1 := h1*(2*r.Float64()-1), h1*(2*r.Float64()-1)
		q2, p2 := h2*(2*r.Float64()-1), h2*(2*r.Float64()-1)
		x, y := math.Pi*(q1*q1+p1*p1), math.Pi*(q2*q2+p2*p2)
		if x < b && y < a+k*(b-x) {
			hit++
		}
	}
	v := float64(hit) / float64(n) * 16 * h1 * h1 * h2 * h2
	if math.Abs(v-2) > 0.02 {
		t.Errorf("volume %v, want 2", v)
	}
	t.Logf("volume %.3f", v)
}

// Fourier's matrix gives a constant diagonal.
func TestFourier(t *testing.T) {
	l := []float64{3, 1, 0}
	for i := range 3 {
		s := 0.0
		for j := range 3 {
			u := cmplx.Rect(1/math.Sqrt(3), 2*math.Pi*float64(i*j)/3)
			s += l[j] * real(u*cmplx.Conj(u))
		}
		if math.Abs(s-4.0/3) > 1e-12 {
			t.Errorf("entry %d is %v", i, s)
		}
	}
}

func ExampleSelfIntersections() {
	p := Trapezoid(1, 1, 2)
	fmt.Println(IsDelzant(p), SelfIntersections(p), Lengths(p), DoubleArea(p))
	fmt.Println(IsDelzant([]Vec{{0, 0}, {2, 0}, {0, 1}}))
	// Output:
	// true [0 -2 0 2] [1 1 1 3] 4
	// false
}
