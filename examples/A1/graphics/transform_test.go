package graphics

import (
	"math"
	"testing"
)

func near(a, b Mat4, tol float64) bool {
	for i := 0; i < 4; i++ {
		for j := 0; j < 4; j++ {
			if math.Abs(a[i][j]-b[i][j]) > tol {
				return false
			}
		}
	}
	return true
}

func nearVec(p, q Vec4, tol float64) bool {
	for i := 0; i < 4; i++ {
		if math.Abs(p[i]-q[i]) > tol {
			return false
		}
	}
	return true
}

// A translation moves points and leaves directions (w = 0) alone.
func TestTranslate(t *testing.T) {
	m := Translate(1, 2, 3)
	if got := m.Apply(Point(4, 5, 6)); got != (Vec4{5, 7, 9, 1}) {
		t.Fatalf("translated point = %v", got)
	}
	if got := m.Apply(Vec4{1, 0, 0, 0}); got != (Vec4{1, 0, 0, 0}) {
		t.Fatalf("translated direction = %v", got)
	}
}

// The product of two translations is the translation by the sum.
func TestTranslationsAdd(t *testing.T) {
	if got := Mul(Translate(1, 2, 3), Translate(-4, 0, 5)); got != Translate(-3, 2, 8) {
		t.Fatalf("product = %v", got)
	}
}

// The order of the steps matters: rotate then translate is not translate
// then rotate. Compose lists the steps in the order in which they act.
func TestComposeOrder(t *testing.T) {
	r, s := RotateZ(math.Pi/2), Translate(1, 0, 0)
	p := Point(1, 0, 0)
	if got := Compose(r, s).Apply(p); !nearVec(got, Point(1, 1, 0), 1e-12) {
		t.Fatalf("rotate, then translate: %v", got)
	}
	if got := Compose(s, r).Apply(p); !nearVec(got, Point(0, 2, 0), 1e-12) {
		t.Fatalf("translate, then rotate: %v", got)
	}
	if !near(Compose(r, s), Mul(s, r), 0) {
		t.Fatal("Compose(r, s) is not s r")
	}
}

// The rotation about the point (1, 1, 0): move the point to the origin,
// rotate, and move it back. The point itself stays.
func TestRotateAboutPoint(t *testing.T) {
	m := Compose(Translate(-1, -1, 0), RotateZ(math.Pi/2), Translate(1, 1, 0))
	if got := m.Apply(Point(1, 1, 0)); !nearVec(got, Point(1, 1, 0), 1e-12) {
		t.Fatalf("the centre moved to %v", got)
	}
	if got := m.Apply(Point(2, 1, 0)); !nearVec(got, Point(1, 2, 0), 1e-12) {
		t.Fatalf("(2, 1, 0) went to %v", got)
	}
}

// The camera with d = 2 sees the point (1, 2, -4) at (0.5, 1) on the screen.
func TestPerspective(t *testing.T) {
	x, y, ok := Project(Perspective(2).Apply(Point(1, 2, -4)))
	if !ok || math.Abs(x-0.5) > 1e-12 || math.Abs(y-1) > 1e-12 {
		t.Fatalf("screen point = (%v, %v), %v", x, y, ok)
	}
	if _, _, ok := Project(Perspective(2).Apply(Point(1, 2, 3))); ok {
		t.Fatal("a point behind the camera has a screen point")
	}
}

// Parallel lines meet on the screen: the points (1, -1, -s) and (-1, -1, -s)
// of two rails go to the vanishing point (0, 0) as s grows.
func TestVanishingPoint(t *testing.T) {
	p := Perspective(1)
	for _, s := range []float64{10, 100, 1000} {
		x1, y1, _ := Project(p.Apply(Point(1, -1, -s)))
		x2, y2, _ := Project(p.Apply(Point(-1, -1, -s)))
		if math.Abs(x1)+math.Abs(y1)+math.Abs(x2)+math.Abs(y2) > 4.0/s+1e-12 {
			t.Fatalf("at depth %v the rails are at (%v, %v) and (%v, %v)", s, x1, y1, x2, y2)
		}
	}
}

// The formula of Rodrigues gives RotateZ for the z-axis, fixes its axis,
// and gives a matrix R with R R^T = I.
func TestRotateAxis(t *testing.T) {
	if !near(RotateAxis(0, 0, 2, 0.7), RotateZ(0.7), 1e-12) {
		t.Fatal("the rotation about (0, 0, 2) is not RotateZ")
	}
	if !near(RotateAxis(0, 3, 0, -1.1), RotateY(-1.1), 1e-12) {
		t.Fatal("the rotation about (0, 3, 0) is not RotateY")
	}
	r := RotateAxis(1, 1, 1, 2*math.Pi/3)
	if got := r.Apply(Vec4{1, 1, 1, 0}); !nearVec(got, Vec4{1, 1, 1, 0}, 1e-12) {
		t.Fatalf("the axis moved to %v", got)
	}
	// A turn by 120 degrees about (1, 1, 1) permutes the axes: e1 -> e2.
	if got := r.Apply(Vec4{1, 0, 0, 0}); !nearVec(got, Vec4{0, 1, 0, 0}, 1e-12) {
		t.Fatalf("e1 went to %v", got)
	}
	var rt Mat4
	for i := 0; i < 4; i++ {
		for j := 0; j < 4; j++ {
			rt[i][j] = r[j][i]
		}
	}
	if !near(Mul(r, rt), Identity(), 1e-12) {
		t.Fatal("R R^T is not I")
	}
}

func TestScale(t *testing.T) {
	if got := Scale(2, 3, 4).Apply(Point(1, 1, 1)); got != (Vec4{2, 3, 4, 1}) {
		t.Fatalf("scaled point = %v", got)
	}
}
