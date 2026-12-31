// Command numbers prints every number of C13, Chapter 1, from fixed seeds. It runs for a few minutes.
package main

import (
	"fmt"
	"math"
	"math/rand/v2"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C13/mcint"
)

const z95 = 1.959963984540054

func rng(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

func quarter(x []float64) float64 {
	if x[0]*x[0]+x[1]*x[1] <= 1 {
		return 1
	}
	return 0
}

func t3(r *rand.Rand) float64 {
	z := r.NormFloat64()
	c := 0.0
	for range 3 {
		g := r.NormFloat64()
		c += g * g
	}
	return z / math.Sqrt(c/3)
}

func main() {
	// 1.1 and 1.3: the quarter disc.
	p := math.Pi / 4
	fmt.Printf("quarter disc: p=%.6f var=%.6f sd=%.6f\n", p, p*(1-p), math.Sqrt(p*(1-p)))
	for _, n := range []int{100, 10000, 1000000} {
		w := mcint.Crude(quarter, 2, n, rng(2026, 1))
		lo, hi := w.Interval(z95)
		fmt.Printf("  n=%d mean=%.6f 4mean=%.6f s=%.6f se=%.6f I=[%.6f, %.6f] 4I=[%.5f, %.5f] err=%.2e\n",
			n, w.Mean(), 4*w.Mean(), math.Sqrt(w.Var()), w.StdErr(), lo, hi, 4*lo, 4*hi, math.Abs(w.Mean()-p))
	}

	// 1.1: the error table on ExpProduct.
	ve := (math.E*math.E - 1) / (2 * (math.E - 1) * (math.E - 1))
	fmt.Printf("e^x: var=%.6f  E[(e^U/(e-1))^2]=%.6f\n", (math.E*math.E-1)/2-(math.E-1)*(math.E-1), ve)
	for _, d := range []int{1, 2, 5, 10} {
		sd := math.Sqrt(math.Pow(ve, float64(d)) - 1)
		fmt.Printf("d=%d sigma=%.4f\n", d, sd)
		for i, n := range []int{100, 10000, 1000000} {
			w := mcint.Crude(mcint.ExpProduct, d, n, rng(11, uint64(10*d+i)))
			k := mcint.IntRoot(n, d)
			fmt.Printf("  n=%d MC err=%.1e (sigma/sqrt n=%.1e)  midpoint k=%d nodes=%d err=%.1e\n", n,
				math.Abs(w.Mean()-1), sd/math.Sqrt(float64(n)), k, int(math.Pow(float64(k), float64(d))),
				math.Abs(mcint.MidpointExpError(d, k)))
		}
	}

	// 1.2: x^(-3/4) on (0, 1], integral 4, infinite variance. Median absolute error over 200 runs.
	for _, n := range []int{100, 1000, 10000, 100000} {
		errs := make([]float64, 200)
		for r := range errs {
			w := mcint.Crude(func(x []float64) float64 { return math.Pow(1-x[0], -0.75) }, 1, n, rng(34, uint64(r)))
			errs[r] = math.Abs(w.Mean() - 4)
		}
		sort.Float64s(errs)
		fmt.Printf("x^-3/4 n=%d median|err|=%.4f  n^(1/4)*median=%.3f\n", n, (errs[99]+errs[100])/2,
			math.Pow(float64(n), 0.25)*(errs[99]+errs[100])/2)
	}
	for _, n := range []int{100, 10000, 1000000} {
		w := mcint.Crude(func(x []float64) float64 { return math.Pow(1-x[0], -0.75) }, 1, n, rng(35, 0))
		fmt.Printf("x^-3/4 one run n=%d mean=%.4f s=%.3f\n", n, w.Mean(), math.Sqrt(w.Var()))
	}

	// 1.2: coverage of the 95% interval for x^(-3/4), 10000 runs each.
	fmt.Print("coverage x^-3/4:")
	for _, n := range []int{10, 100, 1000, 10000} {
		hits, below := 0, 0
		for r := range 10000 {
			w := mcint.Crude(func(x []float64) float64 { return math.Pow(1-x[0], -0.75) }, 1, n, rng(36, uint64(r)))
			lo, hi := w.Interval(z95)
			if lo <= 4 && 4 <= hi {
				hits++
			}
			if hi < 4 {
				below++
			}
		}
		fmt.Printf(" n=%d %.4f (below %.4f)", n, float64(hits)/10000, float64(below)/10000)
	}
	fmt.Println()

	// 1.3: e^x interval from a sample of 100 (exercise), and Berry-Esseen for e^U.
	w := mcint.Crude(func(x []float64) float64 { return math.Exp(x[0]) }, 1, 100, rng(5, 5))
	lo, hi := w.Interval(z95)
	fmt.Printf("e^x n=100 mean=%.4f s=%.4f I=[%.4f, %.4f]\n", w.Mean(), math.Sqrt(w.Var()), lo, hi)
	th := math.E - 1
	sig2 := (math.E*math.E-1)/2 - th*th
	rho := 0.0
	const M = 2000000
	for i := range M {
		u := (float64(i) + 0.5) / M
		rho += math.Pow(math.Abs(math.Exp(u)-th), 3)
	}
	rho /= M
	be := 6 * rho / math.Pow(sig2, 1.5)
	fmt.Printf("e^U: sigma^2=%.6f rho=%.6f 6rho/sigma^3=%.4f  n=10^4: %.4f  n for 0.01: %.0f\n", sig2, rho, be,
		be/100, math.Ceil(be*be/1e-4))
	pq := p * (1 - p)
	rq := p*math.Pow(1-p, 3) + (1-p)*math.Pow(p, 3)
	fmt.Printf("quarter disc: rho=%.6f 6rho/sigma^3=%.4f n=10^4: %.4f\n", rq, 6*rq/math.Pow(pq, 1.5),
		6*rq/math.Pow(pq, 1.5)/100)

	// 1.3: coverage of the 95% interval, light e^U and heavy U^(-0.45), 10000 runs each.
	for _, c := range []struct {
		name string
		f    func([]float64) float64
		mean float64
	}{{"e^U", func(x []float64) float64 { return math.Exp(x[0]) }, math.E - 1},
		{"U^-0.45", func(x []float64) float64 { return math.Pow(1-x[0], -0.45) }, 1 / 0.55}} {
		fmt.Printf("coverage %s:", c.name)
		for _, n := range []int{10, 100, 1000, 10000} {
			hits := 0
			for r := range 10000 {
				w := mcint.Crude(c.f, 1, n, rng(77, uint64(r)))
				lo, hi := w.Interval(z95)
				if lo <= c.mean && c.mean <= hi {
					hits++
				}
			}
			fmt.Printf(" n=%d %.4f", n, float64(hits)/10000)
		}
		fmt.Println()
	}

	// Exercise (Compute): Student t3, 100000 runs.
	fmt.Print("coverage t3:")
	for _, n := range []int{10, 100, 1000} {
		hits := 0
		R := 100000
		if n == 1000 {
			R = 20000
		}
		for r := range R {
			g := rng(91, uint64(r))
			var w mcint.Welford
			for range n {
				w.Add(t3(g))
			}
			lo, hi := w.Interval(z95)
			if lo <= 0 && 0 <= hi {
				hits++
			}
		}
		fmt.Printf(" n=%d %.4f (R=%d)", n, float64(hits)/float64(R), R)
	}
	fmt.Println()

	// 1.4: sample sizes.
	fmt.Printf("Chebyshev eps=0.01 delta=0.05 sigma=1: n=%.0f; CLT: n=%.0f\n", 1/(0.05*1e-4), math.Ceil(z95*z95/1e-4))
	fmt.Printf("Hoeffding indicator eps=0.01 delta=0.05: n=%.0f; CLT worst p: n=%.0f\n",
		math.Ceil(math.Log(2/0.05)/(2*1e-4)), math.Ceil(z95*z95/(4*1e-4)))
	fmt.Printf("8 log(1/delta) for delta=0.01: %.2f, 0.001: %.2f\n", 8*math.Log(100), 8*math.Log(1000))

	// 1.4: median of means for t3, n = 1000 = 40 groups of 25, radius 2 sigma / sqrt(m).
	{
		k, m := 40, 25
		rad := 2 * math.Sqrt(3) / math.Sqrt(float64(m))
		R := 100000
		bm, bmm := 0, 0
		em, emm := make([]float64, R), make([]float64, R)
		xs := make([]float64, k*m)
		for r := range R {
			g := rng(55, uint64(r))
			s := 0.0
			for i := range xs {
				xs[i] = t3(g)
				s += xs[i]
			}
			mean := s / float64(len(xs))
			mom := mcint.MedianOfMeans(xs, k)
			em[r], emm[r] = math.Abs(mean), math.Abs(mom)
			if math.Abs(mean) > rad {
				bm++
			}
			if math.Abs(mom) > rad {
				bmm++
			}
		}
		sort.Float64s(em)
		sort.Float64s(emm)
		fmt.Printf("MoM t3 n=1000 k=40 m=25 radius=%.4f bound e^-5=%.4f: P(mean)=%.5f P(MoM)=%.5f\n", rad,
			math.Exp(-5), float64(bm)/float64(R), float64(bmm)/float64(R))
		for _, q := range []float64{0.9, 0.99, 0.999} {
			i := int(q*float64(R)) - 1
			fmt.Printf("  quantile %.3f of |err|: mean %.4f MoM %.4f\n", q, em[i], emm[i])
		}
		fmt.Printf("  Chebyshev radius for mean at delta=0.001: %.4f\n", math.Sqrt(3/(1000*0.001)))
	}

	// 1.5: rare event and work-normalized variance.
	pz := mcint.NormalTail(5)
	fmt.Printf("P(Z>5)=%.8e  n for rel 0.1=%.4e\n", pz, (1-pz)/(pz*0.01))
	for _, a := range []float64{1, 2, 3, 4, 5, 6} {
		q := mcint.NormalTail(a)
		fmt.Printf("  a=%.0f p=%.4e rel err n=10^6: %.4f\n", a, q, math.Sqrt((1-q)/(1e6*q)))
	}
	mv := 2.0/3 - p*p
	fmt.Printf("hit-or-miss var=%.6f mean-value var=%.6f ratio=%.3f work (2 vs 1 uniforms): %.6f %.6f\n",
		pq, mv, pq/mv, 2*pq, mv)

	// 1.6: c_d and the tent bound.
	for _, d := range []int{1, 2, 10} {
		fmt.Printf("c_%d=%.6f\n", d, mcint.Cd(d))
		for _, n := range []int{100, 10000, 1000000} {
			fmt.Printf("  n=%d k=%d tent bound=%.3e c_d n^-1/d=%.3e  1/(2 sqrt n)=%.1e\n", n, mcint.TentGrid(d, n),
				mcint.TentBound(d, n), mcint.Cd(d)*math.Pow(float64(n), -1/float64(d)), 0.5/math.Sqrt(float64(n)))
		}
	}

	// 1.7: the sequential rule on the quarter disc, 100000 runs.
	for _, eps := range []float64{0.05, 0.01} {
		C := z95 * z95 * pq / (eps * eps)
		fmt.Printf("sequential eps=%.2f C=%.1f\n", eps, C)
		for _, c := range []struct {
			n0    int
			extra float64
		}{{2, 0}, {30, 0}, {2, 1}} {
			R := 100000
			if eps < 0.05 {
				R = 20000
			}
			hits, sumN, stop2 := 0, 0, 0
			for r := range R {
				g := rng(13, uint64(r))
				s := mcint.Sequential(func() float64 {
					x, y := g.Float64(), g.Float64()
					if x*x+y*y <= 1 {
						return 1
					}
					return 0
				}, z95, eps, c.n0, 100000000, c.extra)
				if math.Abs(s.Mean-p) <= eps {
					hits++
				}
				if s.N == c.n0 {
					stop2++
				}
				sumN += s.N
			}
			fmt.Printf("  n0=%d extra=%.0f coverage=%.4f mean N=%.1f P(N=n0)=%.4f\n", c.n0, c.extra,
				float64(hits)/float64(R), float64(sumN)/float64(R), float64(stop2)/float64(R))
		}
	}
	fmt.Printf("P(two equal)=%.4f\n", p*p+(1-p)*(1-p))

	// 1.4: guaranteed radii for n = 1000 and sigma = 1: median of means with k = ceil(8 ln(1/delta)) groups
	// of m = floor(n/k) samples, against Chebyshev for the plain mean.
	for _, e := range []float64{2, 3, 4, 6, 9} {
		delta := math.Pow(10, -e)
		k := math.Ceil(8 * math.Log(1/delta))
		m := math.Floor(1000 / k)
		fmt.Printf("delta=1e-%.0f k=%.0f m=%.0f MoM radius=%.4f Chebyshev radius=%.4f\n", e, k, m, 2/math.Sqrt(m),
			math.Sqrt(1/(1000*delta)))
	}

	// Answers to the check questions and the exercises.
	fmt.Printf("answers: quarter disc typical error n=1e4: %.4f; n for 1e-4: %.4g\n", 4*math.Sqrt(pq/1e4), 16*pq/1e-8)
	fmt.Printf("answers: d=6 n=1e6 points per axis: %d\n", mcint.IntRoot(1000000, 6))
	fmt.Printf("answers: interval 2.31 +- 1.96*1.2/20: [%.4f, %.4f]\n", 2.31-1.96*1.2/20, 2.31+1.96*1.2/20)
	fmt.Printf("answers: quarter disc Berry-Esseen n for 0.01: %.0f\n", math.Ceil(math.Pow(6*rq/math.Pow(pq, 1.5)/0.01, 2)))
	fmt.Printf("answers: Hoeffding [0,4] eps=0.1 delta=0.01: n=%.0f\n", math.Ceil(16*math.Log(200)/(2*0.01)))
	fmt.Printf("answers: relative error 0.1 at p=1e-3: n=%.0f\n", (1-1e-3)/(1e-3*0.01))
	p5 := mcint.NormalTail(5)
	fmt.Printf("answers: no hit a=5 n=1e6: %.4f; p=1e-6 n=1e5: %.6f\n", math.Pow(1-p5, 1e6), math.Pow(1-1e-6, 1e5))
	k3 := mcint.TentGrid(3, 100)
	fmt.Printf("answers: d=3 n=100: k=%d |J|>=%d bound=%.6f\n", k3, k3*k3*k3-100, mcint.TentBound(3, 100))
	fmt.Printf("answers: Chow-Robbins sigma=2 eps=0.01 z=1.96: C=%.0f\n", 1.96*1.96*4/1e-4)
	for _, delta := range []float64{0.05, 1e-6} {
		zd := math.Sqrt2 * math.Erfinv(1-delta)
		nh := math.Log(2/delta) / (2 * 1e-4)
		nc := zd * zd / (4 * 1e-4)
		fmt.Printf("answers: delta=%g z=%.4f Hoeffding n=%.0f CLT n=%.0f ratio=%.4f\n", delta, zd, math.Ceil(nh), math.Ceil(nc), nh/nc)
	}
}
