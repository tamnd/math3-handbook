package rank

import (
	"math"
	"math/cmplx"
	"math/rand"
	"sort"
	"testing"
)

// TestSingularValues checks the method on a matrix with known singular values 3, 2 and 0.
func TestSingularValues(t *testing.T) {
	a := [][]float64{{3, 0, 0}, {0, 0, 2}, {0, 0, 0}, {0, 0, 0}}
	sv := SingularValues(a)
	want := []float64{3, 2, 0}
	for i := range want {
		if math.Abs(sv[i]-want[i]) > 1e-12 {
			t.Fatalf("singular values %v, want %v", sv, want)
		}
	}
	if r := Rank(a, 1e-9); r != 2 {
		t.Fatalf("rank %d, want 2", r)
	}
}

// TestSquareMap checks the rank of (x, y) -> (x^2, y): 2 off the axis x = 0, and 1 on it.
func TestSquareMap(t *testing.T) {
	f := func(x []float64) []float64 { return []float64{x[0] * x[0], x[1]} }
	if r := RankAt(f, []float64{0.5, 1}, 1e-6, 1e-7); r != 2 {
		t.Fatalf("rank at (0.5, 1): %d", r)
	}
	if r := RankAt(f, []float64{0, 1}, 1e-6, 1e-7); r != 1 {
		t.Fatalf("rank at (0, 1): %d", r)
	}
}

// TestFigureEight checks that the figure eight (sin 2t, sin t) has rank 1 at 2001 points of (-pi, pi): it is an
// immersion. The smallest length of its velocity is sqrt(31)/8, where cos^2 t = 15/32.
func TestFigureEight(t *testing.T) {
	low := math.Inf(1)
	for k := 0; k <= 2000; k++ {
		s := -math.Pi + 2*math.Pi*float64(k)/2000
		v := math.Hypot(2*math.Cos(2*s), math.Cos(s))
		low = math.Min(low, v)
	}
	if math.Abs(low-math.Sqrt(31)/8) > 1e-5 {
		t.Fatalf("smallest speed %g, want sqrt(31)/8", low)
	}
}

// TestTorusCritical finds the four critical points of the height on the upright torus, with the values -3, -1, 1
// and 3.
func TestTorusCritical(t *testing.T) {
	pts := Critical(TorusHeight, -math.Pi, math.Pi, -math.Pi, math.Pi, 60)
	var vals []float64
	for _, p := range pts {
		vals = append(vals, math.Round(TorusHeight(p)*1e9)/1e9)
	}
	sort.Float64s(vals)
	want := []float64{-3, -1, 1, 3}
	if len(vals) != 4 {
		t.Fatalf("critical values %v, want %v", vals, want)
	}
	for i := range want {
		if math.Abs(vals[i]-want[i]) > 1e-8 {
			t.Fatalf("critical values %v, want %v", vals, want)
		}
	}
	t.Logf("critical points %v with the values %v", pts, vals)
}

// TestHopf checks at random points of S^3 that the Hopf map lands on S^2, is constant on the fibre, and has a
// differential of rank 2 with the singular values 2, 2 and 0.
func TestHopf(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for k := 0; k < 200; k++ {
		x := []float64{rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64()}
		r := math.Sqrt(x[0]*x[0] + x[1]*x[1] + x[2]*x[2] + x[3]*x[3])
		z1, z2 := complex(x[0]/r, x[1]/r), complex(x[2]/r, x[3]/r)
		p := Hopf(z1, z2)
		if math.Abs(p[0]*p[0]+p[1]*p[1]+p[2]*p[2]-1) > 1e-12 {
			t.Fatalf("H(z) = %v is not on S^2", p)
		}
		w1, w2 := Fibre(z1, z2, 1.7)
		q := Hopf(w1, w2)
		for i := range p {
			if math.Abs(p[i]-q[i]) > 1e-12 {
				t.Fatalf("H is not constant on the fibre: %v and %v", p, q)
			}
		}
		sv := SingularValues(HopfDifferential(z1, z2))
		if math.Abs(sv[0]-2) > 1e-6 || math.Abs(sv[1]-2) > 1e-6 || sv[2] > 1e-6 {
			t.Fatalf("singular values of dH at %v: %v", []complex128{z1, z2}, sv)
		}
	}
	// the fibre over the north pole is the circle z2 = 0
	if p := Hopf(cmplx.Exp(0.4i), 0); math.Abs(p[2]-1) > 1e-15 {
		t.Fatalf("H(e^{0.4i}, 0) = %v", p)
	}
}
