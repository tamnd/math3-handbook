package opnorm

import (
	"math"
	"testing"
)

func TestNormMatrix(t *testing.T) {
	phi := (1 + math.Sqrt(5)) / 2
	cases := []struct {
		a    [][]float64
		want float64
	}{
		{[][]float64{{1, 1}, {0, 1}}, phi},
		{[][]float64{{1, 2}, {0, 1}}, 1 + math.Sqrt2},
		{[][]float64{{3, 0}, {0, -4}}, 4},
		{[][]float64{{1, 2, 2}}, 3},
	}
	for _, c := range cases {
		if got := Norm(c.a, 1e-15, 10000); math.Abs(got-c.want) > 1e-12 {
			t.Errorf("Norm(%v) = %v, want %v", c.a, got, c.want)
		}
	}
}

func TestVolterraNorm(t *testing.T) {
	prev := 0.0
	for _, n := range []int{10, 100, 1000} {
		got := Norm(Discretize(VolterraKernel, n), 1e-15, 10000)
		want := 1 / (2 * float64(n)) / math.Tan(math.Pi/(4*float64(n)))
		if math.Abs(got-want) > 1e-12 {
			t.Errorf("n = %d: norm %v, want (1/2n) cot(pi/4n) = %v", n, got, want)
		}
		if got <= prev || got > 2/math.Pi {
			t.Errorf("n = %d: norm %v not in (%v, 2/pi]", n, got, prev)
		}
		prev = got
	}
	if math.Abs(prev-2/math.Pi) > 1e-6 {
		t.Errorf("n = 1000: norm %v, want 2/pi to 1e-6", prev)
	}
}

func TestStringNorm(t *testing.T) {
	got := Norm(Discretize(StringKernel, 400), 1e-15, 10000)
	if math.Abs(got-1/(math.Pi*math.Pi)) > 1e-5 {
		t.Errorf("norm of K: %v, want 1/pi^2", got)
	}
}

func TestHilbertNorm(t *testing.T) {
	cases := []struct {
		n    int
		want float64
	}{{10, 1.7519196703}, {100, 2.1826960978}}
	for _, c := range cases {
		got := Norm(Hilbert(c.n), 1e-15, 10000)
		if math.Abs(got-c.want) > 1e-9 || got >= math.Pi {
			t.Errorf("Hilbert(%d): norm %v, want %v", c.n, got, c.want)
		}
	}
}

func TestNeumannExp(t *testing.T) {
	n := 1000
	a := Discretize(VolterraKernel, n)
	g := make([]float64, n)
	for i := range g {
		g[i] = 1
	}
	f, terms := Neumann(a, g, 1e-15, 100)
	if terms >= 100 {
		t.Fatalf("Neumann did not stop: %d terms", terms)
	}
	worst := 0.0
	for i, fi := range f {
		x := (float64(i) + 0.5) / float64(n)
		worst = math.Max(worst, math.Abs(fi-math.Exp(x)))
	}
	if worst > 1e-6 {
		t.Errorf("max |f - e^x| = %v, want at most 1e-6", worst)
	}
	// f solves (I - A) f = g up to the tolerance.
	af := MatVec(a, f)
	for i := range f {
		if r := f[i] - af[i] - g[i]; math.Abs(r) > 1e-12 {
			t.Fatalf("residual %v at %d", r, i)
		}
	}
}
