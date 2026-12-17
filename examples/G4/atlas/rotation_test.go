package atlas

import (
	"math"
	"math/rand"
	"testing"
)

func isRotation(r Mat3) float64 {
	// The largest entry of |R^T R - I| and |det R - 1|.
	var rt Mat3
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			rt[i][j] = r[j][i]
		}
	}
	_, det := Inverse(r)
	return math.Max(Dist(Mul(rt, r), Identity()), math.Abs(det-1))
}

func TestBallRoundTrip(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for k := 0; k < 1000; k++ {
		v := Vec3{rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64()}
		l := math.Sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
		theta := math.Pi * rng.Float64() * 0.999
		v = Vec3{theta * v[0] / l, theta * v[1] / l, theta * v[2] / l}
		r := FromBall(v)
		if e := isRotation(r); e > 1e-12 {
			t.Fatalf("v = %v: not a rotation, error %g", v, e)
		}
		w := Ball(r)
		if d := math.Max(math.Abs(w[0]-v[0]), math.Max(math.Abs(w[1]-v[1]), math.Abs(w[2]-v[2]))); d > 1e-9 {
			t.Errorf("v = %v: back to %v", v, w)
		}
	}
}

func TestAntipodes(t *testing.T) {
	// The two antipodal points pi n and -pi n of the boundary sphere give the same rotation, R = 2 n n^T - I.
	n := Vec3{2.0 / 3, -1.0 / 3, 2.0 / 3}
	a := FromBall(Vec3{math.Pi * n[0], math.Pi * n[1], math.Pi * n[2]})
	b := FromBall(Vec3{-math.Pi * n[0], -math.Pi * n[1], -math.Pi * n[2]})
	if d := Dist(a, b); d > 1e-15 {
		t.Errorf("the antipodes give rotations %g apart", d)
	}
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			want := 2 * n[i] * n[j]
			if i == j {
				want--
			}
			if math.Abs(a[i][j]-want) > 1e-15 {
				t.Errorf("R[%d][%d] = %g, want %g", i, j, a[i][j], want)
			}
		}
	}
	w := Ball(a)
	if d := math.Abs(w[0] - math.Pi*n[0]); d > 1e-6 || math.Abs(w[1]-math.Pi*n[1]) > 1e-6 {
		t.Errorf("Ball returns %v, want pi n with n = %v", w, n)
	}
}

func TestCayley(t *testing.T) {
	// The rotation by pi/2 about the z-axis has the Cayley vector -tan(pi/4) e_3 = (0, 0, -1).
	c := Cayley(Rotation(Vec3{0, 0, 1}, math.Pi/2))
	if math.Abs(c[0]) > 1e-15 || math.Abs(c[1]) > 1e-15 || math.Abs(c[2]+1) > 1e-15 {
		t.Errorf("Cayley vector %v, want (0, 0, -1)", c)
	}
	// In general it is -tan(theta/2) n, and CayleyInv undoes it.
	rng := rand.New(rand.NewSource(3))
	for k := 0; k < 1000; k++ {
		n := Vec3{rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64()}
		l := math.Sqrt(n[0]*n[0] + n[1]*n[1] + n[2]*n[2])
		n = Vec3{n[0] / l, n[1] / l, n[2] / l}
		theta := 3 * rng.Float64()
		r := Rotation(n, theta)
		c := Cayley(r)
		s := -math.Tan(theta / 2)
		for i := 0; i < 3; i++ {
			if math.Abs(c[i]-s*n[i]) > 1e-9*(1+s*s) {
				t.Fatalf("theta = %g: Cayley %v, want %g n", theta, c, s)
			}
		}
		if d := Dist(CayleyInv(c), r); d > 1e-9 {
			t.Fatalf("theta = %g: CayleyInv off by %g", theta, d)
		}
	}
	// The rotations of angle near pi go far out: tan(theta/2) grows without bound.
	t.Logf("theta = 3.0: |Cayley| = %.4f; theta = 3.14: %.1f", math.Tan(1.5), math.Tan(1.57))
}
