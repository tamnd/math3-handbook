// Command numbers prints every number of C13, Chapter 8, from exact formulas, quadrature and fixed seeds.
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/math3-handbook/examples/C13/drift"
)

func main() {
	fmt.Println("== Section 8.1: binned d_TV of random walk Metropolis (uniform step on [-1, 1]) from x0 = 3, 10^4 chains, 20 bins of mass 1/20")
	gs := drift.BinnedTV(drift.GaussLog, drift.GaussCDF, 3, 1, 10000, 400, 20, drift.Seeded(2026, 81))
	cs := drift.BinnedTV(drift.CauchyLog, drift.CauchyCDF, 3, 1, 10000, 400, 20, drift.Seeded(2026, 82))
	for _, n := range []int{0, 5, 10, 15, 20, 25, 30, 40, 50, 100, 200, 400} {
		fmt.Printf("n %3d  normal %.4f  Cauchy %.4f\n", n, gs[n], cs[n])
	}
	fl := drift.BinnedTVFloor(10000, 20, 1000, drift.Seeded(2026, 83))
	fmt.Printf("floor of the binned estimate for exact draws, mean over 1000 samples: %.4f\n", fl)
	fmt.Printf("Cauchy tail pi(|x| > t) = (2/pi) arctan(1/t): t = 10 %.4f, t = 20 %.4f, t = 40 %.4f\n",
		2/math.Pi*math.Atan(0.1), 2/math.Pi*math.Atan(0.05), 2/math.Pi*math.Atan(1.0/40))

	fmt.Println("== Section 8.2: AR(1) with V = 1 + x^2")
	for _, rho := range []float64{0.5, 0.9} {
		g, K := drift.AR1Drift(rho)
		v := func(x float64) float64 { return 1 + x*x }
		fmt.Printf("rho %.1f gamma %.4f K %.4f  2K/(1-gamma) %.4f  PV(2) quadrature %.6f formula %.6f  pi(V) = 2, K/(1-gamma) %.4f\n",
			rho, g, K, 2*K/(1-g), drift.AR1PV(v, rho, 2), g*5+K, K/(1-g))
	}

	fmt.Println("== Section 8.3: Harris constants for AR(1), rho = 0.5, V = 1 + x^2")
	for _, R := range []float64{5, 6, 7, 8, 10} {
		h := drift.AR1Harris(0.5, R)
		fmt.Printf("R %4.1f c %.4f eps %.6f eps0 %.6f beta %.6f gamma0 %.6f alphabar %.6f C %.4f\n",
			R, math.Sqrt(R-1), h.Eps, h.Eps0, h.Beta, h.Gamma0, h.Alpha, h.C)
	}
	fmt.Println("least alphabar over R in (4, 84], against the exact rate rho (exercise)")
	for _, rho := range []float64{0.1, 0.3, 0.5, 0.7, 0.9} {
		h := drift.AR1HarrisOpt(rho)
		fmt.Printf("rho %.1f R %.3f eps %.3e eps0 %.3e beta %.3e alphabar %.6f  1 - alphabar %.3e\n",
			rho, h.R, h.Eps, h.Eps0, h.Beta, h.Alpha, 1-h.Alpha)
	}

	fmt.Println("== Section 8.4: the reflected walk, p = 0.3")
	w := drift.Walk{P: 0.3}
	pr := w.Proof()
	fmt.Printf("z %.4f lambda %.4f b %.4f  2b/(1-lambda) %.4f R %.4f level set {0..%d} k %d m %d theta %.4f eps %.4f\n",
		pr.Z, pr.Lambda, pr.B, 2*pr.B/(1-pr.Lambda), pr.R, pr.Top, pr.K, pr.M, pr.Theta, pr.Theta/2)
	fmt.Printf("P^m: gamma_m %.4f K_m %.4f eps0 %.4f beta %.4f alphabar %.6f rate alphabar^(1/m) %.6f\n",
		pr.H.Gamma, pr.H.K, pr.H.Eps0, pr.H.Beta, pr.H.Alpha, pr.Rate)
	tv := w.TVFromZero(200)
	fmt.Printf("exact d_TV(P^n(0,.), pi): n 10 %.4e n 50 %.4e n 100 %.4e n 200 %.4e; (d(200)/d(100))^(1/100) %.4f\n",
		tv[10], tv[50], tv[100], tv[200], math.Pow(tv[200]/tv[100], 0.01))
	fmt.Printf("pi(0) = 1 - p/q = %.4f\n", w.Pi(0))

	fmt.Println("== Section 8.5: random walk Metropolis on N(0, 1), uniform step on [-1, 1], V = e^{s|x|}")
	for _, c := range [][2]float64{{1, 0.5}, {2, 1}} {
		a, s := c[0], c[1]
		g := drift.RWMRate(s, a, 1)
		K := math.Exp(s * (a + 2))
		R := 2 * K / (1 - g)
		fmt.Printf("a = x0 = %.0f s %.2f gamma = r(s) %.6f K = e^{s(x0+2b)} %.4f 2K/(1-gamma) %.2f level set |x| <= %.3f\n",
			a, s, g, K, R, math.Log(R)/s)
	}
	for _, x := range []float64{0, 1, 2, 3, 5, 10} {
		fmt.Printf("PV/V at x = %4.1f: %.6f\n", x, drift.RWMDriftRatio(drift.GaussLog, 0.5, 1, x))
	}
	fmt.Printf("limit 1/2 + (1 - e^{-s})/(2s) at s = 1/2: %.6f\n", drift.RWMDriftLimit(0.5, 1))
	fmt.Printf("Laplace target, a = 1, x0 = 0, s = 1/2: r(s) %.6f\n", drift.RWMRate(0.5, 1, 1))
	fmt.Printf("independence sampler, gamma target, beta = 1/2: M = 4/e %.4f rate 1 - e/4 = %.4f; q = N(0,2) for N(0,1): M = sqrt 2 %.4f rate %.4f\n",
		4/math.E, 1-math.E/4, math.Sqrt2, 1-1/math.Sqrt2)
	fmt.Printf("(1 - e/4)^10 = %.3e  (1 - e/4)^20 = %.3e\n", math.Pow(1-math.E/4, 10), math.Pow(1-math.E/4, 20))

	fmt.Println("== Section 8.6: Poisson equation")
	fmt.Printf("AR(1) rho 0.9, f = x: g = x/(1 - rho) = %.1f x, sigma^2 = (1 + rho)/(1 - rho) = %.1f\n", 1/(1-0.9), 1.9/0.1)
	gr := drift.NewGrid(drift.GaussLog, 7, 0.01, 1)
	f := append([]float64(nil), gr.X...)
	u, it, s2 := gr.Poisson(f, 1e-12, 500000)
	fmt.Printf("RWM grid L 7 h 0.01, f = x: %d terms, sigma^2 %.4f\n", it, s2)
	for _, x := range []float64{0.5, 1, 2, 3, 4} {
		i := int(math.Round((x + 7) / 0.01))
		fmt.Printf("g(%.1f) = %.4f  g(x)/x %.4f\n", x, u[i], u[i]/x)
	}
	g0, g1, ts := drift.TwoState(0.2, 0.3)
	fmt.Printf("two-state p 0.2 q 0.3: g(0) %.4f g(1) %.4f sigma^2 %.4f Var f %.4f\n", g0, g1, ts, 0.24)

	fmt.Println("== Section 8.8: checks by simulation")
	var rv []float64
	for s := uint64(0); s < 10; s++ {
		x := drift.RWMPath(drift.GaussLog, 0, 1, 1000000, drift.Seeded(2026, 860+s))
		rv = append(rv, drift.BatchVar(x, 1000))
	}
	m, se := drift.MeanSE(rv)
	fmt.Printf("RWM f = x, batch means b = 1000, n = 10^6, 10 seeds (2026, 860..869): %.3f (se %.3f); theoretical se 16.26 sqrt(2b/n)/sqrt(10) = %.3f\n",
		m, se, 16.26*math.Sqrt(2*1000/1e6)/math.Sqrt(10))
	var cv []float64
	r := drift.Seeded(2026, 88)
	for k := 0; k < 10000; k++ {
		x := drift.AR1Path(0.9, 1000, r)
		s := 0.0
		for _, v := range x {
			s += v
		}
		cv = append(cv, s/math.Sqrt(1000))
	}
	cm, _ := drift.MeanSE(cv)
	q := 0.0
	for _, v := range cv {
		q += (v - cm) * (v - cm)
	}
	exact := 1.0
	for k := 1; k < 1000; k++ {
		exact += 2 * (1 - float64(k)/1000) * math.Pow(0.9, float64(k))
	}
	fmt.Printf("AR(1) rho 0.9, n = 1000, 10^4 runs (2026, 88): sample variance of sqrt(n) mean %.3f, exact finite-n %.3f, limit 19\n",
		q/float64(len(cv)-1), exact)

	fmt.Println("== Section 8.9: batch means")
	bs := []int{10, 30, 100, 300, 1000, 3000, 10000}
	est := make([][]float64, len(bs))
	for s := uint64(0); s < 20; s++ {
		x := drift.AR1Path(0.9, 1000000, drift.Seeded(2026, 890+s))
		for i, b := range bs {
			est[i] = append(est[i], drift.BatchVar(x, b))
		}
	}
	for i, b := range bs {
		m, se := drift.MeanSE(est[i])
		sd := se * math.Sqrt(20)
		fmt.Printf("AR(1) rho 0.9 n 10^6 b %5d: mean over 20 seeds (2026, 890..909) %.3f (se %.3f) sd %.3f  theory sd sqrt(2b/n)*19 %.3f\n",
			b, m, se, sd, math.Sqrt(2*float64(b)/1e6)*19)
	}
	gam := -2 * 0.9 / ((1 - 0.9) * (1 - 0.9))
	fmt.Printf("AR(1) rho 0.9: Gamma = -2 sum k gamma_k = -2 rho/(1-rho)^2 = %.1f; bias expansion 19 + Gamma/b:", gam)
	for _, b := range bs {
		fmt.Printf(" b %d: %.2f;", b, 19+gam/float64(b))
	}
	fmt.Printf(" MSE-optimal b* = (Gamma^2 n/sigma^4)^(1/3) = %.0f for n 10^6\n", math.Cbrt(gam*gam*1e6/(19*19)))
	fmt.Print("AR(1) rho 0.9: exact mean V_b - (V_ab - V_b)/(a - 1) of the estimator for n 10^6, and the omitted term 180*0.9^b/b:")
	for _, b := range bs {
		fmt.Printf(" b %d: %.4f, %.4f;", b, drift.AR1BatchVarMean(0.9, 1000000, b), 180*math.Pow(0.9, float64(b))/float64(b))
	}
	fmt.Println()
	fmt.Printf("AR(1) rho 0.5: sigma^2 %.4f, Gamma %.4f, ESS for n 10^4 %.1f\n", 1.5/0.5, -2*0.5/0.25, 1e4/3)
	var gv []float64
	for s := uint64(0); s < 20; s++ {
		x := drift.GibbsXPath(0.9, 1000000, drift.Seeded(2026, 910+s))
		gv = append(gv, drift.BatchVar(x, 1000))
	}
	gm, gse := drift.MeanSE(gv)
	fmt.Printf("Gibbs rho 0.9, x after each sweep, exact (1 + rho^2)/(1 - rho^2) = %.4f; batch means b 1000 n 10^6 20 seeds (2026, 910..929): %.3f (se %.3f)\n",
		1.81/0.19, gm, gse)
	gg := -2 * 0.81 / (0.19 * 0.19)
	fmt.Printf("Gibbs: theoretical se %.4f; Gamma %.2f; bias expansion mean at b 1000 %.3f\n",
		1.81/0.19*math.Sqrt(2*1000/1e6)/math.Sqrt(20), gg, 1.81/0.19+gg/1000)
	fmt.Printf("ESS/n: AR(1) 0.9 %.4f (1/19); Gibbs 0.9 %.4f\n", 1.0/19, 0.19/1.81)
}
