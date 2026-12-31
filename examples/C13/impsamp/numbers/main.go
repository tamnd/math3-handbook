// Command numbers prints every number of C13, Chapter 4, from fixed seeds. It runs for about a minute.
package main

import (
	"fmt"
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C13/impsamp"
	"github.com/tamnd/math3-handbook/examples/C13/mcint"
)

func rng(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

func show(name string, w mcint.Welford, exact float64) {
	fmt.Printf("%s: n=%d est=%.6e se=%.3e relse=%.4f err/se=%.2f\n", name, w.N(), w.Mean(), w.StdErr(),
		w.StdErr()/w.Mean(), (w.Mean()-exact)/w.StdErr())
}

// simpson integrates g over [lo, hi] with m (even) intervals.
func simpson(g func(float64) float64, lo, hi float64, m int) float64 {
	h := (hi - lo) / float64(m)
	s := g(lo) + g(hi)
	for i := 1; i < m; i++ {
		c := 2.0
		if i%2 == 1 {
			c = 4
		}
		s += c * g(lo+float64(i)*h)
	}
	return s * h / 3
}

func main() {
	// 4.1: P(Z > 5).
	p := impsamp.NormalTail(5)
	fmt.Printf("4.1 p=%.8e\n", p)
	fmt.Printf("4.1 crude: relvar=(1-p)/p=%.4e n(eps=0.1)=%.4e P(no hit in 1e6)=%.4f\n", (1-p)/p,
		(1-p)/(p*0.01), math.Exp(1e6*math.Log1p(-p)))
	r := rng(2026, 4)
	hits := 0
	for range 1000000 {
		if r.NormFloat64() > 5 {
			hits++
		}
	}
	fmt.Printf("4.1 crude n=1e6 seed (2026,4): hits=%d\n", hits)
	m2 := impsamp.ShiftedSecondMoment(5, 5)
	rv := m2/(p*p) - 1
	fmt.Printf("4.1 shift 5: second moment=%.6e = e^25 P(Z>10); relvar=%.4f relse(1e4)=%.4f\n", m2, rv,
		math.Sqrt(rv/1e4))
	for _, n := range []int{100, 10000, 1000000} {
		show(fmt.Sprintf("4.1 shift 5 seed (2026,4)"), impsamp.ShiftedTail(5, 5, n, rng(2026, 4)), p)
	}

	// 4.2: the optimal density and proposals near it.
	mu := impsamp.BestShift(5)
	fmt.Printf("4.2 best shift mu=%.6f relvar=%.4f (shift 5: %.4f)\n", mu,
		impsamp.ShiftedSecondMoment(5, mu)/(p*p)-1, rv)
	for _, lam := range []float64{4, 5, 5.2, 6} {
		fmt.Printf("4.2 exp proposal lambda=%.2f relvar=%.6f\n", lam, impsamp.ExpSecondMoment(5, lam)/(p*p)-1)
	}
	best, bv := 0.0, math.Inf(1)
	for lam := 4.0; lam <= 7; lam += 1e-5 {
		if v := impsamp.ExpSecondMoment(5, lam); v < bv {
			best, bv = lam, v
		}
	}
	fmt.Printf("4.2 best exp lambda=%.4f relvar=%.6f\n", best, bv/(p*p)-1)
	show("4.2 exp lambda=5 seed (2026,5)", impsamp.ExpTail(5, 5, 10000, rng(2026, 5)), p)
	fmt.Printf("4.2 mean of optimal density = E[Z | Z > 5] = %.6f\n", impsamp.NormalPdf(5)/p)

	// 4.3: posterior mean, prior Cauchy, one observation y = 3 from N(t, 1), proposal N(3, 1).
	y := 3.0
	num := simpson(func(t float64) float64 { return t / (1 + t*t) * impsamp.NormalPdf(t-y) }, y-14, y+14, 200000)
	den := simpson(func(t float64) float64 { return 1 / (1 + t*t) * impsamp.NormalPdf(t-y) }, y-14, y+14, 200000)
	post := num / den
	fmt.Printf("4.3 exact posterior mean=%.6f normalizing E_q[1/(1+t^2)]=%.6f\n", post, den)
	for _, n := range []int{100, 10000} {
		r = rng(2026, 6)
		ws := make([]float64, n)
		fs := make([]float64, n)
		for i := range n {
			t := y + r.NormFloat64()
			ws[i] = 1 / (1 + t*t)
			fs[i] = t
		}
		est, se := impsamp.SelfNormalized(ws, fs)
		fmt.Printf("4.3 SNIS n=%d seed (2026,6): est=%.5f se=%.5f err/se=%.2f ESS=%.1f\n", n, est, se,
			(est-post)/se, impsamp.ESS(ws))
	}
	// The limit variance E_q[w^2 (f - theta)^2] / (E_q w)^2 by quadrature, for exercise 12 and the text.
	va := simpson(func(t float64) float64 {
		w := 1 / (1 + t*t)
		return w * w * (t - post) * (t - post) * impsamp.NormalPdf(t-y)
	}, y-14, y+14, 200000)
	vb := simpson(func(t float64) float64 { w := 1 / (1 + t*t); return w * w * impsamp.NormalPdf(t-y) },
		y-14, y+14, 200000) - den*den
	cab := simpson(func(t float64) float64 {
		w := 1 / (1 + t*t)
		return w * (t - post) * (w - den) * impsamp.NormalPdf(t-y)
	}, y-14, y+14, 200000)
	fmt.Printf("4.3 limit sd of sqrt(n)(est - theta)=%.5f; Var A=%.6e Var B=%.6e Cov(A,B)=%.6e corr=%.4f\n",
		math.Sqrt(va)/den, va, vb, cab, cab/math.Sqrt(va*vb))
	// Exercise 12: the joint law of (sqrt(n) Abar, sqrt(n)(Bbar - c)) over 4000 runs of n = 1000.
	{
		var sa, sb, saa, sbb, sab float64
		runs, n := 4000, 1000
		r = rng(2026, 12)
		for range runs {
			var a, b float64
			for range n {
				t := y + r.NormFloat64()
				w := 1 / (1 + t*t)
				a += w * (t - post)
				b += w - den
			}
			a /= math.Sqrt(float64(n))
			b /= math.Sqrt(float64(n))
			sa += a
			sb += b
			saa += a * a
			sbb += b * b
			sab += a * b
		}
		fr := float64(runs)
		ma, mb := sa/fr, sb/fr
		vA, vB, cAB := saa/fr-ma*ma, sbb/fr-mb*mb, sab/fr-ma*mb
		fmt.Printf("ex12 runs=%d n=%d seed (2026,12): mean A=%.5f mean B=%.5f var A=%.6e var B=%.6e cov=%.6e corr=%.4f\n",
			runs, n, ma, mb, vA, vB, cAB, cAB/math.Sqrt(vA*vB))
	}

	// 4.4: Gaussian shift, target N(a, 1), proposal N(0, 1), f = 1.
	for _, a := range []float64{3, 4} {
		L := a * a / 2
		fmt.Printf("4.4 a=%.0f L=%.2f e^L=%.1f chi2=e^(a^2)-1=%.4e\n", a, L, math.Exp(L), math.Expm1(a*a))
		ns := []int{10, 100, 1000, 10000, 100000, 1000000}
		errs := make([]float64, len(ns))
		reps := 200
		for rep := range reps {
			r = rng(2026, 100+uint64(rep))
			s := 0.0
			j := 0
			for i := 1; i <= ns[len(ns)-1]; i++ {
				x := r.NormFloat64()
				s += math.Exp(a*x - L)
				if i == ns[j] {
					errs[j] += math.Abs(s/float64(i) - 1)
					j++
				}
			}
		}
		for j, n := range ns {
			t := math.Log(float64(n)) - L
			bound := math.NaN()
			if t >= 0 {
				bound = math.Exp(-t/4) + 2*math.Sqrt(impsamp.NormalTail(t/(2*a)))
			}
			fmt.Printf("4.4 a=%.0f n=%d log n=%.2f mean|I_n-1|=%.4f (200 runs, seeds (2026,100+k)) sd formula=%.4f CD bound=%.4f\n",
				a, n, math.Log(float64(n)), errs[j]/float64(reps), math.Sqrt(math.Expm1(a*a)/float64(n)), bound)
		}
	}

	// 4.5: target (N(-5,1) + N(5,1))/2, proposal N(5, 1). The weight is (1 + e^(-10x))/2.
	{
		n := 10000
		r = rng(2026, 7)
		ws := make([]float64, n)
		fs := make([]float64, n)
		for i := range n {
			x := 5 + r.NormFloat64()
			ws[i] = 0.5 + 0.5*math.Exp(-10*x)
			if x < 0 {
				fs[i] = 1
			}
		}
		est, se := impsamp.SelfNormalized(ws, fs)
		e := impsamp.ESS(ws)
		chi2 := (math.Exp(100) - 1) / 4
		fmt.Printf("4.5 missed mode n=%d seed (2026,7): ESS=%.2f ESS/n=%.6f est P(X<0)=%.4e se=%.2e chi2=%.4e limit=%.4e\n",
			n, e, e/float64(n), est, se, chi2, 1/(1+chi2))
		for _, s2 := range []float64{2, 0.4} {
			if 2*s2-1 > 0 {
				fmt.Printf("4.5 N(0,%.1f) for N(0,1): E w^2=%.6f limit ESS/n=%.6f\n", s2, s2/math.Sqrt(2*s2-1),
					math.Sqrt(2*s2-1)/s2)
			}
		}
		fmt.Printf("4.5 N(1.5,1) for N(0,1): chi2=%.4f limit ESS/n=%.6f\n", math.Expm1(2.25), math.Exp(-2.25))
	}

	// 4.6: fair coins, a = 0.8.
	pc, a := 0.5, 0.8
	I := impsamp.CoinRate(a, pc)
	fmt.Printf("4.6 I(0.8)=%.6f lambda=log 4=%.6f\n", I, math.Log(4))
	for _, n := range []int{25, 50, 100, 200, 400, 800, 1600} {
		k := int(math.Ceil(a*float64(n) - 1e-9))
		tail := impsamp.BinomialTail(n, k, pc)
		m2 := impsamp.TiltedSecondMoment(n, k, pc, a)
		fmt.Printf("4.6 n=%d k=%d p_n=%.6e (1/n)log p_n=%.5f (1/n)log E R^2=%.5f relvar tilt=%.4f relvar crude=%.4e\n",
			n, k, tail, math.Log(tail)/float64(n), math.Log(m2)/float64(n), m2/(tail*tail)-1, (1-tail)/tail)
	}
	{
		n, k := 100, 80
		tail := impsamp.BinomialTail(n, k, pc)
		show("4.6 tilted n=100 runs=1e4 seed (2026,8)", impsamp.TiltedCoins(n, k, pc, a, 10000, rng(2026, 8)), tail)
		fmt.Printf("4.6 bound e^(-nI)/p - 1 = %.4f; e^(-nI)=%.6e\n",
			math.Exp(-float64(n)*I)/tail-1, math.Exp(-float64(n)*I))
	}

	// 4.7: Siegmund, increments uniform on [-1.2, 1].
	g := impsamp.UniformGamma(1.2, 1)
	fmt.Printf("4.7 gamma=%.6f e^(2 gamma)-1=%.4f tilted mean=%.6f\n", g, math.Expm1(2*g),
		(math.Exp(g)*(1-1/g)+math.Exp(-1.2*g)*(1.2+1/g))/(2.2*g))
	for _, u := range []float64{5, 10, 20, 50} {
		r = rng(2026, 9)
		var w mcint.Welford
		steps := 0
		for range 100000 {
			w.Add(impsamp.Siegmund(u, g, func() float64 { steps++; return impsamp.UniformTilted(1.2, 1, g, r) }))
		}
		fmt.Printf("4.7 u=%.0f psi=%.6e se=%.2e rel sd per run=%.4f lower=%.4e upper=%.4e mean steps=%.1f\n", u,
			w.Mean(), w.StdErr(), math.Sqrt(w.Var())/w.Mean(), math.Exp(-g*(u+1)), math.Exp(-g*u),
			float64(steps)/1e5)
	}
	{
		r = rng(2026, 10)
		c := impsamp.CrudeRuin(5, 1500, 100000, func() float64 { return -1.2 + 2.2*r.Float64() })
		fmt.Printf("4.7 crude u=5 n=1e5 1500 steps seed (2026,10): est=%.5e se=%.2e\n", c.Mean(), c.StdErr())
	}

	// 4.8: defensive mixture. Target N(0,1), f = x^2, proposal N(0, 0.4).
	pi := impsamp.Normal(0, 1)
	q := impsamp.Normal(0, math.Sqrt(0.4))
	f := func(x float64) float64 { return x * x }
	for s := range uint64(5) {
		r = rng(2026, 20+s)
		w := impsamp.Plain(10000, func() float64 { return q.Draw(r) },
			func(x float64) float64 { return pi.Pdf(x) / q.Pdf(x) }, f)
		r = rng(2026, 20+s)
		d := impsamp.Defensive(10000, 0.1, pi, q, f, r)
		fmt.Printf("4.8 seed (2026,%d): plain est=%.4f se=%.4f | defensive a=0.1 est=%.4f se=%.4f\n", 20+s,
			w.Mean(), w.StdErr(), d.Mean(), d.StdErr())
	}
	fmt.Printf("4.8 bound on the sd of the defensive estimate: sqrt(10*3/1e4)=%.4f\n", math.Sqrt(30.0/1e4))
	// The exact variance of one defensive term, by quadrature.
	m2d := simpson(func(x float64) float64 {
		pp := pi.Pdf(x)
		mix := 0.1*pp + 0.9*q.Pdf(x)
		return pp * pp / mix * x * x * x * x
	}, -12, 12, 240000)
	fmt.Printf("4.8 exact variance of one defensive term=%.5f sd(1e4)=%.5f\n", m2d-1, math.Sqrt((m2d-1)/1e4))
	// 4.8: balance heuristic with N(-1.5, 1) and N(1.5, 1), 20 draws each, for the integral of x^2 phi(x) = 1.
	{
		qs := []impsamp.Density{impsamp.Normal(-1.5, 1), impsamp.Normal(1.5, 1)}
		gg := func(x float64) float64 { return x * x * impsamp.NormalPdf(x) }
		var w mcint.Welford
		for s := range uint64(10000) {
			w.Add(impsamp.Balance([]int{20, 20}, qs, gg, rng(2026, 1000+s)))
		}
		fmt.Printf("4.8 balance 10^4 runs of 20+20: mean=%.5f se=%.5f sd per run=%.4f\n", w.Mean(), w.StdErr(),
			math.Sqrt(w.Var()))
		for j, qq := range qs {
			var v mcint.Welford
			r = rng(2026, 30+uint64(j))
			for range 400000 {
				x := qq.Draw(r)
				v.Add(gg(x) / qq.Pdf(x))
			}
			fmt.Printf("4.8 proposal %d alone, 40 draws: sd per run=%.4f\n", j, math.Sqrt(v.Var()/40))
		}
		// Exact: for q = N(m, 1), E_q (x^2 phi / q)^2 = e^(m^2) E (Z - m)^4 = e^(m^2) (m^4 + 6 m^2 + 3).
		m := 1.5
		v := math.Exp(m*m)*(m*m*m*m+6*m*m+3) - 1
		fmt.Printf("4.8 one proposal alone, exact: variance of one term=%.4f sd of 40 draws=%.4f\n", v, math.Sqrt(v/40))
	}
}
