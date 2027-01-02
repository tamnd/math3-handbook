// Command numbers prints every number of C13, Chapter 3, from exact formulas and from fixed seeds.
package main

import (
	"fmt"
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C13/varred"
)

func rng(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

// rep runs the replicates, prints the standard errors on a line of their own,
// and returns the mean and the variance; the line after it names the run.
func rep(est func(*rand.Rand) float64, R int, r *rand.Rand) (float64, float64) {
	m, v, sm, sv := varred.ReplicateSE(est, R, r)
	fmt.Printf("    [R %d: mean %.6g se %.2g; var %.6g se %.2g]\n", R, m, sm, v, sv)
	return m, v
}

func exp1(x []float64) float64 { return math.Exp(x[0]) }
func id1(x []float64) float64  { return x[0] }

func main() {
	e := math.E
	fmt.Println("== Section 3.1: the integral of e^x on [0, 1]")
	theta := e - 1
	sigma2 := (e*e-1)/2 - theta*theta
	covAnti := e - theta*theta
	pair := (sigma2 + covAnti) / 2
	covX := 1 - theta/2
	beta := covX * 12
	rho2 := 12 * covX * covX / sigma2
	ctrl := sigma2 - 12*covX*covX
	s4 := 0.0
	for k := range 4 {
		s4 += varred.ExpStrata(float64(k)/4, float64(k+1)/4)
	}
	strata4 := s4 / 16
	fmt.Printf("theta %.6f sigma2 %.6f covAnti %.6f rhoAnti %.4f pair %.6f\n", theta, sigma2, covAnti, covAnti/sigma2, pair)
	fmt.Printf("covX %.6f beta* %.6f rho2 %.5f control %.6f\n", covX, beta, rho2, ctrl)
	fmt.Printf("four strata %.6f four crude %.6f\n", strata4, sigma2/4)
	fmt.Printf("at 4 values: crude %.6f anti(2 pairs) %.6f control(4) %.6f strata %.6f\n", sigma2/4, pair/2, ctrl/4, strata4)
	fmt.Printf("ratios to crude at 4 values: anti %.1f control %.1f strata %.1f\n", sigma2/4/(pair/2), sigma2/4/(ctrl/4), sigma2/4/strata4)
	// a check by simulation, 10^6 replicates each
	R := 1000000
	m, v := rep(func(r *rand.Rand) float64 { return varred.Crude(exp1, 1, 4, r) }, R, rng(3, 1))
	fmt.Printf("sim crude4 mean %.5f var %.5f\n", m, v)
	m, v = rep(func(r *rand.Rand) float64 { return varred.Antithetic(exp1, 1, 2, r) }, R, rng(3, 2))
	fmt.Printf("sim anti2 mean %.5f var %.6f\n", m, v)
	m, v = rep(func(r *rand.Rand) float64 { return varred.ControlFixed(exp1, id1, 0.5, beta, 1, 4, r) }, R, rng(3, 3))
	fmt.Printf("sim control4 mean %.5f var %.6f\n", m, v)
	edges := []float64{0, 0.25, 0.5, 0.75, 1}
	m, v = rep(func(r *rand.Rand) float64 { return varred.Stratified(math.Exp, edges, []int{1, 1, 1, 1}, r) }, R, rng(3, 4))
	fmt.Printf("sim strata4 mean %.5f var %.6f\n", m, v)
	m, v = rep(func(r *rand.Rand) float64 { t, _ := varred.ControlLS(exp1, id1, 0.5, 1, 4, r); return t }, R, rng(3, 5))
	fmt.Printf("sim controlLS n=4 mean %.5f var %.6f bias %.5f\n", m, v, m-theta)

	fmt.Println("== Section 3.2: the product integrand in d = 5")
	v1 := (3 - e) / (2 * (e - 1))
	ca := e / ((e - 1) * (e - 1))
	for _, d := range []int{1, 2, 5, 10} {
		s2 := math.Pow(1+v1, float64(d)) - 1
		cv := math.Pow(ca, float64(d)) - 1
		fmt.Printf("d %d sigma2 %.4f cov(f(U),f(1-U)) %.4f pairVar %.4f half sigma2 %.4f ratio per value %.2f\n", d, s2, cv, (s2+cv)/2, s2/2, s2/(s2+cv))
	}
	fmt.Printf("v1 %.6f e/(e-1)^2 %.6f\n", v1, ca)
	// correlation of the pair in d = 2 for the figure
	s22 := math.Pow(1+v1, 2) - 1
	fmt.Printf("d=2 rho pair %.4f\n", (math.Pow(ca, 2)-1)/s22)

	fmt.Println("== Section 3.3: control for the call")
	c := varred.Call{S0: 100, K: 100, Rate: 0.05, Vol: 0.2, T: 1}
	M := 400000
	Ef := varred.NormalMean(c.Payoff, M)
	Ef2 := varred.NormalMean(func(z float64) float64 { p := c.Payoff(z); return p * p }, M)
	Eh := varred.NormalMean(c.Under, M)
	Eh2 := varred.NormalMean(func(z float64) float64 { p := c.Under(z); return p * p }, M)
	Efh := varred.NormalMean(func(z float64) float64 { return c.Payoff(z) * c.Under(z) }, M)
	Eff := varred.NormalMean(func(z float64) float64 { return c.Payoff(z) * c.Payoff(-z) }, M)
	vf, vh, cfh := Ef2-Ef*Ef, Eh2-Eh*Eh, Efh-Ef*Eh
	r2 := cfh * cfh / (vf * vh)
	fmt.Printf("BS %.4f quad mean %.4f Eh %.4f varf %.3f varh %.3f cov %.3f beta* %.4f rho2 %.4f resid %.3f\n",
		c.BlackScholes(), Ef, Eh, vf, vh, cfh, cfh/vh, r2, vf*(1-r2))
	covAntiCall := Eff - Ef*Ef
	fmt.Printf("call antithetic cov %.3f rho %.4f pair var %.3f per value (x2) %.3f\n", covAntiCall, covAntiCall/vf, (vf+covAntiCall)/2, vf+covAntiCall)
	callF := func(x []float64) float64 { return c.Payoff(varred.NormalInv(x[0])) }
	callH := func(x []float64) float64 { return c.Under(varred.NormalInv(x[0])) }
	R2 := 20000
	for _, n := range []int{10, 100, 1000} {
		mm, vv := rep(func(r *rand.Rand) float64 { t, _ := varred.ControlLS(callF, callH, c.S0, 1, n, r); return t }, R2, rng(5, uint64(n)))
		fmt.Printf("callLS n %d mean %.4f se %.4f nVar %.3f\n", n, mm, math.Sqrt(vv/float64(R2)), float64(n)*vv)
	}
	_, beta1 := varred.ControlLS(callF, callH, c.S0, 1, 1000, rng(5, 7))
	fmt.Printf("one betaHat at n=1000 seed (5,7): %.4f\n", beta1)

	fmt.Println("== Section 3.4: strata")
	// step function f = 1{x > 3/4}, strata [0,1/2), [1/2,1]
	fmt.Printf("step: crude %.4f proportional %.4f neyman %.4f\n", 3.0/16, 1.0/8, 1.0/16)
	// e^x with four strata: Neyman versus proportional with n = 100
	p := []float64{0.25, 0.25, 0.25, 0.25}
	sig := make([]float64, 4)
	sp, sn := 0.0, 0.0
	for k := range 4 {
		sig[k] = math.Sqrt(varred.ExpStrata(float64(k)/4, float64(k+1)/4))
		sp += p[k] * sig[k] * sig[k]
		sn += p[k] * sig[k]
	}
	fmt.Printf("e^x 4 strata sigma_k %.4f %.4f %.4f %.4f; n Var proportional %.6f neyman %.6f ratio %.3f\n", sig[0], sig[1], sig[2], sig[3], sp, sn*sn, sp/(sn*sn))
	fmt.Println("neyman alloc n=100:", varred.Neyman(p, sig, 100))
	// step example with n = 100: one point on the left, 99 on the right
	m, v = rep(func(r *rand.Rand) float64 {
		return varred.Stratified(func(x float64) float64 {
			if x > 0.75 {
				return 1
			}
			return 0
		}, []float64{0, 0.5, 1}, []int{1, 99}, r)
	}, 100000, rng(7, 1))
	fmt.Printf("step neyman n=100 sim mean %.4f var %.6f exact %.6f\n", m, v, 1.0/(16*99))

	fmt.Println("== Section 3.5: the cube")
	sum2 := func(x []float64) float64 { return x[0] + x[1] }
	for _, k := range []int{2, 4, 8, 16} {
		n := float64(k * k)
		exact := 1 / (math.Sqrt(6) * n)
		bound := math.Sqrt2 * math.Sqrt2 * math.Pow(n, -1) / 2
		b12 := math.Sqrt2 * math.Sqrt2 * math.Pow(n, -1) / math.Sqrt(12)
		_, vv := rep(func(r *rand.Rand) float64 { return varred.Cube(sum2, 2, k, r) }, 100000, rng(9, uint64(k)))
		fmt.Printf("k %d n %.0f exact RMSE %.3e sim %.3e bound/sqrt12 %.3e bound/2 %.3e crude %.3e\n", k, n, exact, math.Sqrt(vv), b12, bound, math.Sqrt(1.0/6/n))
	}

	fmt.Println("== Section 3.6: Latin hypercube for the product, d = 5")
	d := 5
	s2 := math.Pow(1+v1, float64(d)) - 1
	fmt.Printf("sigma2 %.4f additive %.4f rest %.4f share %.3f\n", s2, float64(d)*v1, s2-float64(d)*v1, float64(d)*v1/s2)
	for _, n := range []int{16, 64, 256, 1024} {
		mm, vv := rep(func(r *rand.Rand) float64 { return varred.Latin(varred.ExpProduct, d, n, r) }, 20000, rng(11, uint64(n)))
		fmt.Printf("LHS n %d mean %.5f nVar %.4f owen bound n*s2/(n-1) %.4f\n", n, mm, float64(n)*vv, float64(n)*s2/float64(n-1))
	}
	// f = x1 x2 for the exercise
	for _, n := range []int{2, 4, 10} {
		_, vv := rep(func(r *rand.Rand) float64 {
			return varred.Latin(func(x []float64) float64 { return x[0] * x[1] }, 2, n, r)
		}, 1000000, rng(12, uint64(n)))
		nn := float64(n)
		// exact formula derived in the solution
		exact := lhsx1x2(nn)
		fmt.Printf("x1x2 n %d sim var %.6e exact %.6e crude %.6e\n", n, vv, exact, (1.0/9-1.0/16)/nn)
	}
	// the weaker bound of the three-star exercise
	for _, dd := range []int{2, 3, 5, 10} {
		for _, n := range []int{10, 100, 1000} {
			nn := float64(n)
			E := (math.Pow(1+1/nn, float64(dd))+math.Pow(1-1/nn, float64(dd)))/2 - 1
			cnd := nn * math.Pow(nn/(nn-1), float64(dd-1)) * E
			fmt.Printf("weak bound d %d n %d c %.4f  owen %.4f\n", dd, n, cnd, 1/(nn-1)*nn-1)
		}
	}

	fmt.Println("== Section 3.7: conditioning and CRN")
	for _, t := range []float64{5, 10} {
		pp := (1 + t) * math.Exp(-t)
		vc := 2*math.Exp(-t) - math.Exp(-2*t) - pp*pp
		fmt.Printf("t %.0f p %.6f crude var %.6f cond var %.6f ratio %.2f\n", t, pp, pp*(1-pp), vc, pp*(1-pp)/vc)
		mm, vv := rep(func(r *rand.Rand) float64 { return varred.TailConditional(t, r) }, 1000000, rng(13, uint64(t)))
		fmt.Printf("  sim cond mean %.6f var %.6f\n", mm, vv)
	}
	c2 := c
	c2.K = 105
	Eg := varred.NormalMean(c2.Payoff, M)
	Eg2 := varred.NormalMean(func(z float64) float64 { p := c2.Payoff(z); return p * p }, M)
	Efg := varred.NormalMean(func(z float64) float64 { return c.Payoff(z) * c2.Payoff(z) }, M)
	vg := Eg2 - Eg*Eg
	cfg := Efg - Ef*Eg
	fmt.Printf("CRN K=100,105: diff %.4f BS diff %.4f varf %.3f varg %.3f cov %.3f indep %.3f crn %.4f ratio %.1f\n",
		Ef-Eg, c.BlackScholes()-c2.BlackScholes(), vf, vg, cfg, vf+vg, vf+vg-2*cfg, (vf+vg)/(vf+vg-2*cfg))

	fmt.Println("== Section 3.8: the table, n = 1024 values of f, R replicates")
	R3 := 4000
	n := 1024
	prodH := varred.SumCoords
	type row struct {
		name string
		est  func(r *rand.Rand) float64
	}
	rows := []row{
		{"crude", func(r *rand.Rand) float64 { return varred.Crude(varred.ExpProduct, 5, n, r) }},
		{"antithetic", func(r *rand.Rand) float64 { return varred.Antithetic(varred.ExpProduct, 5, n/2, r) }},
		{"control", func(r *rand.Rand) float64 { t, _ := varred.ControlLS(varred.ExpProduct, prodH, 2.5, 5, n, r); return t }},
		{"cube k=4", func(r *rand.Rand) float64 { return varred.Cube(varred.ExpProduct, 5, 4, r) }},
		{"latin", func(r *rand.Rand) float64 { return varred.Latin(varred.ExpProduct, 5, n, r) }},
	}
	for i, rw := range rows {
		mm, vv := rep(rw.est, R3, rng(17, uint64(i)))
		fmt.Printf("prod d=5 %-11s mean %.5f nVar %.4f (+- %.4f) gain %.1f\n", rw.name, mm, float64(n)*vv, float64(n)*vv*math.Sqrt(2.0/float64(R3-1)), s2/(float64(n)*vv))
	}
	fmt.Printf("prod exact: crude %.4f anti %.4f control* %.4f\n", s2, s2+math.Pow(ca, 5)-1, s2-12*5*v1*v1)
	edges1024 := make([]float64, n+1)
	for i := range edges1024 {
		edges1024[i] = float64(i) / float64(n)
	}
	ones := make([]int, n)
	for i := range ones {
		ones[i] = 1
	}
	callG := func(u float64) float64 { return c.Payoff(varred.NormalInv(u)) }
	crows := []row{
		{"crude", func(r *rand.Rand) float64 { return varred.Crude(callF, 1, n, r) }},
		{"antithetic", func(r *rand.Rand) float64 { return varred.Antithetic(callF, 1, n/2, r) }},
		{"control", func(r *rand.Rand) float64 { t, _ := varred.ControlLS(callF, callH, c.S0, 1, n, r); return t }},
		{"strata", func(r *rand.Rand) float64 { return varred.Stratified(callG, edges1024, ones, r) }},
	}
	for i, rw := range crows {
		mm, vv := rep(rw.est, R3, rng(19, uint64(i)))
		fmt.Printf("call %-11s mean %.4f nVar %.3f (+- %.3f) gain %.1f\n", rw.name, mm, float64(n)*vv, float64(n)*vv*math.Sqrt(2.0/float64(R3-1)), vf/(float64(n)*vv))
	}
	fmt.Printf("call exact: crude %.3f anti %.3f control* %.3f\n", vf, vf+covAntiCall, vf*(1-r2))

	fmt.Println("== Section 3.8: regression estimator bias, f = e^x, h = x, n small")
	for _, nn := range []int{2, 4, 8, 16, 32} {
		mm, vv := rep(func(r *rand.Rand) float64 { return varred.Regression(exp1, id1, 0.5, 1.0/24, 1, nn, r) }, 4000000, rng(23, uint64(nn)))
		fmt.Printf("n %d bias %.2e se %.1e n*bias %.4f\n", nn, mm-theta, math.Sqrt(vv/4e6), float64(nn)*(mm-theta))
	}

	fmt.Println("== Figure compare: work-normalized variance against d, n = 1024")
	for d := 1; d <= 10; d++ {
		s2d := math.Pow(1+v1, float64(d)) - 1
		ant := s2d + math.Pow(ca, float64(d)) - 1
		ctl := s2d - 12*float64(d)*v1*v1
		_, vv := rep(func(r *rand.Rand) float64 { return varred.Latin(varred.ExpProduct, d, n, r) }, 2000, rng(29, uint64(d)))
		fmt.Printf("d %d crude %.4f anti %.4f control %.4f latin %.4f\n", d, s2d, ant, ctl, float64(n)*vv)
	}
}

// lhsx1x2 is the exact variance of the Latin hypercube estimator of the integral of x1 x2 with n points.
func lhsx1x2(n float64) float64 {
	// Var = (1/n) Var(f) + ((n-1)/n) Cov(f(X1), f(X2)), with Cov = c1^2 - 1/16, where c1 = E[X_{1j} X_{2j}]
	// for two distinct points in one coordinate: c1 = (n/(n-1)) (1/4 - (1/n) sum_k m_k^2 / n ... )
	// c1 = (1/(n(n-1))) sum_{k != l} m_k m_l with m_k = (k - 1/2)/n, the centres of the cells.
	sum, sum2 := 0.0, 0.0
	for k := 1; k <= int(n); k++ {
		m := (float64(k) - 0.5) / n
		sum += m
		sum2 += m * m
	}
	c1 := (sum*sum - sum2) / (n * (n - 1))
	cov := c1*c1 - 1.0/16
	return (1.0/9-1.0/16)/n + (n-1)/n*cov
}
