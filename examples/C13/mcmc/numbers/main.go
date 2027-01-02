// Command numbers prints every number of C13, Chapter 7, from exact formulas and from fixed seeds.
package main

import (
	"fmt"
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C13/mcmc"
)

func main() {
	fmt.Println("== Section 7.1: random walk Metropolis on the banana, from (0, 0), n = 100000, seed (2026, 71)")
	for _, h := range []float64{0.1, 2, 30} {
		st := mcmc.BananaRun(h)
		fmt.Printf("h %5.1f  acc %.4f (se %.4f)  mean y %.3f (se %.3f)  n se^2 %.1f  longest stay %d  running mean y at 1000 %.4f at 10000 %.4f\n",
			h, st.Acc, st.AccSE, st.Mean, st.SE, st.NSE2, st.Stay, st.Running[0], st.Running[1])
	}

	fmt.Println("== Section 7.2: Metropolis kernel for N(0,1) with proposal N(x, 1) at x = 1: r(x)")
	fmt.Printf("r(1) %.4f\n", mcmc.GaussRWReject(1))

	fmt.Println("== Section 7.3: independence sampler, gamma target x e^-x, proposal Exp(beta), from x = 1, n = 100000, seed (2026, 73)")
	fmt.Printf("beta 1/2: M = 4/e = %.4f  eps = e/4 = %.4f\n", 4/math.E, math.E/4)
	for _, beta := range []float64{0.5, 2} {
		st := mcmc.IndepRun(beta)
		fmt.Printf("beta %.1f  acc %.4f (se %.4f)  mean %.3f (se %.4f)  longest stay %d\n", beta, st.Acc, st.AccSE, st.Mean, st.SE, st.Stay)
	}
	fmt.Printf("beta 2: probability of a proposal above 8 is e^-16 = %.3g; beta 1/2: 9 e^-8 = %.4f, so about %.0f visits above 8 in 100000 steps\n",
		math.Exp(-16), 9*math.Exp(-8), 1e5*9*math.Exp(-8))
	for _, x := range []float64{2, 5, 8} {
		rr := mcmc.IndepReject(x, 2, 60, 200000)
		fmt.Printf("beta 2: r(%g) = %.6f  mean holding time %.1f\n", x, rr, 1/(1-rr))
	}
	for _, x := range []float64{2, 8} {
		rr := mcmc.IndepReject(x, 0.5, 120, 200000)
		fmt.Printf("beta 1/2: r(%g) = %.4f\n", x, rr)
	}

	fmt.Println("== Section 7.5: Gibbs for the bivariate normal, from (0, 0), n = 1000000, seed (2026, 75)")
	for _, rho := range []float64{0.9, 0.99} {
		st := mcmc.GibbsRun(rho, false)
		fmt.Printf("rho %.2f  rho^2 %.4f  sigma^2 exact %.4f  mean %.4f se %.5f  n se^2 %.3f (se about %.3f)  acf1 %.4f (se %.5f) acf2 %.4f (se %.5f)\n",
			rho, rho*rho, (1+rho*rho)/(1-rho*rho), st.Mean, st.SE, st.NSE2, st.NSE2*math.Sqrt(2.0/99), st.ACF[1], st.ACFSE[1], st.ACF[2], st.ACFSE[2])
	}
	{
		st := mcmc.GibbsRun(0.9, true)
		fmt.Printf("random scan rho 0.9: mean %.4f se %.5f n se^2 %.3f (se about %.3f) per update, %.3f per two updates\n",
			st.Mean, st.SE, st.NSE2, st.NSE2*math.Sqrt(2.0/99), st.NSE2/2)
		ex := mcmc.RandomScanVar(big.NewRat(9, 10))
		exf, _ := ex.Float64()
		fmt.Printf("random scan rho 0.9 exact: %s = %.4f per update, %.4f per two updates; relative se of batch means sqrt(2/99) = %.4f\n",
			ex.RatString(), exf, exf/2, math.Sqrt(2.0/99))
		m, sd, se := mcmc.OverSeeds(75, func(b uint64) float64 { return mcmc.GibbsRunSeed(0.9, true, b).NSE2 })
		fmt.Printf("random scan rho 0.9, seeds (2026, 75..104): n se^2 mean %.3f sd %.3f se %.3f\n", m, sd, se)
	}

	fmt.Println("== Section 7.6: slice sampler for Exp(1), from x = 1, n = 1000000, seed (2026, 76)")
	for _, stepping := range []bool{false, true} {
		st := mcmc.SliceRun(stepping)
		fmt.Printf("stepping %v: mean %.4f se %.5f  n se^2 %.3f (se about %.3f; exact sampler: 3)  acf %.4f %.4f %.4f (se %.5f %.5f %.5f)\n",
			stepping, st.Mean, st.SE, st.NSE2, st.NSE2*math.Sqrt(2.0/99), st.ACF[1], st.ACF[2], st.ACF[3], st.ACFSE[1], st.ACFSE[2], st.ACFSE[3])
	}
	{
		acf1 := 0.0
		m, sd, se := mcmc.OverSeeds(76, func(b uint64) float64 {
			st := mcmc.SliceRunSeed(true, b)
			acf1 += st.ACF[1] / 30
			return st.NSE2
		})
		fmt.Printf("stepping out, seeds (2026, 76..105): n se^2 mean %.3f sd %.3f se %.3f, ratio to 3: %.3f\n", m, sd, se, m/3)
		a := acf1
		fmt.Printf("stepping out, seeds (2026, 76..105): mean acf1 %.4f, (1+r)/(1-r) %.3f\n", a, (1+a)/(1-a))
	}

	fmt.Println("== Section 7.7: Metropolis and Barker on {0, 1, 2}, pi = (1, 2, 3)/6, q = 1/2 off the diagonal")
	{
		pi := mcmc.RatRow(6, 1, 2, 3)
		h := big.NewRat(1, 2)
		z := new(big.Rat)
		q := [][]*big.Rat{{z, h, h}, {h, z, h}, {h, h, z}}
		pf := []float64{1.0 / 6, 2.0 / 6, 3.0 / 6}
		for _, c := range []struct {
			name string
			rule mcmc.Rule
		}{{"Metropolis", mcmc.MetropolisRule}, {"Barker", mcmc.BarkerRule}} {
			P := mcmc.FiniteMH(pi, q, c.rule)
			fmt.Printf("%s P = %v\n", c.name, P)
			F := mcmc.ToFloat(P)
			fmt.Printf("  sigma^2(f = x) %.4f  sigma^2(f = 1{2}) %.4f\n",
				mcmc.AsymVar(F, pf, []float64{0, 1, 2}), mcmc.AsymVar(F, pf, []float64{0, 0, 1}))
		}
		fmt.Printf("Var_pi(x) %.4f\n", (0*1+1*2+4*3)/6.0-math.Pow((0*1+1*2+2*3)/6.0, 2))
	}

	fmt.Println("== Section 7.8: acceptance of RWM on N(0, I_d) with step l/sqrt(d)")
	lh := mcmc.ArgmaxSpeed(0.5, 5)
	fmt.Printf("lhat %.4f  a(lhat) %.4f  h(lhat) %.4f\n", lh, mcmc.AccLimit(lh), mcmc.Speed(lh))
	for _, l := range []float64{1, 2.38, 4} {
		fmt.Printf("l %.2f  limit %.4f", l, mcmc.AccLimit(l))
		for _, d := range []int{1, 10, 100, 1000} {
			fmt.Printf("  d %d: %.4f", d, mcmc.AccD(l, d))
		}
		fmt.Printf("  bound l/sqrt(2 pi) sqrt(2/d) at d=1000 %.4f\n", l/math.Sqrt(2*math.Pi)*math.Sqrt(2.0/1000))
	}
	st := mcmc.HighDimRun()
	fmt.Printf("chain d = 1000, l = 2.38, n = 20000, seed (2026, 78): acceptance %.4f se %.4f\n", st.Mean, st.SE)
}
