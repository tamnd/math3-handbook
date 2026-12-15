package stieltjes

import (
	"math"
	"testing"
)

func TestVariationMonotoneAndSine(t *testing.T) {
	// An increasing function has the variation f(b) - f(a) for every
	// partition.
	x := Uniform(0, 2, 7)
	if v := Variation(math.Exp, x); math.Abs(v-(math.Exp(2)-1)) > 1e-12 {
		t.Errorf("exp: got %g", v)
	}
	// sin x + x/2 on [0, 3] with pi in place of 1: the variation 6.076153.
	f := func(s float64) float64 { return math.Sin(math.Pi*s) + s/2 }
	if v := Variation(f, Uniform(0, 3, 4096)); math.Abs(v-6.076153) > 1e-5 {
		t.Errorf("opening function: got %g", v)
	}
}

func TestVariationGrowsForXSin(t *testing.T) {
	// x sin(1/x) has unbounded variation on [0, 1]: the sums over the
	// uniform partitions grow by about log(16)/pi = 0.88 for each factor 16.
	f := func(s float64) float64 {
		if s == 0 {
			return 0
		}
		return s * math.Sin(1/s)
	}
	prev := 0.0
	for k := 8; k <= 20; k += 4 {
		v := Variation(f, Uniform(0, 1, 1<<k))
		if k > 8 && math.Abs(v-prev-math.Log(16)/math.Pi) > 0.08 {
			t.Errorf("n = 2^%d: the step %g is not near 0.88", k, v-prev)
		}
		prev = v
	}
}

func TestStepIntegrator(t *testing.T) {
	// The integral of x^2 against floor(x) on [0, 3] is 1 + 4 + 9 = 14. The
	// midpoint tags miss the jumps by h/2, so the error is about 6h.
	sq := func(s float64) float64 { return s * s }
	for _, n := range []int{300, 3000} {
		x := Uniform(0, 3, n)
		s, err := RSSum(sq, math.Floor, x, Tags(x, 0.5))
		if err != nil {
			t.Fatal(err)
		}
		if math.Abs(s-14) > 20.0/float64(n) {
			t.Errorf("n = %d: got %g, want about 14", n, s)
		}
	}
}

func TestMixedIntegrator(t *testing.T) {
	// The distribution function F with a jump 1/2 at 0 and the density 1/2
	// on [0, 1]. On [-1, 2] the integrals of x, x^2 and e^x are 1/4, 1/6
	// and e/2.
	F := func(s float64) float64 {
		switch {
		case s < 0:
			return 0
		case s < 1:
			return (1 + s) / 2
		}
		return 1
	}
	cases := []struct {
		f    func(float64) float64
		want float64
	}{
		{func(s float64) float64 { return s }, 0.25},
		{func(s float64) float64 { return s * s }, 1.0 / 6},
		{math.Exp, math.E / 2},
	}
	x := Uniform(-1, 2, 30000)
	for i, c := range cases {
		for _, theta := range []float64{0, 0.5, 1} {
			s, err := RSSum(c.f, F, x, Tags(x, theta))
			if err != nil {
				t.Fatal(err)
			}
			if math.Abs(s-c.want) > 1e-3 {
				t.Errorf("case %d, theta %g: got %g, want %g", i, theta, s, c.want)
			}
		}
	}
}

func TestSmoothIntegrator(t *testing.T) {
	// The integral of x against x^2 on [0, 1] is the integral of 2x^2, 2/3.
	x := Uniform(0, 1, 1000)
	s, err := RSSum(func(u float64) float64 { return u },
		func(u float64) float64 { return u * u }, x, Tags(x, 0.5))
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(s-2.0/3) > 1e-6 {
		t.Errorf("got %g", s)
	}
}

func TestBadTags(t *testing.T) {
	x := Uniform(0, 1, 4)
	if _, err := RSSum(math.Sin, math.Cos, x, []float64{0.1}); err != ErrTags {
		t.Errorf("short tags: got %v", err)
	}
	if _, err := RSSum(math.Sin, math.Cos, x, []float64{0.1, 0.1, 0.6, 0.9}); err != ErrTags {
		t.Errorf("tag outside its piece: got %v", err)
	}
}
