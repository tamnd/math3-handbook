package branching

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/P4/data"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func lotka(t *testing.T) Law {
	t.Helper()
	c, err := data.Lotka("../data")
	if err != nil {
		t.Fatal(err)
	}
	return Counts(c)
}

// near checks a printed number: the difference must be at most half a unit of its last digit.
func near(t *testing.T, name string, got, want, unit float64) {
	t.Helper()
	if math.Abs(got-want) > unit/2*1.0001 {
		t.Errorf("%s = %.7g, the text says %g", name, got, want)
	}
}

// iterate returns f_n(0).
func iterate(f func(float64) float64, n int) float64 {
	s := 0.0
	for range n {
		s = f(s)
	}
	return s
}

func TestLotkaLaw(t *testing.T) {
	p := lotka(t)
	m, v := p.Moments()
	near(t, "p_0", p[0], 0.4981, 1e-4)
	near(t, "m", m, 1.1451, 1e-4)
	near(t, "variance", v, 2.5445, 1e-4)
	near(t, "mean of fathers", m/(1-p[0]), 2.28, 1e-2)
	near(t, "m^10", math.Pow(m, 10), 3.88, 1e-2)
	near(t, "Var W", v/(m*(m-1)), 15.3, 0.1)
	near(t, "biased p_1", p[1]/m, 0.184, 1e-3)
	near(t, "biased p_2", 2*p[2]/m, 0.222, 1e-3)
	near(t, "biased mean", (v+m*m)/m, 3.37, 1e-2)
	near(t, "brothers", (v+m*m)/m-1, 2.37, 1e-2)
	var10 := v * math.Pow(m, 9) * (math.Pow(m, 10) - 1) / (m - 1)
	near(t, "Var Z_10", var10, 170.8, 0.1)
	near(t, "sd Z_10", math.Sqrt(var10), 13.1, 0.1)
	near(t, "Z_10 if alive", math.Pow(m, 10)/(1-iterate(p.GF, 10)), 25.3, 0.1)
	c := v + m*m - m
	near(t, "E xi(xi-1)", c, 2.7107, 1e-4)
	near(t, "Watson bound", 2*(m-1)/c, 0.107, 1e-3)
}

func TestLotkaExtinction(t *testing.T) {
	p := lotka(t)
	q, _ := Extinction(p.GF, 1e-13)
	near(t, "q", q, 0.879662, 1e-6)
	near(t, "1-q", 1-q, 0.1203, 1e-4)
	near(t, "1/(1-q)", 1/(1-q), 8.31, 1e-2)
	near(t, "q^10", math.Pow(q, 10), 0.277, 1e-3)
	near(t, "p_0/q", p[0]/q, 0.566, 1e-3)
	c := p.Slope(q)
	near(t, "slope", c, 0.8712, 1e-4)
	near(t, "factor", c/(1-c), 6.76, 1e-2)
	for n, want := range map[int]float64{1: .4981, 2: .6470, 3: .7187, 5: .7880, 10: .8465, 20: .8728, 50: .8796} {
		near(t, "f_n(0)", iterate(p.GF, n), want, 1e-4)
	}
	s, _ := Extinction(p.GF, 1e-3)
	near(t, "stop at 1e-3", s, 0.8737, 1e-4)
	if r := (q - s) / 1e-3; r < 5.5 || r > 6.5 {
		t.Errorf("the error is %.2f times the tolerance", r)
	}
	near(t, "f(.879)-.879", p.GF(.879)-.879, 8.6e-5, 1e-6)
	near(t, "f(.880)-.880", p.GF(.880)-.880, -4.3e-5, 1e-6)
	near(t, "f(.8795)-.8795", p.GF(.8795)-.8795, 2.1e-5, 1e-6)
	if x := 1000 * math.Log10(.88); x > -55 {
		t.Errorf("0.88^1000 = 10^%.1f", x)
	}
}

