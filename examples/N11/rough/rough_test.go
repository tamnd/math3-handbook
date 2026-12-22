package rough

import (
	"math"
	"math/rand"
	"testing"
)

// sides holds the left side at 0 and the right side at 1, with no flow through
// the other two.
func sides(x, y float64) (float64, bool) {
	return x, x == 0 || x == 1
}

// quadrants is the solution r^alpha s(theta) of the text, for the conductivity
// a in the quadrants to the right and to the left of the center and b above and
// below it, with b <= a. The lines between them are the diagonals.
func quadrants(a, b float64) (alpha float64, u func(x, y float64) float64) {
	alpha = 4 / math.Pi * math.Atan(math.Sqrt(b/a))
	c := math.Sqrt(a / b)
	return alpha, func(x, y float64) float64 {
		// Turn by 45 degrees, so that the lines are parallel to the sides.
		t := math.Atan2(y-0.5, x-0.5) - math.Pi/4
		r := math.Pow(math.Hypot(x-0.5, y-0.5), alpha)
		sign := 1.0
		if t < -math.Pi/4 {
			t += math.Pi
			sign = -sign
		}
		if t > 3*math.Pi/4 {
			t -= math.Pi
			sign = -sign
		}
		if t <= math.Pi/4 {
			return sign * r * math.Cos(alpha*t)
		}
		return -sign * r * c * math.Sin(alpha*(t-math.Pi/2))
	}
}

// Layers conduct with the harmonic mean across and the arithmetic mean along.
func TestLayers(t *testing.T) {
	across := NewPlate(16, func(x, y float64) float64 {
		if x < 0.5 {
			return 1
		}
		return 4
	})
	along := NewPlate(16, func(x, y float64) float64 {
		if y < 0.5 {
			return 1
		}
		return 4
	})
	if v := across.Cell(); math.Abs(v-1.6) > 1e-10 {
		t.Errorf("across: %v", v)
	}
	if v := along.Cell(); math.Abs(v-2.5) > 1e-10 {
		t.Errorf("along: %v", v)
	}
}

func TestCheckerboard(t *testing.T) {
	for _, c := range []struct{ b, want float64 }{{4, 2}, {9, 3}} {
		old := math.Inf(1)
		for _, n := range []int{16, 32, 64, 128} {
			v := Checkerboard(n, 2, 1, c.b).Cell()
			t.Logf("b = %v, n = %3d: %.4f", c.b, n, v)
			if e := math.Abs(v - c.want); e >= old {
				t.Errorf("n = %d: the error does not fall", n)
			} else {
				old = e
			}
		}
		if c.b == 4 && old > 0.02 {
			t.Errorf("b = 4: error %v", old)
		}
	}
}

// The plate of the wall example: a flux of 1.6 and the slopes 1.6 and 0.4.
func TestWall(t *testing.T) {
	p := NewPlate(32, func(x, y float64) float64 {
		if x < 0.5 {
			return 1
		}
		return 4
	})
	u := p.Solve(sides)
	for k, v := range u {
		x := (float64(k%32) + 0.5) / 32
		want := 1.6 * x
		if x > 0.5 {
			want = 1 - 0.4*(1-x)
		}
		if math.Abs(v-want) > 1e-9 {
			t.Fatalf("x = %v: %v, want %v", x, v, want)
		}
	}
}

func TestQuadrants(t *testing.T) {
	const n = 256
	for _, a := range []float64{1, 4, 9} {
		alpha, f := quadrants(a, 1)
		p := NewPlate(n, func(x, y float64) float64 {
			if (x-0.5)*(y-0.5) > 0 {
				return a
			}
			return 1
		})
		u := p.Solve(func(x, y float64) (float64, bool) { return f(x, y), true })
		worst := 0.0
		for k, v := range u {
			x, y := (float64(k%n)+0.5)/n, (float64(k/n)+0.5)/n
			worst = math.Max(worst, math.Abs(v-f(x, y)))
		}
		got := p.Exponent(u, 0.5, 0.5, 0.25, 3)
		t.Logf("a = %v: exponent %.4f, measured %.4f, largest error %.4f", a, alpha, got, worst)
		if math.Abs(got-alpha) > 0.02 {
			t.Errorf("a = %v: measured %v, want %v", a, got, alpha)
		}
	}
}

// The largest and the smallest value are on the boundary, and the measured
// exponents in random plates are above sqrt(a0/a1).
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(9))
	const n, m = 128, 8
	for _, b := range []float64{4, 9} {
		p := Random(n, m, 1, b, r)
		u := p.Solve(sides)
		least := 1.0
		for _, v := range u {
			if v < 0 || v > 1 {
				t.Fatalf("value %v", v)
			}
		}
		for i := 1; i < m; i++ {
			for j := 1; j < m; j++ {
				e := p.Exponent(u, float64(i)/m, float64(j)/m, 0.5/m, 2)
				least = math.Min(least, e)
			}
		}
		t.Logf("b = %v: least exponent %.3f, bound %.3f", b, least, 1/math.Sqrt(b))
		if least < 1/math.Sqrt(b) {
			t.Errorf("b = %v: exponent %v", b, least)
		}
	}
}

// The means over random plates settle when the plate grows.
func TestBoxes(t *testing.T) {
	r := rand.New(rand.NewSource(16))
	spread := map[int]float64{}
	for _, m := range []int{8, 16} {
		const count = 20
		sum, square := 0.0, 0.0
		for range count {
			v := Random(4*m, m, 1, 4, r).Cell()
			sum += v
			square += v * v
		}
		mean := sum / count
		spread[m] = math.Sqrt((square/count - mean*mean) * count / (count - 1))
		t.Logf("m = %d: mean %.4f, spread %.4f", m, mean, spread[m])
		if mean < 1.6 || mean > 2.5 {
			t.Errorf("m = %d: mean %v", m, mean)
		}
	}
	if spread[16] > spread[8] {
		t.Errorf("the spread falls too slowly: %v", spread)
	}
}
