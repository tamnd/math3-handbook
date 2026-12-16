package surface

import (
	"math"
	"testing"
)

func TestSphereNormal(t *testing.T) {
	for _, q := range [][2]float64{{0.3, 0.2}, {2.0, -1.1}, {4.5, 1.3}} {
		n, a, ok := Normal(Sphere, q[0], q[1], 1e-5, 1e-9)
		p := Sphere(q[0], q[1])
		if !ok || n.Sub(p).Norm() > 1e-8 || math.Abs(a-math.Cos(q[1])) > 1e-8 {
			t.Errorf("sphere at %v: n=%v a=%v", q, n, a)
		}
	}
	// At the poles the chart is not regular.
	if _, a, ok := Normal(Sphere, 1.0, math.Pi/2, 1e-5, 1e-6); ok {
		t.Errorf("sphere chart regular at the pole, a=%v", a)
	}
}

func TestTorusAreaElement(t *testing.T) {
	x := Torus(2, 0.8)
	m, _, v := MinAreaElement(x, 0, 2*math.Pi, 0, 2*math.Pi, 60, 60, 1e-5)
	if math.Abs(m-0.8*1.2) > 1e-8 || math.Abs(v-math.Pi) > 1e-12 {
		t.Errorf("torus min area element %v at v=%v", m, v)
	}
}

func TestMeshArea(t *testing.T) {
	prev := 0.0
	for _, n := range []int{25, 50, 100, 200} {
		s := Grid(Sphere, 0, 2*math.Pi, -math.Pi/2, math.Pi/2, 2*n, n).Area()
		e := 4*math.Pi - s
		if e <= 0 || (prev > 0 && math.Abs(prev/e-4) > 0.05) {
			t.Errorf("sphere n=%d area %v error %v ratio %v", n, s, e, prev/e)
		}
		t.Logf("sphere n=%d area %.6f error %.2e", n, s, e)
		prev = e
	}
	a := Grid(Torus(2, 0.8), 0, 2*math.Pi, 0, 2*math.Pi, 200, 100).Area()
	exact := 4 * math.Pi * math.Pi * 2 * 0.8
	if math.Abs(a-exact) > 1e-3*exact {
		t.Errorf("torus area %v want %v", a, exact)
	}
	t.Logf("torus area %.6f exact %.6f", a, exact)
}

func TestEnneper(t *testing.T) {
	// The area element is (1 + u^2 + v^2)^2, so the least value on [-2, 2]^2 is 1 at the origin.
	m, u, v := MinAreaElement(Enneper, -2, 2, -2, 2, 80, 80, 1e-5)
	if math.Abs(m-1) > 1e-8 || math.Abs(u) > 1e-12 || math.Abs(v) > 1e-12 {
		t.Errorf("enneper min area element %v at (%v, %v)", m, u, v)
	}
	_, a, _ := Normal(Enneper, 0.7, -1.2, 1e-5, 0)
	r2 := 0.7*0.7 + 1.2*1.2
	if math.Abs(a-(1+r2)*(1+r2)) > 1e-7 {
		t.Errorf("enneper area element %v want %v", a, (1+r2)*(1+r2))
	}
	small := MinSeparation(Enneper, -1, 1, -1, 1, 40, 40, 0.5)
	large := MinSeparation(Enneper, -2.5, 2.5, -2.5, 2.5, 80, 80, 0.5)
	t.Logf("enneper separation: square 1 %.4f, square 2.5 %.4f", small, large)
	if small < 0.3 || large > 0.1 {
		t.Errorf("enneper separation %v %v", small, large)
	}
}
