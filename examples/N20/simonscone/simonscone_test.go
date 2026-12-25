package simonscone

import (
	"math"
	"math/big"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f", what, got, want)
	}
}

func TestDiagonalAndDensity(t *testing.T) {
	for i, want := range []float64{0.47140, 0.28284, 0.20203, 0.15713} {
		k := i + 1
		near(t, "diagonal", Diagonal(k), want, 0.5e-5)
	}
	for k := 1; k <= 3; k++ {
		near(t, "segment", Segment(Point{1, 1}, Point{}, k), Diagonal(k), 1e-14)
	}
	for i, want := range []float64{math.Pi / 2, 1.5, 15 * math.Pi / 32} {
		near(t, "density", Density(i+1), want, 1e-12)
	}
	near(t, "density k = 3", Density(3), 1.473, 0.5e-3)
	// The areas in the unit ball.
	for i, want := range []float64{2 * math.Pi * math.Pi / 3, 4 * math.Pi * math.Pi / 5, math.Pow(math.Pi, 4) / 14} {
		near(t, "area", Density(i+1)*ball(2*i+3), want, 1e-12)
	}
}

func TestSegments(t *testing.T) {
	for i, want := range []float64{0.46585, 0.28883, 0.20863} {
		near(t, "segment to (1/2, 0)", Segment(Point{1, 1}, Point{0.5, 0}, i+1), want, 0.5e-5)
	}
	near(t, "k = 1", Segment(Point{1, 1}, Point{0.5, 0}, 1), 5*math.Sqrt(5)/24, 1e-14)
	for k := 1; k <= 3; k++ {
		best, end := math.Inf(1), 0.0
		for i := 0; i <= 30000; i++ {
			a := float64(i) / 10000
			if c := Segment(Point{1, 1}, Point{a, 0}, k); c < best {
				best, end = c, a
			}
		}
		if k == 1 && end != 0.5 || k > 1 && end != 0 {
			t.Errorf("k = %d: best segment ends at %v with cost %v", k, end, best)
		}
	}
}

func TestGrid(t *testing.T) {
	want := []float64{0.4628, 0.2828, 0.2020}
	for i := range 3 {
		c, end := GridLeast(i+1, 40, 6)
		t.Logf("k = %d: grid 40: %.6f at %v", i+1, c, end)
		near(t, "grid", c, want[i], 0.5e-4)
		if c > Diagonal(i+1)+1e-12 {
			t.Errorf("k = %d: the grid path costs more than the diagonal", i+1)
		}
	}
	fine := map[int][]float64{20: {0.46298, 0.28284, 0.20203}, 40: {0.46282, 0.28284, 0.20203}, 80: {0.46279, 0.28284, 0.20203}}
	for n, row := range fine {
		for i, w := range row {
			c, _ := GridLeast(i+1, n, 6)
			near(t, "grid of the exercise", c, w, 0.6e-5)
		}
	}
	if _, end := GridLeast(3, 40, 6); end.U != 0 || end.V != 0 {
		t.Errorf("k = 3: the grid path ends at %v", end)
	}
}

func TestShoot(t *testing.T) {
	for k, want := range map[int][2]float64{1: {0.46268, 0.636}, 2: {0.28281, 0.314}} {
		c, a, ok := Shoot(k, 1e-3, 1000)
		fine, b, _ := Shoot(k, 2.5e-4, 1000)
		t.Logf("k = %d: %.8f %.6f, finer %.8f %.6f", k, c, a, fine, b)
		if !ok {
			t.Fatalf("k = %d: no crossing", k)
		}
		near(t, "cost", c, want[0], 0.5e-5)
		near(t, "end", a, want[1], 0.5e-3)
		near(t, "finer step", fine, c, 1e-6)
	}
	if _, _, ok := Shoot(3, 1e-3, 1000); ok {
		t.Error("k = 3: the curve meets the diagonal")
	}
}

func TestDivergence(t *testing.T) {
	r := big.NewRat
	if got := Numerator(r(4, 1), r(1, 1), 3); got.Cmp(r(405, 1)) != 0 {
		t.Errorf("numerator = %v, want 405", got)
	}
	near(t, "divergence", 405/math.Pow(65, 1.5), 0.7728, 0.5e-4)
	for k := int64(1); k <= 6; k++ {
		for a := int64(0); a <= 12; a++ {
			for b := int64(0); b <= 12; b++ {
				if a+b == 0 {
					continue
				}
				u2, v2 := r(a*a, 9), r(b*b, 16)
				got := Numerator(u2, v2, k)
				// The formula before the common factor is taken out.
				pow := func(x *big.Rat, n int) *big.Rat {
					y := r(1, 1)
					for range n {
						y.Mul(y, x)
					}
					return y
				}
				left := new(big.Rat).Mul(new(big.Rat).Sub(u2, v2), new(big.Rat).Add(pow(u2, 3), pow(v2, 3)))
				left.Mul(left, r(k+3, 1))
				right := new(big.Rat).Sub(pow(u2, 4), pow(v2, 4))
				left.Sub(left, right.Mul(right, r(3, 1)))
				if got.Cmp(left) != 0 {
					t.Fatalf("k = %d at (%v, %v): %v and %v", k, u2, v2, got, left)
				}
				if k >= 3 && got.Sign()*u2.Cmp(v2) < 0 {
					t.Errorf("k = %d: wrong sign at (%v, %v)", k, u2, v2)
				}
			}
		}
	}
	// For k = 2 the sign is wrong exactly for 1/2 < u2/v2 < 2, off the diagonal.
	for i := int64(1); i <= 400; i++ {
		u2 := r(i, 100)
		wrong := Numerator(u2, r(1, 1), 2).Sign()*u2.Cmp(r(1, 1)) < 0
		if want := i > 50 && i < 200 && i != 100; wrong != want {
			t.Errorf("k = 2, u2/v2 = %v: wrong sign is %v", u2, wrong)
		}
	}
}

func TestEigenvalue(t *testing.T) {
	exact := func(n int, c, R float64) float64 {
		m, w := float64(n-3)/2, math.Pi/math.Log(R)
		return m*m - c + w*w
	}
	for _, x := range []struct {
		n    int
		c    float64
		R    float64
		want float64
	}{
		{4, 2, 10, 0.1115}, {4, 2, 100, -1.2846}, {4, 2, 1000, -1.5432},
		{6, 4, 10, 0.1115}, {6, 4, 100, -1.2846}, {6, 4, 1000, -1.5432},
		{7, 5, 10, 0.8615}, {7, 5, 100, -0.5346}, {7, 5, 1000, -0.7932},
		{8, 6, 10, 2.1115}, {8, 6, 100, 0.7154}, {8, 6, 1000, 0.4568},
	} {
		near(t, "exact", exact(x.n, x.c, x.R), x.want, 0.5e-4)
		near(t, "ring", RingEigenvalue(x.n, x.c, x.R, 4000), exact(x.n, x.c, x.R), 1e-4)
	}
	near(t, "stable ring", math.Exp(math.Pi/math.Sqrt(1.75)), 10.75, 0.5e-2)
	near(t, "limit", 5+2*math.Sqrt2, 7.83, 0.5e-2)
	near(t, "lower limit", 5-2*math.Sqrt2, 2.17, 0.5e-2)
}
