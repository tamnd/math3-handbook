// Command numbers prints every number of C13, Chapter 6, from exact formulas and from fixed seeds.
package main

import (
	"fmt"
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C13/chains"
)

func rng(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

func meanSE(x []float64) (float64, float64) {
	m, q := 0.0, 0.0
	for _, v := range x {
		m += v
	}
	m /= float64(len(x))
	for _, v := range x {
		q += (v - m) * (v - m)
	}
	return m, math.Sqrt(q / float64(len(x)-1) / float64(len(x)))
}

func main() {
	a := chains.AR1{Rho: 0.9}
	piC := 2*chains.NormCDF(1) - 1

	fmt.Println("== Section 6.1: one path of AR(1), rho = 0.9, from x = 3, seed (2026, 61)")
	r := rng(2026, 61)
	x, s2, sC := 3.0, 0.0, 0.0
	for n := 1; n <= 1000000; n++ {
		s2 += x * x
		if math.Abs(x) <= 1 {
			sC++
		}
		x = a.Step(x, r)
		if n == 100 || n == 1000 || n == 10000 || n == 100000 || n == 1000000 {
			fmt.Printf("n %7d  mean of x^2 %.4f  fraction in [-1,1] %.4f\n", n, s2/float64(n), sC/float64(n))
		}
	}
	fmt.Printf("pi([-1,1]) = 2Phi(1) - 1 = %.6f\n", piC)

	fmt.Println("== Section 6.2: the law at the time n from x = 3")
	for _, n := range []int{1, 5, 10, 30} {
		fmt.Printf("n %2d  mean %.4f  variance %.4f\n", n, 3*math.Pow(0.9, float64(n)), 1-math.Pow(0.9, float64(2*n)))
	}

	fmt.Println("== Section 6.3: the minorization on [-c, c]")
	for _, c := range []float64{0.5, 1, 2} {
		fmt.Printf("c %.1f  rho c/s %.4f  eps %.4g  g(0) %.5f\n", c, 0.9*c/a.S(), a.MinorEps(c), a.MinorDensity(c, 0))
	}
	fmt.Printf("s = sqrt(0.19) = %.5f; peak of P(x, .) %.4f\n", a.S(), a.Density(0, 0))

	fmt.Println("== Section 6.5: regeneration times of one path, C = [-1, 1], from x = 3, seed (2026, 65)")
	path, regen := a.SplitPath(3, 1, 100000, rng(2026, 65))
	fmt.Printf("steps %d  regenerations %d  steps per regeneration %.2f\n", len(path), len(regen), float64(len(path))/float64(len(regen)))
	k := 0
	for _, t := range regen {
		if t < 300 {
			k++
		}
	}
	fmt.Printf("regeneration times below 300: %d: %v\n", k, regen[:k])

	fmt.Println("== Section 6.6: 10^5 cycles, seed (2026, 66)")
	eps := a.MinorEps(1)
	ls, zs := a.Cycles(3, 1, func(x float64) float64 { return x * x }, 100000, rng(2026, 66))
	fl := make([]float64, len(ls))
	maxL := 0
	for i, l := range ls {
		fl[i] = float64(l)
		maxL = max(maxL, l)
	}
	m, se := meanSE(fl)
	fmt.Printf("eps %.5f  pi(C) %.5f  1/(eps pi(C)) %.3f\n", eps, piC, 1/(eps*piC))
	fmt.Printf("mean cycle length %.3f se %.3f  longest %d\n", m, se, maxL)
	th, tse := chains.RatioEstimate(ls, zs)
	fmt.Printf("cycle estimate of pi(x^2) = 1: %.4f se %.4f\n", th, tse)
	lsC, zsC := a.Cycles(3, 1, func(x float64) float64 {
		if math.Abs(x) <= 1 {
			return 1
		}
		return 0
	}, 100000, rng(2026, 67))
	th, tse = chains.RatioEstimate(lsC, zsC)
	fmt.Printf("cycle estimate of pi(C) = %.5f: %.4f se %.4f\n", piC, th, tse)

	fmt.Println("== Section 6.7: the drift V(x) = |x| off C = [-1, 1]")
	b := a.Gap(1)
	K := a.PV(1)
	fmt.Printf("PV(1) = E|0.9 + s Z| = %.5f  gap b = %.5f\n", K, b)
	fmt.Printf("bound off C: E_3 tau <= 3/b = %.3f; on C: E_x tau+ <= 1 + PV(1)/b = %.3f\n", 3/b, 1+K/b)
	r = rng(2026, 68)
	xs := make([]float64, 100000)
	for i := range xs {
		xs[i] = float64(a.HitTime(3, 1, r))
	}
	m, se = meanSE(xs)
	fmt.Printf("simulated E_3 tau = %.3f se %.3f (10^5 runs)\n", m, se)
	for _, x0 := range []float64{0, 1} {
		for i := range xs {
			xs[i] = float64(a.ReturnTime(x0, 1, r))
		}
		m, se = meanSE(xs)
		fmt.Printf("simulated E_%g tau+ = %.3f se %.3f\n", x0, m, se)
	}
	for _, x0 := range []float64{1.0, 1.5, 2, 3, 5} {
		fmt.Printf("x %.1f  PV - V %.5f\n", x0, a.PV(x0)-x0)
	}
	fmt.Printf("V = 1 + x^2: PV - V at x = 2: -(1 - rho^2)(x^2 - 1) = %.4f; gap off [-2, 2] 3(1-rho^2) = %.2f; bound on [-2,2] 1 + (2 + 3rho^2)/(3(1-rho^2)) = %.3f\n",
		-0.19*3, 3*0.19, 1+(2+3*0.81)/(3*0.19))

	fmt.Println("== Section 6.8: the Doeblin chain on [0, 1]")
	fmt.Printf("eps = 11/12 = %.5f  1 - eps = %.5f  lambda2 = 10 log(3/2) - 4 = %.5f\n", chains.LinEps, 1-chains.LinEps, chains.LinLambda2())
	for n := 1; n <= 5; n++ {
		fmt.Printf("n %d  d_TV(P^n(0,.), pi) %.3e  d_TV(P^n(1,.), pi) %.3e  bound (1/12)^n %.3e\n", n, chains.LinTV(0, n), chains.LinTV(1, n), math.Pow(1-chains.LinEps, float64(n)))
	}
	p, q, meet := chains.Couple(0, 1, 8, rng(2026, 69))
	fmt.Printf("coupled pair, seed (2026, 69): meeting time %d\n  %v\n  %v\n", meet, p, q)
	r = rng(2026, 70)
	g := 0
	for range 100000 {
		if chains.CoupleTime(0, 1, r) > 1 {
			g++
		}
	}
	fmt.Printf("P(T > 1) by 10^5 pairs: %.5f, exact 1/12 = %.5f\n", float64(g)/100000, 1.0/12)

	fmt.Println("== Exercise: cycle variance for f(x) = x, 10^5 cycles from 0, seed (2026, 71)")
	ls, zs = a.Cycles(0, 1, func(x float64) float64 { return x }, 100000, rng(2026, 71))
	q2, sl, sz := 0.0, 0.0, 0.0
	for i := range ls {
		q2 += zs[i] * zs[i]
		sl += float64(ls[i])
		sz += zs[i]
	}
	th, tse = chains.RatioEstimate(ls, zs)
	fmt.Printf("estimate of pi(x) = 0: %.4f se %.4f; mean cycle sum %.4f; E Z^2 / E L = %.3f (exact 19)\n", th, tse, sz/float64(len(ls)), q2/sl)

	fmt.Println("== Exercise: the cycle formula for f = 1{x >= 1}, 10^4 cycles from 0, seed (2026, 72)")
	ls, zs = a.Cycles(0, 1, func(x float64) float64 {
		if x >= 1 {
			return 1
		}
		return 0
	}, 10000, rng(2026, 72))
	fl = make([]float64, len(ls))
	for i, l := range ls {
		fl[i] = float64(l)
	}
	m, se = meanSE(fl)
	th, tse = chains.RatioEstimate(ls, zs)
	fmt.Printf("estimate of 1 - Phi(1) = %.6f: %.4f se %.4f; mean cycle length %.2f se %.2f (exact %.2f)\n", 1-chains.NormCDF(1), th, tse, m, se, 1/(eps*piC))
}