func TestSmallLaws(t *testing.T) {
	p := Law{0.25, 0, 0.75}
	q, _ := Extinction(p.GF, 1e-13)
	near(t, "q", q, 1.0/3, 1e-9)
	near(t, "f_2(0)", iterate(p.GF, 2), 19.0/64, 1e-12)
	near(t, "f_3(0)", iterate(p.GF, 3), 0.3161, 1e-4)
	near(t, "P(N=3)", Law{1. / 3, 1. / 3, 1. / 3}.Progeny(3)[3], 2.0/27, 1e-12)
}

func TestPoissonExtinction(t *testing.T) {
	for a, want := range map[float64]float64{1.1: .824, 1.2: .686, 1.4: .489, 1.5: .417, 2: .203, 3: .0595} {
		q, _ := Extinction(PoissonGF(a), 1e-13)
		unit := 1e-3
		if a == 3 {
			unit = 1e-4
		}
		near(t, "Poisson q", q, want, unit)
	}
	q, _ := Extinction(PoissonGF(2), 1e-13)
	near(t, "q(2)", q, 0.2032, 1e-4)
	near(t, "three founders", 1-q*q*q, 0.992, 1e-3)
	near(t, "dual mean", 2*q, 0.4064, 1e-4)
	near(t, "mean of a dying line", 1/(1-2*q), 1.68, 1e-2)
	// The epidemic with an exponential infective time.
	r, _ := Extinction(func(s float64) float64 { return 1 / (1 + 2*(1-s)) }, 1e-13)
	near(t, "geometric q", r, 0.5, 1e-9)
}

func TestPitfall(t *testing.T) {
	p := make(Law, 21)
	p[0], p[20] = 0.9, 0.1
	m, _ := p.Moments()
	near(t, "m", m, 2, 1e-9)
	q, _ := Extinction(p.GF, 1e-13)
	near(t, "q", q, 0.918, 1e-3)
	r := Types([][]float64{{1.2, .3}, {0, .5}}, 1e-13)
	if r[0] > 0.9 || r[1] < 1-1e-9 {
		t.Errorf("q = %v", r)
	}
}

func TestBinaryProgeny(t *testing.T) {
	pr := Law{.25, 0, .75}.Progeny(7)
	for i, w := range []float64{.25, .0469, .0176, .0082} {
		near(t, "P(N=2k+1)", pr[2*i+1], w, 1e-4)
	}
	near(t, "sum", pr[1]+pr[3]+pr[5]+pr[7], .3227, 1e-4)
}

func TestTenFamilies(t *testing.T) {
	want := map[int][]int{
		1: {1, 1, 4, 8, 5, 1, 3, 4, 5, 6, 11, 24, 16, 7, 7, 2},
		2: {1, 1, 7, 10, 10, 14, 10, 12, 18, 12, 16, 39, 43, 60, 69, 107},
		4: {1, 1, 0},
	}
	draw := lotka(t).Sampler(newRNG(2))
	for i := 1; i <= 10; i++ {
		w, ok := want[i]
		if !ok {
			w = []int{1, 0}
		}
		if z := Generations(draw, 15, 1000); !slices.Equal(z, w) {
			t.Errorf("family %d: %v", i, z)
		}
	}
}

func TestManyLines(t *testing.T) {
	if testing.Short() {
		t.Skip("simulates 100000 lines")
	}
	t.Parallel()
	draw := lotka(t).Sampler(newRNG(1))
	dead, stopped := 0, 0
	for range 100000 {
		z := Generations(draw, 50, 1000)
		if z[len(z)-1] == 0 {
			dead++
		} else if len(z) <= 50 {
			stopped++
		}
	}
	if dead != 88061 || stopped != 10247 {
		t.Errorf("dead %d, stopped %d", dead, stopped)
	}
}

