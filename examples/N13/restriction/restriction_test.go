package restriction

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func one(float64) complex128 { return 1 }

func TestCircle(t *testing.T) {
	want := 2 * math.Pi * math.J0(20*math.Pi)
	near(t, "exact value", want, 0.4463, 5e-5)
	x := [2]float64{6, 8}
	if e := cmplx.Abs(CircleExtension(one, x, 100) - complex(want, 0)); e > 1e-9 {
		t.Errorf("M = 100: error %g", e)
	}
	e := cmplx.Abs(CircleExtension(one, [2]float64{10, 0}, 60) - complex(want, 0))
	t.Logf("M = 60: error %g", e)
	if e < 2 {
		t.Errorf("M = 60: error %g is small", e)
	}
	// E of e^{i theta} is 2 pi i J_1(2 pi |x|) e^{i arg x}.
	wave := func(s float64) complex128 { return cmplx.Rect(1, s) }
	got := CircleExtension(wave, [2]float64{0, 2.5}, 64)
	near(t, "wave", real(got), -2*math.Pi*math.J1(5*math.Pi), 1e-12)
	near(t, "wave", imag(got), 0, 1e-12)
}

func TestSphere(t *testing.T) {
	for _, x := range [][3]float64{{1.3, 0, 0}, {0, 0, 1.3}, {0.6, -0.7, 1.1}, {2, 1, -2}} {
		r := math.Sqrt(x[0]*x[0] + x[1]*x[1] + x[2]*x[2])
		got := SphereExtension(x, 4000, 64)
		near(t, "sphere", real(got), 2*math.Sin(2*math.Pi*r)/r, 1e-4)
		near(t, "sphere", imag(got), 0, 1e-10)
	}
}

func TestCircleFive(t *testing.T) {
	c := Circles(25)[25]
	if len(c) != 12 {
		t.Fatalf("%d points", len(c))
	}
	if e := Energy(c); e != 396 || 4*e != 11*144 {
		t.Errorf("energy %d", e)
	}
	count := map[Point]int{}
	for k := range c {
		for l := range c {
			count[Point{k.X + l.X, k.Y + l.Y}]++
		}
	}
	how := map[int]int{}
	for _, v := range count {
		how[v]++
	}
	if len(count) != 73 || how[2] != 60 || how[1] != 12 || how[12] != 1 {
		t.Errorf("%d sums, %v", len(count), how)
	}
	if count[Point{8, 4}] != 2 || count[Point{8, 6}] != 1 || count[Point{7, 1}] != 2 {
		t.Error("counts of the exercise")
	}
}

func TestAllCircles(t *testing.T) {
	best, where := 0, []int{}
	for r2, c := range Circles(10000) {
		n := len(c)
		if Energy(c) != 3*n*n-3*n {
			t.Errorf("r2 = %d: energy %d for %d points", r2, Energy(c), n)
		}
		if n > best {
			best, where = n, nil
		}
		if n == best {
			where = append(where, r2)
		}
	}
	if best != 48 || len(where) != 2 || where[0]+where[1] != 5525+9425 || where[0]*where[1] != 5525*9425 {
		t.Errorf("best %d at %v", best, where)
	}
	near(t, "ratio", 3-3.0/48, 2.9375, 0)
}

// The circle with the center (1/3, 0) and 9 r^2 = 1105 gives 2N^2 - N, and a line has no fixed constant.
func TestOtherSets(t *testing.T) {
	c := map[Point]int{}
	for x := -40; x <= 40; x++ {
		for y := -40; y <= 40; y++ {
			if (3*x-1)*(3*x-1)+9*y*y == 1105 {
				c[Point{x, y}] = 1
			}
		}
	}
	n := len(c)
	if n != 8 || Energy(c) != 2*n*n-n {
		t.Errorf("%d points, energy %d", n, Energy(c))
	}
	for n := 1; n < 20; n++ {
		line := map[Point]int{}
		for x := range n {
			line[Point{x, 0}] = 1
		}
		if 3*Energy(line) != n*(2*n*n+1) {
			t.Errorf("line with %d points", n)
		}
	}
	if Energy(map[Point]int{{3, 4}: 2}) != 16 {
		t.Error("one point")
	}
}

func TestZygmund(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for _, c := range Circles(1500) {
		sum := 0
		for k := range c {
			c[k] = rng.Intn(21) - 10
			sum += c[k] * c[k]
		}
		if Energy(c) > 3*sum*sum {
			t.Error("the bound 3 fails")
		}
	}
}

// ratio returns the ratio of the two sides of the Strichartz inequality for
// e^{-|x|^2/2}. The time is tan(s)/2, and |x| is scaled by sqrt(1 + 4t^2).
func ratio(n int) float64 {
	q := 2 * float64(n+2) / float64(n)
	const m = 2000
	sum := 0.0
	for i := range m {
		s := -math.Pi/2 + math.Pi*(float64(i)+0.5)/m
		w := 1 / (math.Cos(s) * math.Cos(s)) // 1 + 4t^2, and dt = w/2 ds
		inner := 0.0
		const h = 0.05
		for j := -200; j <= 200; j++ {
			y := h * float64(j)
			inner += h * math.Exp(-q*y*y/2)
		}
		inner = math.Pow(inner, float64(n)) * math.Pow(w, float64(n)/2-q*float64(n)/4)
		sum += math.Pi / m * inner * w / 2
	}
	return math.Pow(sum, 1/q) / math.Pow(math.Pi, float64(n)/4)
}

func TestGaussian(t *testing.T) {
	near(t, "n = 1", ratio(1), 0.8130, 1e-4)
	near(t, "n = 1", ratio(1), math.Pow(12, -1.0/12), 1e-9)
	near(t, "n = 2", ratio(2), 0.7071, 1e-4)
	near(t, "n = 2", ratio(2), math.Sqrt(0.5), 1e-9)
}
