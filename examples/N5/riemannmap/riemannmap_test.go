package riemannmap

import (
	"math"
	"math/cmplx"
	"testing"
)

func circle(a complex128, rho float64) Curve {
	return func(t float64) complex128 {
		return a + cmplx.Rect(rho, 2*math.Pi*t)
	}
}

// square is the boundary of the square with corners (+-s) + (+-s)i.
func square(s float64) Curve {
	corners := []complex128{complex(s, -s), complex(s, s), complex(-s, s), complex(-s, -s)}
	return func(t float64) complex128 {
		u := 4 * t
		i := int(u)
		f := u - float64(i)
		a, b := corners[i%4], corners[(i+1)%4]
		return a + complex(f, 0)*(b-a)
	}
}

func run(t *testing.T, g Curve, want float64) {
	k := New(g, 400)
	for i := 0; i < 200; i++ {
		k.Step()
	}
	lo, hi := k.Bounds()
	t.Logf("samples %d r %.6f lo %.6f hi %.6f want %.6f",
		len(k.ts), k.Radius(), lo, hi, want)
	if lo > want || hi < want || hi-lo > 0.08 {
		t.Errorf("bounds [%v, %v] do not pin %v", lo, hi, want)
	}
}

func TestDisc(t *testing.T) { run(t, circle(0, 0.5), 2) }

func TestShiftedDisc(t *testing.T) {
	// z -> (z - 0.2)/0.5 and then the automorphism that moves -0.4 to 0.
	run(t, circle(0.2, 0.5), 2/0.84)
}

func TestSquare(t *testing.T) {
	// f'(0) = sqrt(2) K with K = Gamma(1/4)^2/(4 sqrt(2 pi)).
	g := math.Gamma(0.25)
	run(t, square(0.5), math.Sqrt2*g*g/(4*math.Sqrt(2*math.Pi)))
}
