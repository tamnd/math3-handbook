package basins

import (
	"math"
	"testing"
)

func TestRoots(t *testing.T) {
	for _, r := range Roots {
		if d := r*r*r - 1; math.Hypot(real(d), imag(d)) > 1e-15 {
			t.Errorf("%v is not a cube root of 1", r)
		}
	}
}

func TestNearRoots(t *testing.T) {
	// Points near each root, and on the real axis right of 0, go to that root fast.
	for i, r := range Roots {
		if b, k := Basin(r*1.2, 1e-6, 50); b != i || k > 6 {
			t.Errorf("start near root %d: basin %d after %d steps", i, b, k)
		}
	}
	if b, _ := Basin(0.3, 1e-6, 100); b != 0 {
		t.Errorf("start 0.3: basin %d, want 0", b)
	}
}

func TestSymmetry(t *testing.T) {
	// The picture has the symmetry of a rotation by 120 degrees and of the
	// reflection in the x-axis.
	w := Roots[1]
	for _, z := range []complex128{complex(-0.7, 0.3), complex(0.2, 1.4), complex(-1.3, -0.4)} {
		b, _ := Basin(z, 1e-9, 200)
		bw, _ := Basin(z*w, 1e-9, 200)
		bc, _ := Basin(complex(real(z), -imag(z)), 1e-9, 200)
		if b < 0 || bw != (b+1)%3 {
			t.Errorf("rotation: %v in basin %d, rotated point in basin %d", z, b, bw)
		}
		if want := []int{0, 2, 1}[b]; bc != want {
			t.Errorf("reflection: %v in basin %d, mirror point in basin %d", z, b, bc)
		}
	}
}

func TestOrigin(t *testing.T) {
	if b, k := Basin(0, 1e-6, 10); b != -1 || k != 0 {
		t.Errorf("origin: basin %d after %d steps", b, k)
	}
}

func TestGrid(t *testing.T) {
	g := Grid(-2, 2, -2, 2, 60, 100)
	count := [3]int{}
	for _, row := range g {
		for _, b := range row {
			if b < 0 {
				t.Fatal("a grid point with no root")
			}
			count[b]++
		}
	}
	// The three basins have about the same size.
	for _, c := range count {
		if c < 1000 || c > 1400 {
			t.Errorf("basin sizes %v", count)
		}
	}
}
