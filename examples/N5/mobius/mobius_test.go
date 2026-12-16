package mobius

import (
	"math"
	"math/cmplx"
	"testing"
)

func near(a, b complex128, tol float64) bool {
	if cmplx.IsInf(a) || cmplx.IsInf(b) {
		return cmplx.IsInf(a) && cmplx.IsInf(b)
	}
	return cmplx.Abs(a-b) <= tol
}

// The map that sends 0, 1, infinity to 1, i, -1 is (z - i)/(-z - i) up to a
// factor; the test checks the three images and one more point.
func TestThreePoints(t *testing.T) {
	m := ThreePoints(0, 1, Inf, 1, 1i, -1)
	for _, c := range [][2]complex128{{0, 1}, {1, 1i}, {Inf, -1}} {
		if got := m.Apply(c[0]); !near(got, c[1], 1e-12) {
			t.Errorf("T(%v) = %v, want %v", c[0], got, c[1])
		}
	}
	// The real line goes to the unit circle.
	for _, x := range []float64{-3, -0.5, 2, 7} {
		if r := cmplx.Abs(m.Apply(complex(x, 0))); math.Abs(r-1) > 1e-12 {
			t.Errorf("|T(%v)| = %v, want 1", x, r)
		}
	}
	if d := m.Det(); d == 0 {
		t.Errorf("singular matrix")
	}
}

// The cross-ratio does not change under a Möbius map.
func TestCrossRatioInvariance(t *testing.T) {
	m := Map{{2 + 1i, -1}, {1, 3 - 1i}}
	z := []complex128{0.3 + 0.2i, -1, 2i, 4 - 1i}
	before := CrossRatio(z[0], z[1], z[2], z[3])
	after := CrossRatio(m.Apply(z[0]), m.Apply(z[1]), m.Apply(z[2]), m.Apply(z[3]))
	if !near(before, after, 1e-12) {
		t.Errorf("cross-ratio %v before, %v after", before, after)
	}
}

// Four points on a circle have a real cross-ratio.
func TestConcyclicReal(t *testing.T) {
	c, r := 1+1i, 2.0
	var z [4]complex128
	for i, a := range []float64{0.2, 1.3, 2.9, 4.4} {
		z[i] = c + cmplx.Rect(r, a)
	}
	if im := imag(CrossRatio(z[0], z[1], z[2], z[3])); math.Abs(im) > 1e-12 {
		t.Errorf("imaginary part %v", im)
	}
	z[0] += 0.1
	if im := imag(CrossRatio(z[0], z[1], z[2], z[3])); math.Abs(im) < 1e-3 {
		t.Errorf("a point off the circle gave a real cross-ratio")
	}
}

// The image of a circle is the circle through the images of three of its
// points, and the images of other points lie on it.
func TestCircleImage(t *testing.T) {
	m := Map{{1, 1i}, {1, -2}}
	circle := func(a float64) complex128 { return 0.5 + cmplx.Rect(1, a) }
	c, r, ok := CircleThrough(m.Apply(circle(0)), m.Apply(circle(2)), m.Apply(circle(4)))
	if !ok {
		t.Fatal("the image points lie on a line")
	}
	for _, a := range []float64{0.7, 1.5, 3, 5.5} {
		if d := cmplx.Abs(m.Apply(circle(a)) - c); math.Abs(d-r) > 1e-10 {
			t.Errorf("distance %v from the centre, radius %v", d, r)
		}
	}
}

// Composition agrees with the product of the matrices, and the inverse undoes
// the map.
func TestComposeInverse(t *testing.T) {
	m := Map{{1, 2}, {3i, 1}}
	n := Map{{0, 1}, {1, 0}}
	z := 0.4 - 0.7i
	if !near(m.Compose(n).Apply(z), m.Apply(n.Apply(z)), 1e-12) {
		t.Errorf("composition")
	}
	if !near(m.Inverse().Apply(m.Apply(z)), z, 1e-12) {
		t.Errorf("inverse")
	}
}

// The corners of the rectangle: the sides are K(k) and K(k'), with
// k' = sqrt(1 - k^2).
func TestSides(t *testing.T) {
	for _, k := range []float64{0.2, 0.5, 0.9} {
		a, b := Sides(k, 400)
		ka, kb := EllipticK(k), EllipticK(math.Sqrt(1-k*k))
		if math.Abs(a-ka) > 1e-10 || math.Abs(b-kb) > 1e-10 {
			t.Errorf("k = %v: sides %v, %v, want %v, %v", k, a, b, ka, kb)
		}
	}
	// For k = 1/sqrt 2 the rectangle is a square.
	a, b := Sides(1/math.Sqrt2, 400)
	if math.Abs(a-b) > 1e-10 {
		t.Errorf("not a square: %v, %v", a, b)
	}
}

// Points of the upper half plane go inside the rectangle, the imaginary axis
// goes to the imaginary axis, and the map has the symmetry f(-conj z) =
// -conj f(z).
func TestSCMap(t *testing.T) {
	k := 0.5
	K, Kp := EllipticK(k), EllipticK(math.Sqrt(1-k*k))
	for _, z := range []complex128{0.5 + 0.5i, 1.2 + 0.3i, -2 + 0.1i, 3i, 0.9 + 0.05i} {
		w := SC(z, k, 2000)
		if math.Abs(real(w)) >= K || imag(w) <= 0 || imag(w) >= Kp {
			t.Errorf("f(%v) = %v is outside the rectangle", z, w)
		}
		v := SC(-cmplx.Conj(z), k, 2000)
		if !near(v, -cmplx.Conj(w), 1e-9) {
			t.Errorf("symmetry fails at %v", z)
		}
	}
	if w := SC(2i, k, 2000); math.Abs(real(w)) > 1e-12 {
		t.Errorf("f(2i) = %v is not on the imaginary axis", w)
	}
	// Far out, f(z) tends to the top corner side: |f(iy) - iK'| -> 0.
	if w := SC(1000i, k, 200000); math.Abs(imag(w)-Kp) > 1e-2 {
		t.Errorf("f(1000i) = %v, want close to i K' = %v", w, Kp)
	}
}
