package manifold

import (
	"math"
	"testing"
)

// The saddle x' = -x, y' = y + x^2 has the stable manifold y = -x^2/3 and
// the unstable manifold x = 0.
func TestQuadraticSaddle(t *testing.T) {
	f := func(x, y float64) (float64, float64) { return -x, y + x*x }
	br, err := Manifolds(f, [2]float64{0, 0}, 1e-6, 0.01, 2000, 2)
	if err != nil {
		t.Fatal(err)
	}
	for k := 0; k < 2; k++ {
		for _, q := range br[k] {
			if math.Abs(q[0]) > 1e-9 {
				t.Fatalf("unstable branch %d leaves x = 0: %v", k, q)
			}
		}
	}
	for k := 2; k < 4; k++ {
		last := br[k][len(br[k])-1]
		if math.Hypot(last[0], last[1]) < 1.5 {
			t.Fatalf("stable branch %d is too short: %v", k, last)
		}
		for _, q := range br[k] {
			if d := math.Abs(q[1] + q[0]*q[0]/3); d > 1e-8 {
				t.Fatalf("stable branch %d is off y = -x^2/3 by %g at %v", k, d, q)
			}
		}
	}
}

// For the Duffing equation x' = y, y' = x - x^3 the unstable branch to the
// right is a homoclinic orbit on the level set H = 0 of the energy
// H = y^2/2 - x^2/2 + x^4/4. It reaches x = sqrt(2) and returns to the saddle.
func TestDuffingHomoclinic(t *testing.T) {
	f := func(x, y float64) (float64, float64) { return y, x - x*x*x }
	h := func(q [2]float64) float64 {
		return q[1]*q[1]/2 - q[0]*q[0]/2 + q[0]*q[0]*q[0]*q[0]/4
	}
	br, err := Manifolds(f, [2]float64{0, 0}, 1e-6, 0.005, 6000, 3)
	if err != nil {
		t.Fatal(err)
	}
	b := br[0]
	if b[1][0] < 0 {
		b = br[1]
	}
	xmax, closest := 0.0, math.Inf(1)
	for i, q := range b {
		if e := math.Abs(h(q)); e > 1e-9 {
			t.Fatalf("H = %g at %v", e, q)
		}
		xmax = math.Max(xmax, q[0])
		if i > len(b)/2 {
			closest = math.Min(closest, math.Hypot(q[0], q[1]))
		}
	}
	if math.Abs(xmax-math.Sqrt2) > 1e-4 {
		t.Fatalf("largest x is %v, want sqrt(2)", xmax)
	}
	if closest > 1e-3 {
		t.Fatalf("the branch does not return to the saddle: %g", closest)
	}
}

func TestSaddleEigen(t *testing.T) {
	a := Matrix{{0, 1}, {1, -0.5}}
	ls, lu, vs, vu, err := Saddle(a)
	if err != nil {
		t.Fatal(err)
	}
	for _, c := range []struct {
		l float64
		v [2]float64
	}{{ls, vs}, {lu, vu}} {
		r0 := a[0][0]*c.v[0] + a[0][1]*c.v[1] - c.l*c.v[0]
		r1 := a[1][0]*c.v[0] + a[1][1]*c.v[1] - c.l*c.v[1]
		if math.Hypot(r0, r1) > 1e-12 {
			t.Fatalf("not an eigenvector: %v %v", c.l, c.v)
		}
	}
	if !(ls < 0 && lu > 0) || math.Abs(ls*lu+1) > 1e-12 {
		t.Fatalf("eigenvalues %v %v", ls, lu)
	}
	if _, _, _, _, err := Saddle(Matrix{{-1, 0}, {0, -2}}); err != ErrNotSaddle {
		t.Fatal("a node was taken for a saddle")
	}
}
