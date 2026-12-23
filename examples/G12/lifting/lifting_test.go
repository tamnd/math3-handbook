package lifting

import (
	"math"
	"math/rand"
	"testing"
)

func dist(p, q Quat) float64 {
	s := 0.0
	for i := range p {
		s += (p[i] - q[i]) * (p[i] - q[i])
	}
	return math.Sqrt(s)
}

func rad(d float64) float64 { return d * math.Pi / 180 }

// turns returns the turns about the third axis from 0 to n steps of the given angle in degrees.
func turns(n int, step float64) []Mat3 {
	p := make([]Mat3, n+1)
	for k := range p {
		p[k] = Turn([3]float64{0, 0, 1}, rad(step*float64(k)))
	}
	return p
}

// The numbers of ex:lcor-lift-turns and pit:lcor-coarse, and the first question of chk:lcor-computing.
func TestTurns(t *testing.T) {
	for _, c := range []struct {
		n    int
		step float64
		want Quat
	}{
		{12, 30, Quat{-1, 0, 0, 0}},
		{24, 30, Quat{1, 0, 0, 0}},
		{36, 30, Quat{-1, 0, 0, 0}},
		{1, 30, Quat{math.Cos(rad(15)), 0, 0, math.Sin(rad(15))}},
		{1, 450, Quat{math.Cos(rad(45)), 0, 0, math.Sin(rad(45))}},
		{45, 10, Quat{math.Cos(rad(225)), 0, 0, math.Sin(rad(225))}},
	} {
		q, err := Lift(turns(c.n, c.step))
		if err != nil || dist(q[c.n], c.want) > 1e-12 {
			t.Errorf("%d steps of %g degrees: %v, %v, want %v", c.n, c.step, q, err, c.want)
		}
	}
	if math.Abs(math.Cos(rad(15))-0.9659) > 5e-5 || math.Abs(math.Sin(rad(15))-0.2588) > 5e-5 {
		t.Error("the step of 30 degrees")
	}
	if _, err := Lift(turns(2, 180)); err == nil {
		t.Error("a step of 180 degrees must be refused")
	}
}

// smooth returns a path of rotations from the identity: two turns about random axes, one after the other in each factor.
func smooth(r *rand.Rand, m int) []Mat3 {
	var ax [2][3]float64
	var sp [2]float64
	for i := range ax {
		s := 0.0
		for j := range ax[i] {
			ax[i][j] = r.NormFloat64()
			s += ax[i][j] * ax[i][j]
		}
		for j := range ax[i] {
			ax[i][j] /= math.Sqrt(s)
		}
		sp[i] = 12 * (r.Float64() - 0.5)
	}
	p := make([]Mat3, m+1)
	for k := range p {
		x := float64(k) / float64(m)
		p[k] = Mul3(Turn(ax[0], sp[0]*x), Turn(ax[1], sp[1]*x*x))
	}
	return p
}

// The lift lies over the path, and the lift of a product of two paths is the product of the lifts.
func TestProduct(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	const m = 200
	for n := 0; n < 50; n++ {
		a, b := smooth(r, m), smooth(r, m)
		c := make([]Mat3, m+1)
		for k := range c {
			c[k] = Mul3(a[k], b[k])
		}
		qa, _ := Lift(a)
		qb, _ := Lift(b)
		qc, err := Lift(c)
		if err != nil {
			t.Fatal(err)
		}
		for k := range c {
			if d := dist(qc[k], QuatMul(qa[k], qb[k])); d > 1e-12 {
				t.Fatalf("product: error %g", d)
			}
			for i, row := range Rotation(qc[k]) {
				for j := range row {
					if math.Abs(row[j]-c[k][i][j]) > 1e-12 {
						t.Fatal("the lift is not over the path")
					}
				}
			}
		}
	}
}

func path2(m int, f func(x float64) Mat2) []Mat2 {
	p := make([]Mat2, m+1)
	for k := range p {
		p[k] = f(float64(k) / float64(m))
	}
	return p
}

func winding(t *testing.T, p []Mat2) int {
	t.Helper()
	w, err := Winding(p)
	if err != nil {
		t.Fatal(err)
	}
	return w
}

// between returns the path R(2 pi j x) D R(2 pi k x) D^{-1} with D = diag(3, 1/3).
func between(j, k int) func(x float64) Mat2 {
	return func(x float64) Mat2 {
		g := Rot(2 * math.Pi * float64(k) * x)
		g.B *= 9
		g.C /= 9
		return Rot(2 * math.Pi * float64(j) * x).Mul(g)
	}
}

func TestWinding(t *testing.T) {
	for k := -5; k <= 5; k++ {
		w := winding(t, path2(100, func(x float64) Mat2 { return Rot(2 * math.Pi * float64(k) * x) }))
		if w != k {
			t.Errorf("turns by 2 pi %d: winding number %d", k, w)
		}
	}
	// ex:lcor-winding: the path of the figure.
	if w := winding(t, path2(24, between(2, -1))); w != 1 {
		t.Errorf("ex:lcor-winding: %d", w)
	}
	// A path that is not closed.
	if _, err := Winding(path2(20, Rot)); err == nil {
		t.Error("a path from 0 to 1 radian must be refused")
	}
	// Question 2 of chk:lcor-computing: the angle of the polar factor of (1 2; 0 1) is -45 degrees.
	if g := (Mat2{1, 2, 0, 1}); math.Abs(math.Atan2(g.C-g.B, g.A+g.D)+math.Pi/4) > 1e-15 {
		t.Error("polar angle")
	}
}

// The ten paths of exr:lcor-ten-paths, and the wrong value from too few points.
func TestTenPaths(t *testing.T) {
	want := []int{0, -2, -6, -12, -20, -30, -42, -56, -72, -90}
	for j := 1; j <= 10; j++ {
		if w := winding(t, path2(4000, between(j, -j*j))); w != want[j-1] {
			t.Errorf("j = %d: %d, want %d", j, w, want[j-1])
		}
	}
	if w := winding(t, path2(100, between(10, -100))); w != 10 {
		t.Errorf("j = 10 with 100 steps: %d", w)
	}
}
