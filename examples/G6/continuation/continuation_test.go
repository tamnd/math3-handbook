package continuation

import (
	"math"
	"math/cmplx"
	"testing"
)

const (
	h0  = 0.05
	tau = 1e-12
)

func near(a, b complex128) bool { return cmplx.Abs(a-b) < 1e-8 }

// The square root returns -1 after one turn about 0 (ex:rsurf-sqrt-loop).
func TestSquareRoot(t *testing.T) {
	f := Poly{{1, 0, 2}, {-1, 1, 0}}
	y, err := Continue(f, Circle(0, 1, 0, 1), 1, h0, tau)
	if err != nil || !near(y, -1) {
		t.Errorf("sqrt after one turn = %v, %v; want -1", y, err)
	}
	y, err = Continue(f, Circle(0, 1, 0, 2), 1, h0, tau)
	if err != nil || !near(y, 1) {
		t.Errorf("sqrt after two turns = %v, %v; want 1", y, err)
	}
}

// The cube root moves to e^{2 pi i/3} after one turn and back after three.
func TestCubeRoot(t *testing.T) {
	f := Poly{{1, 0, 3}, {-1, 1, 0}}
	w := cmplx.Exp(complex(0, 2*math.Pi/3))
	y, err := Continue(f, Circle(0, 1, 0, 1), 1, h0, tau)
	if err != nil || !near(y, w) {
		t.Errorf("cube root after one turn = %v, %v; want %v", y, err, w)
	}
	y, err = Continue(f, Circle(0, 1, 0, 3), 1, h0, tau)
	if err != nil || !near(y, 1) {
		t.Errorf("cube root after three turns = %v, %v; want 1", y, err)
	}
}

// On y^2 = x^5 - 1 both loops of exr:rsurf-compute exchange the two roots.
func TestHyperelliptic(t *testing.T) {
	f := Poly{{1, 0, 2}, {-1, 5, 0}, {1, 0, 0}}
	y0 := complex(0, math.Sqrt(31.0/32))
	y, err := Continue(f, Circle(1, 0.5, math.Pi, 1), y0, h0, tau)
	if err != nil || !near(y, -y0) {
		t.Errorf("loop |x-1| = 1/2 gives %v, %v; want %v", y, err, -y0)
	}
	y0 = complex(math.Sqrt(31), 0)
	y, err = Continue(f, Circle(0, 2, 0, 1), y0, h0, tau)
	if err != nil || !near(y, -y0) {
		t.Errorf("loop |x| = 2 gives %v, %v; want %v", y, err, -y0)
	}
	// A loop about no root brings y back.
	y0 = complex(math.Sqrt(math.Pow(2.5, 5)-1), 0)
	y, err = Continue(f, Circle(3, 0.5, math.Pi, 1), y0, h0, tau)
	if err != nil || !near(y, y0) {
		t.Errorf("loop about no root gives %v, %v", y, err)
	}
}

func TestBadStart(t *testing.T) {
	f := Poly{{1, 0, 2}, {-1, 1, 0}}
	if _, err := Continue(f, Circle(0, 1, 0, 1), 2, h0, tau); err == nil {
		t.Error("accepted a y0 that is not a root")
	}
}

var klein = HPoly{{1, 3, 1, 0}, {1, 0, 3, 1}, {1, 1, 0, 3}}

func TestKlein(t *testing.T) {
	want := map[int64]int{2: 3, 3: 4, 5: 6, 7: 8}
	for p, n := range want {
		if got := len(Points(klein, p)); got != n {
			t.Errorf("Klein quartic over F_%d: %d points, want %d", p, got, n)
		}
		s := Singular(klein, p)
		if p != 7 && len(s) != 0 {
			t.Errorf("Klein quartic over F_%d: singular points %v, want none", p, s)
		}
		if p == 7 && (len(s) != 1 || !Same(s[0], Point{1, 2, 4}, 7)) {
			t.Errorf("Klein quartic over F_7: singular points %v, want (1 : 2 : 4)", s)
		}
	}
}

func TestFermatCubic(t *testing.T) {
	f := HPoly{{1, 3, 0, 0}, {1, 0, 3, 0}, {-1, 0, 0, 3}}
	want := map[int64]int{2: 3, 5: 6, 7: 9}
	for p, n := range want {
		if got := len(Points(f, p)); got != n {
			t.Errorf("Fermat cubic over F_%d: %d points, want %d", p, got, n)
		}
		if s := Singular(f, p); len(s) != 0 {
			t.Errorf("Fermat cubic over F_%d: singular points %v", p, s)
		}
	}
}

func TestPlane(t *testing.T) {
	for _, p := range []int64{2, 3, 5, 7} {
		if got, want := len(plane(p)), int(p*p+p+1); got != want {
			t.Errorf("P^2(F_%d) has %d points, want %d", p, got, want)
		}
	}
}
