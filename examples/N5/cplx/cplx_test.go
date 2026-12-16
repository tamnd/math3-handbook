package cplx

import (
	"math"
	"math/cmplx"
	"testing"
)

func square(z complex128) complex128 { return z * z }
func inverse(z complex128) complex128 {
	if z == 0 {
		return cmplx.Inf()
	}
	return 1 / z
}
func conj(z complex128) complex128 { return cmplx.Conj(z) }

// The square sends the line x = 1 to the parabola u = 1 - v^2/4.
func TestSquareLine(t *testing.T) {
	line := ImageOfSegment(square, complex(1, -2), complex(1, 2), 400, 1)
	if len(line) != 1 || len(line[0]) != 401 {
		t.Fatalf("got %d pieces", len(line))
	}
	for _, w := range line[0] {
		if d := real(w) - (1 - imag(w)*imag(w)/4); math.Abs(d) > 1e-12 {
			t.Fatalf("point %v is off the parabola by %v", w, d)
		}
	}
}

// The inversion sends the line x = 1 to the circle |w - 1/2| = 1/2, and the
// line x = 0 through the pole is cut in two pieces.
func TestInversion(t *testing.T) {
	line := ImageOfSegment(inverse, complex(1, -50), complex(1, 50), 2000, 0.5)
	for _, piece := range line {
		for _, w := range piece {
			if d := cmplx.Abs(w-0.5) - 0.5; math.Abs(d) > 1e-12 {
				t.Fatalf("point %v is off the circle by %v", w, d)
			}
		}
	}
	axis := ImageOfSegment(inverse, complex(0, -1), complex(0, 1), 200, 2)
	if len(axis) != 2 {
		t.Fatalf("the imaginary axis gives %d pieces, want 2", len(axis))
	}
}

func TestGridCount(t *testing.T) {
	v, h := Grid(square, 0, 1, 0, 1, 4, 100, 1)
	if len(v) != 5 || len(h) != 5 {
		t.Fatalf("got %d and %d lines", len(v), len(h))
	}
}

// z^2 satisfies the equations with f'(z) = 2z and Jacobian |2z|^2; the
// conjugate fails them with defect 2 at each point.
func TestCauchyRiemann(t *testing.T) {
	for _, z := range []complex128{1 + 0.5i, -2 + 1i, 0.3 - 0.7i} {
		p := PartialsAt(square, z, 1e-5)
		if p.Defect() > 1e-8 {
			t.Errorf("z^2 at %v: defect %v", z, p.Defect())
		}
		if d := cmplx.Abs(p.Derivative() - 2*z); d > 1e-8 {
			t.Errorf("z^2 at %v: derivative %v", z, p.Derivative())
		}
		if d := p.Jacobian() - 4*cmplx.Abs(z)*cmplx.Abs(z); math.Abs(d) > 1e-6 {
			t.Errorf("z^2 at %v: Jacobian %v", z, p.Jacobian())
		}
		q := PartialsAt(conj, z, 1e-5)
		if math.Abs(q.Defect()-2) > 1e-9 {
			t.Errorf("conjugate at %v: defect %v, want 2", z, q.Defect())
		}
	}
}
