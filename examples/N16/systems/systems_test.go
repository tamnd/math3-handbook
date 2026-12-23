package systems

import (
	"math"
	"math/big"
	"slices"
	"testing"
)

const safePrime = 4611686018427377339 // 2^62 - 10565

var phi = (1 + math.Sqrt(5)) / 2

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f", name, got, want)
	}
}

func TestFloatOrbit(t *testing.T) {
	if n := FloatSteps(0.1); n != 55 {
		t.Errorf("0.1 reaches 0 after %d steps, want 55", n)
	}
	if got := math.Ldexp(0.1, 55); got != 3602879701896397 {
		t.Errorf("0.1 * 2^55 = %.0f", got)
	}
	if n := FloatSteps(5.0 / 64); n != 6 {
		t.Errorf("5/64 reaches 0 after %d steps, want 6", n)
	}
}

func TestExactOrbit(t *testing.T) {
	if got := ExactOrbit(1, 10, 7); !slices.Equal(got, []uint64{1, 2, 4, 8, 6, 2, 4}) {
		t.Errorf("orbit of 1/10 = %v", got)
	}
	if got := ExactOrbit(1, 7, 4); !slices.Equal(got, []uint64{1, 2, 4, 1}) {
		t.Errorf("orbit of 1/7 = %v", got)
	}
	if got := ExactOrbit(1, 12, 5); !slices.Equal(got, []uint64{1, 2, 4, 8, 4}) {
		t.Errorf("orbit of 1/12 = %v", got)
	}
}

func TestModulus(t *testing.T) {
	q := new(big.Int).SetUint64(safePrime)
	p := new(big.Int).Rsh(q, 1)
	if !q.ProbablyPrime(32) || !p.ProbablyPrime(32) {
		t.Fatal("the modulus is not a safe prime")
	}
	if safePrime != 1<<62-10565 {
		t.Error("the modulus is not 2^62 - 10565")
	}
	if n := Period(1<<61 - 1); n != 61 {
		t.Errorf("period for 2^61 - 1 = %d, want 61", n)
	}
	if n := Period(23); n != 11 {
		t.Errorf("period for 23 = %d, want 11", n)
	}
	const a = 461168601842737734
	if 10*a-safePrime > 5 || safePrime-10*a > 5 {
		t.Error("a/q is not the nearest fraction to 0.1")
	}
	const n = 1000000
	var quarter [4]int
	for _, b := range ExactOrbit(a, safePrime, n) {
		quarter[int(4*float64(b)/safePrime)]++
	}
	for i, want := range []float64{0.2504, 0.2500, 0.2500, 0.2496} {
		near(t, "share of a quarter", float64(quarter[i])/n, want, 5e-5)
	}
}

func TestCylinders(t *testing.T) {
	pi := []float64{5.0 / 6, 1.0 / 6}
	p := [][]float64{{0.9, 0.1}, {0.5, 0.5}}
	near(t, "010", Cylinder(pi, p, []int{0, 1, 0}), 1.0/24, 1e-15)
	near(t, "00", Cylinder(pi, p, []int{0, 0}), 0.75, 1e-15)
	near(t, "01", Cylinder(pi, p, []int{0, 1}), 1.0/12, 1e-15)
	near(t, "10", Cylinder(pi, p, []int{1, 0}), 1.0/12, 1e-15)
	near(t, "11", Cylinder(pi, p, []int{1, 1}), 1.0/12, 1e-15)
	for length := 1; length <= 12; length++ {
		total := 0.0
		for k := range 1 << length {
			w := make([]int, length)
			for i := range w {
				w[i] = k >> i & 1
			}
			total += Cylinder(pi, p, w)
		}
		near(t, "sum of the cylinders", total, 1, 1e-12)
	}
}

func TestGolden(t *testing.T) {
	a, b := (5+3*math.Sqrt(5))/10, (5+math.Sqrt(5))/10
	near(t, "a", a, 1.1708, 5e-5)
	near(t, "b", b, 0.7236, 5e-5)
	near(t, "share a/phi", a/phi, 0.7236, 5e-5)
	near(t, "share b(1-1/phi)", b*(1-1/phi), 0.2764, 5e-5)
	golden := func(x float64) float64 {
		if x < 1/phi {
			return a
		}
		return b
	}
	for _, c := range []struct {
		n    int
		want float64
	}{{16, 0.0297}, {64, 0.0247}, {256, 0.0058}, {1024, 0.0013}} {
		got := Distance(Ulam(phi, c.n, 200), golden, []float64{1 / phi})
		near(t, "error of Ulam's method", got, c.want, 5e-5)
	}
	if got := Distance(Ulam(phi, 1024, 200), golden, []float64{1 / phi}); got > 2e-3 {
		t.Errorf("error for 1024 cells = %.6f", got)
	}
	near(t, "share of an orbit", Share(phi, 0.1234, 1/phi, 1000000), 0.7236, 2e-3)
}

func TestBetaMaps(t *testing.T) {
	for _, c := range []struct{ beta, zero, one, err, half, orbit float64 }{
		{1.5, 1.5510, 0.5170, 1e-4, 0.6657, 0.6659},
		{1.8, 1.2317, 0.5474, 2e-3, 0.5979, 0.5982},
		{math.Pi, 1.3231, 0.9019, 1e-3, 0.5482, 0.5486},
	} {
		density, jumps := Parry(c.beta, 60)
		near(t, "density at 0", density(0), c.zero, 5e-5)
		near(t, "density near 1", density(0.9999), c.one, 5e-5)
		cells := Ulam(c.beta, 1024, 200)
		near(t, "error of Ulam's method", Distance(cells, density, jumps), 0, c.err)
		mass := 0.0
		for _, v := range cells[:512] {
			mass += v / 1024
		}
		near(t, "measure of [0, 1/2)", mass, c.half, 5e-4)
		near(t, "share of [0, 1/2)", Share(c.beta, 0.1234, 0.5, 1000000), c.orbit, 5e-5)
	}
}
