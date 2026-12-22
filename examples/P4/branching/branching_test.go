package branching

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/P4/data"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func lotka(t *testing.T) Law {
	c, err := data.Lotka("../data")
	if err != nil {
		t.Fatal(err)
	}
	return Counts(c)
}

func TestExplore(t *testing.T) {
	p := lotka(t)
	m, v := p.Moments()
	q, n := Extinction(p.GF, 1e-12)
	t.Logf("lotka m %.5f v %.5f q %.6f steps %d f'(q) %.5f VarW %.4f", m, v, q, n, p.Slope(q), v/(m*(m-1)))
	for _, tol := range []float64{1e-3, 1e-4, 1e-5} {
		q, n := Extinction(p.GF, tol)
		t.Logf("tol %g: %.6f %d", tol, q, n)
	}
	s := 0.0
	for k := 1; k <= 100; k++ {
		s = p.GF(s)
		switch k {
		case 1, 2, 3, 5, 10, 20, 30, 50, 100:
			t.Logf("f_%d(0) %.5f  surv %.5f", k, s, 1-s)
		}
	}
	t.Logf("Q law: %v", p)
	for _, a := range []float64{1.01, 1.1, 1.25, 1.5, 2, 2.5, 3} {
		q, n := Extinction(PoissonGF(a), 1e-12)
		t.Logf("poisson %.2f q %.5f %d", a, q, n)
	}
	rng := newRNG(1)
	draw := p.Sampler(rng)
	dead, big := 0, 0
	alive := map[int]int{}
	for range 100000 {
		z := Generations(draw, 50, 10000)
		if z[len(z)-1] == 0 {
			dead++
		} else if len(z) <= 50 {
			big++
		}
		for g := range z {
			if z[g] > 0 {
				alive[g]++
			}
		}
	}
	t.Logf("dead %d capped %d", dead, big)
	// opening: 10 families
	draw = p.Sampler(newRNG(2))
	for range 10 {
		t.Log(Generations(draw, 15, 1000))
	}
	bin := Law{0.5, 0, 0.5}
	geo := func(s float64) float64 { return 1 / (2 - s) }
	for name, f := range map[string]func(float64) float64{"bin": bin.GF, "geo": geo, "poi": PoissonGF(1)} {
		s := 0.0
		for k := 1; k <= 100000; k++ {
			s = f(s)
			if k == 10 || k == 100 || k == 1000 || k == 10000 || k == 100000 {
				t.Logf("%s n %d nP %.5f", name, k, float64(k)*(1-s))
			}
		}
	}
	sum, mean := 0.0, 0.0
	for k := 1; k < 2000; k++ {
		sum += Borel(.5, k)
		mean += float64(k) * Borel(.5, k)
	}
	t.Logf("borel sum %.12f mean %.12f  %.4f %.4f %.4f", sum, mean, Borel(.5, 1), Borel(.5, 2), Borel(.5, 3))
	for _, a := range []float64{.5, .9, 1, 2} {
		s := 0.0
		for k := 1; k <= 1000; k++ {
			s += Borel(a, k)
			if k == 10 || k == 30 || k == 100 || k == 1000 {
				t.Logf("borel %.1f P(N<=%d) %.5f", a, k, s)
			}
		}
	}
	pr := p.Progeny(400)
	c := 0.0
	for k, x := range pr {
		c += x
		if k < 6 || k == 400 || k == 100 {
			t.Logf("lotka N=%d %.5f cum %.5f", k, x, c)
		}
	}
	draw = Poisson(.5, newRNG(3))
	h := make([]int, 12)
	for range 10000 {
		h[min(Total(draw, 1000), 11)]++
	}
	t.Log("borel sim", h)
	for _, n := range []int{100, 1000, 10000} {
		for _, r := range []float64{.8, 2} {
			rng := newRNG(4)
			runs := 100000
			if n == 10000 {
				runs = 2000
			}
			le := map[int]int{}
			lg, lgs := 0, 0.0
			for range runs {
				T := ReedFrost(n, r/float64(n), rng)
				for _, k := range []int{5, 10, 20, 30} {
					if T > k {
						le[k]++
					}
				}
				if T > n/10 {
					lg++
					lgs += float64(T)
				}
			}
			t.Logf("RF n %d R %.1f >k: %v  large %d mean %.2f", n, r, le, lg, lgs/float64(max(lg, 1)))
		}
	}
	for _, a := range []float64{.8, 2} {
		for _, k := range []int{5, 10, 20, 30} {
			s := 0.0
			for j := 1; j <= k; j++ {
				s += Borel(a, j)
			}
			t.Logf("P(N>%d) a=%.1f: %.5f", k, a, 1-s)
		}
	}
	t.Log(Types([][]float64{{.9, .6}, {.2, .5}}, 1e-12))
	_ = math.Pi
}