func TestCritical(t *testing.T) {
	binary := Law{0.5, 0, 0.5}
	near(t, "n=100", 100*(1-iterate(binary.GF, 100)), 1.879, 1e-3)
	near(t, "n=1000", 1000*(1-iterate(binary.GF, 1000)), 1.983, 1e-3)
	geo := func(s float64) float64 { return 1 / (2 - s) }
	for _, n := range []int{1, 7, 100} {
		near(t, "geometric", 1-iterate(geo, n), 1/float64(n+1), 1e-9)
	}
}

func TestProgeny(t *testing.T) {
	p := lotka(t)
	pr := p.Progeny(100)
	near(t, "P(N=1)", pr[1], 0.498, 1e-3)
	near(t, "P(N=2)", pr[2], 0.105, 1e-3)
	near(t, "P(N=3)", pr[3], 0.054, 1e-3)
	sum := 0.0
	for _, x := range pr {
		sum += x
	}
	near(t, "P(N<=100)", sum, 0.868, 1e-3)
}

// tail returns the probability that the total progeny is above n for Poisson offspring with mean a.
func tail(a float64, n int) float64 {
	s := 1.0
	for k := 1; k <= n; k++ {
		s -= Borel(a, k)
	}
	return s
}

func TestBorel(t *testing.T) {
	near(t, "critical tail", tail(1, 1000), 0.0252, 1e-4)
	near(t, "P(N>5)", tail(.8, 5), 0.2073, 1e-4)
	near(t, "P(N>20)", tail(2, 20), 0.7968, 1e-4)
	sum, mean := 0.0, 0.0
	for k := 1; k < 500; k++ {
		sum += Borel(.5, k)
		mean += float64(k) * Borel(.5, k)
	}
	near(t, "sum", sum, 1, 1e-9)
	near(t, "mean", mean, 2, 1e-9)
	draw := Poisson(.5, newRNG(3))
	h := make([]float64, 9)
	for range 10000 {
		if n := Total(draw, 1000); n <= 8 {
			h[n]++
		}
	}
	for n := 1; n <= 8; n++ {
		b := Borel(.5, n)
		if math.Abs(h[n]/10000-b) > 4*math.Sqrt(b/10000) {
			t.Errorf("N = %d: simulated %.4f, formula %.4f", n, h[n]/10000, b)
		}
	}
}

func TestSmallEpidemics(t *testing.T) {
	if testing.Short() {
		t.Skip("simulates 100000 epidemics")
	}
	t.Parallel()
	const n, runs = 1000, 100000
	above5 := 0
	rng := newRNG(4)
	for range runs {
		if ReedFrost(n, .8/n, rng) > 5 {
			above5++
		}
	}
	near(t, "P(T>5)", float64(above5)/runs, 0.2081, 1e-4)
	near(t, "bound at k = 5", (.8+.8*.8)*25/n, 0.036, 1e-9)
}

func TestLargeEpidemics(t *testing.T) {
	if testing.Short() {
		t.Skip("simulates 20000 epidemics")
	}
	t.Parallel()
	const n, runs = 1000, 20000
	rng := newRNG(4)
	large, sum := 0, 0
	for range runs {
		if size := ReedFrost(n, 2.0/n, rng); size > 100 {
			large++
			sum += size
		}
	}
	near(t, "P(T>100)", float64(large)/runs, 0.794, 1e-3)
	near(t, "mean size", float64(sum)/float64(large), 798, 1)
}

func TestTypes(t *testing.T) {
	M := [][]float64{{.9, .6}, {.2, .5}}
	q := Types(M, 1e-13)
	near(t, "q_1", q[0], 0.7909, 1e-4)
	near(t, "q_2", q[1], 0.9227, 1e-4)
	for i, u := range []float64{3, 1} {
		near(t, "Mu", 3*M[i][0]+M[i][1], 1.1*u, 1e-9)
		near(t, "(1,1)M", M[0][i]+M[1][i], 1.1, 1e-9)
	}
}
