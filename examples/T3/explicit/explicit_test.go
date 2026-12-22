package explicit

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

func TestProbe(t *testing.T) {
	g := Heights(1000)
	t.Log(len(g), g[299], g[9], g[49], g[99], SquareSum(g), 2+Euler-math.Log(4*math.Pi), TailBound(1000, g))
	for _, T := range []float64{50, 100, 200, 500, 1000} {
		S, st, err := Argument(T)
		n, d, e2 := Count(T)
		t.Log(T, S, st, err, n, d, e2, SmoothPart(T))
	}
	la := Mangoldt(1000000)
	for _, x := range []float64{20.5, 50.5, 97, 100.5, 1000.5} {
		t.Logf("%v %.4f %.4f %.4f %.4f %.4f %.4f", x, Psi0(x, la), PsiFromZeros(x, nil), PsiFromZeros(x, g[:10]), PsiFromZeros(x, g[:50]), PsiFromZeros(x, g[:100]), PsiFromZeros(x, g[:300]))
	}
	// waves
	for i := 0; i < 10; i++ {
		t.Logf("%d %.6f amp %.4f period %.4f", i+1, g[i], 2/math.Hypot(.5, g[i]), 2*math.Pi/g[i])
	}
	// smooth proofs
	for _, iv := range [][2]float64{{19, 23}, {49, 53}, {97, 101}, {199, 211}, {997, 1009}, {113, 121}, {241, 243}} {
		x := math.Sqrt(iv[0] * iv[1])
		for m := 1; m <= 12; m++ {
			d := math.Log(iv[1]/iv[0]) / 2 / float64(m)
			v, b := SmoothPsi(x, d, m, 1000, g)
			t.Logf("%v m=%d d=%.5f v=%.5f b=%.5f true=%.5f", iv, m, d, v, b, Psi(x, la))
		}
	}
	// max
	best, at := 0.0, 0
	s := 0.0
	hi, lo := 0.0, 0.0
	for n := 1; n <= 1000000; n++ {
		s += la[n]
		x := float64(n)
		r := (s - x) / math.Sqrt(x)
		if n >= 10 && n <= 1100 && math.Abs(r) > best {
			best, at = math.Abs(r), n
		}
		if n >= 10 {
			if r > hi {
				hi = r
				t.Log("hi", n, r)
			}
			if q := (s - la[n] - x) / math.Sqrt(x); q < lo {
				lo = q
				t.Log("lo", n, q)
			}
		}
		if n == 1000 || n == 10000 || n == 100000 || n == 1000000 {
			l := math.Log(x)
			t.Logf("n=%d psi-x=%.4f sqrtlog2=%.1f /8pi=%.2f xexp=%.1f sqrt=%.1f", n, s-x, math.Sqrt(x)*l*l, math.Sqrt(x)*l*l/8/math.Pi, x*math.Exp(-math.Sqrt(l)), math.Sqrt(x))
		}
	}
	t.Log("max", best, at)
	// S extremes, unit intervals
	mx, mT := 0, 0.0
	for i := range g {
		j := i
		for j < len(g) && g[j] <= g[i]+1 {
			j++
		}
		if j-i > mx {
			mx, mT = j-i, g[i]
		}
	}
	t.Log("unit", mx, mT)
	gap := 0.0
	for i := 1; i < len(g); i++ {
		gap = max(gap, g[i]-g[i-1])
	}
	t.Log("gap", gap)
	sh, sl := 0.0, 0.0
	for i, x := range g {
		a := float64(i+1) - 1 - zeta.Theta(x)/math.Pi
		if a > sh {
			sh = a
			t.Log("Shi", x, a)
		}
		if a-1 < sl {
			sl = a - 1
			t.Log("Slo", x, a-1)
		}
	}
	// characters
	c := characters.Quadratic(-4)
	gc := characters.Zeros(c, 0, 100, 0.02)
	t.Log("chi-4 zeros", len(gc), gc[:10])
	c3 := characters.Quadratic(-3)
	t.Log("chi-3 zeros<30", len(characters.Zeros(c3, 0, 30, 0.02)), len(characters.Zeros(c3, 0, 100, 0.02)))
	k := -math.Log(4) + 2*(math.Log(math.Gamma(.25))-math.Log(math.Gamma(.75)))
	for _, x := range []float64{20.5, 50.5, 100.5, 1000.5} {
		v := -k + math.Atanh(1/x)
		v10 := v
		for i, h := range gc {
			v -= Wave(x, h)
			if i < 10 {
				v10 -= Wave(x, h)
			}
		}
		t.Log("psi chi", x, real(PsiChi(x, c, la)), v10, v, -k)
	}
	for _, y := range []float64{0.5, 0.9, 1, 1.1, 2} {
		t.Log("kernel", y, Kernel(y, 1, 5, 4000), Kernel(y, 1, 20, 4000), Kernel(y, 1, 80, 8000))
	}
	// Landau
	for _, x := range []float64{2, 3, 4, 5, 6, 7} {
		sum := 0.0
		for _, h := range g {
			sum += Wave(x, h) * 0
			sum += math.Sqrt(x) * math.Cos(h*math.Log(x))
		}
		t.Log("landau", x, sum, -1000*la[int(x)]/2/math.Pi)
	}
}
