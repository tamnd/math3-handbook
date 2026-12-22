package zeta

import (
	"fmt"
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T2/quadratic"
	"github.com/tamnd/math3-handbook/examples/T2/splitting"
)

type poly = splitting.Poly

var (
	gauss = poly{1, 0, 1}
	cbrt2 = poly{-2, 0, 0, 1}
	cbrt7 = poly{-7, 0, 0, 1}
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func same(t *testing.T, name string, got, want any) {
	t.Helper()
	if fmt.Sprint(got) != fmt.Sprint(want) {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func logUnit(d int64) float64 {
	x, y, _ := quadratic.Unit(d)
	return math.Log((float64(x) + float64(y)*math.Sqrt(float64(d))) / 2)
}

func TestGauss(t *testing.T) {
	same(t, "a_m", Ideals(gauss, 10)[1:], []int64{1, 1, 0, 1, 2, 0, 0, 1, 1, 2})
	same(t, "I(100)", Count(gauss, 100), 79)
	points := func(n int) (c int) { // x^2 + y^2 <= n
		for x := -n; x <= n; x++ {
			for y := -n; y <= n; y++ {
				if x*x+y*y <= n {
					c++
				}
			}
		}
		return c
	}
	same(t, "points", []int{points(10), points(25), points(100), points(400)}, []int{37, 81, 317, 1257})
	r := 0
	for x := -100; x <= 100; x++ {
		for y := -100; y <= 100; y++ {
			if x*x+y*y <= 10000 {
				r++
			}
		}
	}
	same(t, "radius 100", r, 31417)
}

func TestCbrt2(t *testing.T) {
	a := Ideals(cbrt2, 100000)
	same(t, "a_m", a[1:13], []int64{1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1})
	c := Residue(1, 1, 1, math.Log(1+math.Cbrt(2)+math.Cbrt(4)), 2, -108)
	near(t, "residue", c, 0.8146, 5e-5)
	want := map[int]int64{10: 9, 100: 82, 1000: 820, 10000: 8144, 100000: 81471}
	n, worst := int64(0), 0.0
	for m := 1; m <= 100000; m++ {
		n += a[m]
		if w, ok := want[m]; ok && n != w {
			t.Errorf("I(%d) = %d, want %d", m, n, w)
		}
		// the largest difference is at m or a little before m
		worst = max(worst, math.Abs(float64(n)-c*float64(m)), math.Abs(float64(n-a[m])-c*float64(m)))
	}
	if worst > 89 || worst < 88 {
		t.Errorf("worst difference %v", worst)
	}
}

func TestCbrt7(t *testing.T) {
	n := Count(cbrt7, 100000)
	r := math.Log(4 + 2*math.Cbrt(7) + math.Cbrt(49))
	near(t, "R", r, 2.441, 5e-4)
	near(t, "residue", Residue(1, 1, 3, r, 2, -1323), 1.265, 5e-4)
	h := math.Sqrt(1323) / (2 * math.Pi * r) * float64(n) / 100000
	t.Logf("I(10^5) = %d, h = %.6f", n, h)
	near(t, "h", h, 3, 0.02)
}

func TestImaginary(t *testing.T) {
	n := 0
	for d := int64(-3); d > -2000; d-- {
		if !quadratic.Fundamental(d) {
			continue
		}
		n++
		h := int64(quadratic.ClassNumber(d))
		if ClassNumber(d) != h {
			t.Errorf("h(%d) = %d, want %d", d, ClassNumber(d), h)
		}
		if d < -4 && HalfSum(d) != h*(2-int64(quadratic.Chi(d, 2))) {
			t.Errorf("half sum for %d", d)
		}
		if p := -d; p%4 == 3 && Prime(p) && p > 3 && HalfSum(d) <= 0 {
			t.Errorf("residues below %d/2", p)
		}
	}
	t.Logf("%d discriminants", n)
	near(t, "L(1) for -23", Partial(-23, 1000), 1.965, 1e-3)
	near(t, "L(1) for -163", Partial(-163, 1630000), math.Pi/math.Sqrt(163), 1e-5)
}

func TestReal(t *testing.T) {
	for d, h := range map[int64]float64{5: 1, 8: 1, 12: 1, 13: 1, 40: 2, 229: 3} {
		near(t, fmt.Sprint("log sum ", d), LogSum(d), h*logUnit(d), 1e-9)
		near(t, fmt.Sprint("L(1) ", d), Partial(d, 1000*d), 2*LogSum(d)/math.Sqrt(float64(d)), 2e-3)
	}
	near(t, "229", LogSum(229), 8.137, 5e-4)
	near(t, "Q(zeta_12)", LogSum(12), 1.3169, 1e-4)
	near(t, "residue of Q(sqrt 5)", 2*LogSum(5)/math.Sqrt(5), 0.4304, 5e-5)
}

func TestSecondValue(t *testing.T) {
	sum, a := 0.0, Ideals(poly{-1, -1, 1}, 200000)
	for m := len(a) - 1; m > 0; m-- {
		sum += float64(a[m]) / float64(m) / float64(m)
	}
	near(t, "zeta_K(2)", sum, 2*math.Pow(math.Pi, 4)/(75*math.Sqrt(5)), 1e-5)
}

func TestProgressions(t *testing.T) {
	count := func(m int64) map[int64]int {
		c := map[int64]int{}
		for p := int64(2); p < 10000; p++ {
			if Prime(p) {
				c[p%m]++
			}
		}
		return c
	}
	c := count(20)
	same(t, "mod 20", []int{c[1], c[3], c[7], c[9], c[11], c[13], c[17], c[19]}, []int{152, 158, 154, 150, 154, 152, 154, 153})
}

func TestSplit(t *testing.T) {
	// shares among the first 10000 primes; for x^3 - 2 a prime splits
	// completely when the polynomial has three roots
	var four, five, eight, cubic, n int
	for p := int64(2); n < 10000; p++ {
		if !Prime(p) {
			continue
		}
		n++
		if p%4 == 1 {
			four++
		}
		if p%5 == 1 {
			five++
		}
		if p%8 == 1 {
			eight++
		}
		if p > 3 && roots(cbrt2, p) == 3 {
			cubic++
		}
	}
	same(t, "split", []int{four, five, cubic, eight}, []int{4984, 2484, 1634, 2486})
}

// TestCubics is the compute exercise: h R from 10^5 ideals.
func TestCubics(t *testing.T) {
	for _, c := range []struct {
		name   string
		f      poly
		r1, r2 int
		d, hr  float64
	}{
		{"cbrt 2", cbrt2, 1, 1, -108, math.Log(1 + math.Cbrt(2) + math.Cbrt(4))},
		{"-23", poly{-1, -1, 0, 1}, 1, 1, -23, 0.2812},
		{"49", poly{-1, -2, 1, 1}, 3, 0, 49, 0.5255},
		{"cbrt 10", poly{-3, -3, -1, 1}, 1, 1, -300, 0},
	} {
		n := Count(c.f, 100000)
		hr := float64(n) / 100000 / Residue(c.r1, c.r2, 1, 1, 2, c.d)
		t.Logf("%s: I(10^5) = %d, hR = %.5f, wanted %.5f", c.name, n, hr, c.hr)
		if c.hr > 0 {
			near(t, c.name, hr, c.hr, 0.01*c.hr)
		}
	}
}

// TestPerlis checks that 16 is an eighth power modulo every odd prime, so
// that x^8 - 3 and x^8 - 48 have the same shape, and compares small shapes.
func TestPerlis(t *testing.T) {
	for p := int64(3); p < 2000; p++ {
		if !Prime(p) {
			continue
		}
		found := false
		for x := int64(1); x < p && !found; x++ {
			y := x * x % p
			y = y * y % p
			found = y*y%p == 16%p
		}
		same(t, fmt.Sprint("eighth power modulo ", p), found, true)
	}
	for _, p := range []int64{5, 7, 11, 13} {
		shape := func(c int64) (s []int) {
			for _, g := range splitting.Factorize(poly{-c, 0, 0, 0, 0, 0, 0, 0, 1}, p) {
				s = append(s, g.H.Deg(), g.E)
			}
			return s
		}
		same(t, fmt.Sprint("shape at ", p), shape(3), shape(48))
	}
}
