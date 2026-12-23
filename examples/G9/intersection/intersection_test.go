package intersection

import (
	"math"
	"math/big"
	"math/rand"
	"testing"
)

// TestSolids compares the ray test with the exact answer for a cube and for a
// torus of eight cubes. The points have small integer coordinates, so many
// rays run through corners, along edges and in the planes of triangles.
func TestSolids(t *testing.T) {
	rng := rand.New(rand.NewSource(9))
	const unit = 4
	for name, c := range map[string]Cells{"cube": OneCube(), "torus": SquareRing()} {
		m := c.Boundary(unit)
		if !m.Closed() {
			t.Fatalf("%s: the mesh is not closed", name)
		}
		inside, on := 0, 0
		for i := 0; i < 1000; i++ {
			var y Vec
			for l := range y {
				y[l] = int64(rng.Intn(3*unit+5)) - 2
			}
			if i%2 == 0 {
				y[2] = int64(rng.Intn(unit + 1))
			}
			got, err := m.Inside(y)
			switch want := c.Contains(y, unit); {
			case want == 0:
				on++
				if err != ErrOnMesh {
					t.Errorf("%s: %v lies on the mesh, got %v, %v", name, y, got, err)
				}
			case err != nil || got != (want == 1):
				t.Errorf("%s: at %v got %v, %v, want %v", name, y, got, err, want == 1)
			case got:
				inside++
			}
		}
		t.Logf("%s: %d triangles, %d points inside, %d on the mesh", name, len(m), inside, on)
	}
}

// TestRoundTorus compares the ray test on a mesh with the formula of the
// smooth torus for 10000 points of the box |x|, |y| <= 3.2, |z| <= 1.2.
func TestRoundTorus(t *testing.T) {
	const R, r, scale = 2.0, 1.0, 1 << 16
	rng := rand.New(rand.NewSource(3))
	for _, size := range [][2]int{{12, 6}, {24, 12}, {48, 24}} {
		m := RoundTorus(R, r, size[0], size[1], scale)
		if !m.Closed() {
			t.Fatal("the mesh is not closed")
		}
		sag := Sag(R, r, size[0], size[1], scale)
		inside, near, differ, far := 0, 0, 0, 0.0
		for i := 0; i < 10000; i++ {
			x := [3]float64{6.4*rng.Float64() - 3.2, 6.4*rng.Float64() - 3.2, 2.4*rng.Float64() - 1.2}
			var y Vec
			for l := range y {
				y[l] = int64(math.Round(scale * x[l]))
				x[l] = float64(y[l]) / scale
			}
			dist := math.Hypot(math.Hypot(x[0], x[1])-R, x[2]) - r
			got, err := m.Inside(y)
			if err != nil {
				t.Fatal(err)
			}
			if got {
				inside++
			}
			if math.Abs(dist) <= sag {
				near++
			}
			if got != (dist < 0) {
				differ++
				far = max(far, math.Abs(dist))
				if math.Abs(dist) > sag {
					t.Errorf("different answers at the distance %v", dist)
				}
			}
		}
		t.Logf("%d x %d, %d triangles, bound %.4f: %d inside, %d within the bound, %d differ, distance at most %.4f",
			size[0], size[1], len(m), sag, inside, near, differ, far)
	}
}

// TestSize compares the determinant at the limit with big integers.
func TestSize(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	for i := 0; i < 2000; i++ {
		var v [3]Vec
		for k := range v {
			for l := range v[k] {
				v[k][l] = 2 * Limit
				if rng.Intn(2) == 0 {
					v[k][l] = -2 * Limit
				}
			}
		}
		want := new(big.Int)
		for k := 0; k < 3; k++ {
			for _, s := range []int{1, 2} {
				p := big.NewInt(v[0][k])
				p.Mul(p, big.NewInt(v[1][(k+s)%3]))
				p.Mul(p, big.NewInt(v[2][(k+2*s)%3]))
				if s == 2 {
					p.Neg(p)
				}
				want.Add(want, p)
			}
		}
		if got := v[0].cross(v[1]).dot(v[2]); big.NewInt(got).Cmp(want) != 0 {
			t.Fatalf("det %v = %d, want %v", v, got, want)
		}
	}
	if _, err := (OneCube().Boundary(4)).Inside(Vec{Limit + 1, 0, 0}); err != ErrSize {
		t.Errorf("a large point gives %v", err)
	}
}

// TestSixPairs counts the crossings of the four straight loops of the text.
func TestSixPairs(t *testing.T) {
	classes := []Point{{1, 0}, {0, 1}, {1, 1}, {2, 1}}
	for i, c := range classes {
		for j, d := range classes {
			l, m := Line(Point{0, 0}, c[0], c[1]), Line(Point{0, 0}, d[0], d[1])
			det := c[0]*d[1] - c[1]*d[0]
			n := Crossings(l, m)
			if int64(n) != max(det, -det) {
				t.Errorf("%v and %v cross %d times, determinant %d", c, d, n, det)
			}
			if i < j {
				t.Logf("%v and %v: %d crossings, parity %d", c, d, n, n%2)
			}
		}
	}
}

// TestRandomLoops compares the parity with the determinant for 200 pairs. The
// corners lie on a coarse grid, so corners often lie on the other loop.
func TestRandomLoops(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	random := func() Loop {
		pick := func() Point {
			return Point{int64(rng.Intn(17)-4) * Unit / 8, int64(rng.Intn(17)-4) * Unit / 8}
		}
		l := Loop{pick()}
		for k := rng.Intn(9); k >= 0; k-- {
			l = append(l, pick())
		}
		a, b := int64(rng.Intn(7)-3), int64(rng.Intn(7)-3)
		return append(l, plus(l[0], Point{a * Unit, b * Unit}))
	}
	odd, most := 0, 0
	for i := 0; i < 200; i++ {
		l, m := random(), random()
		a, b := l.Class()
		c, d := m.Class()
		n := Crossings(l, m)
		if det := a*d - b*c; (int64(n)-det)%2 != 0 {
			t.Errorf("%v and %v: %d crossings, determinant %d", l, m, n, det)
		}
		odd += n % 2
		most = max(most, n)
	}
	t.Logf("%d of 200 pairs are odd, at most %d crossings", odd, most)
}
